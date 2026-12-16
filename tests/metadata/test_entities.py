import pytest
from pydantic import ValidationError

from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
    VocabularyDef,
    VocabularyTerm,
)
from bam_masterdata.metadata.entities import ObjectType, Vocabulary


class ActivityStatus(Vocabulary):
    defs = VocabularyDef(
        code="ACTIVITY_STATUS",
        description="Activity status",
    )

    planned = VocabularyTerm(
        code="PLANNED",
        label="Planned",
        description="The activity is planned.",
    )

    completed = VocabularyTerm(
        code="COMPLETED",
        label="Completed",
        description="The activity has finished.",
    )


class TestVocabulary:
    """Tests for vocabulary declarations and term collection."""

    def test_terms(self):
        """Terms are collected in declaration order."""
        assert ActivityStatus.terms == (
            ActivityStatus.planned,
            ActivityStatus.completed,
        )

    def test_empty_vocabulary(self):
        """Vocabularies can be declared without terms."""

        class Empty(Vocabulary):
            defs = VocabularyDef(
                code="EMPTY",
                description="No terms yet.",
            )

        assert Empty.terms == ()

    def test_missing_definition(self):
        """Subclasses must explicitly declare their own definition."""
        with pytest.raises(TypeError, match=r"Missing\.defs"):

            class Missing(Vocabulary):
                pass

    def test_invalid_definition(self):
        """Vocabulary definitions must be instances of VocabularyDef."""
        with pytest.raises(TypeError, match=r"Invalid\.defs"):

            class Invalid(Vocabulary):
                defs = ActivityStatus.planned

    @pytest.mark.parametrize(
        "name",
        ["terms", "_terms_by_code", "get_term", "has_term"],
    )
    def test_reserved_name(self, name):
        """Reserved vocabulary attributes cannot be overwritten."""
        members = {"defs": ActivityStatus.defs, name: ActivityStatus.planned}

        with pytest.raises(TypeError, match=f"{name} is reserved"):
            type("Invalid", (Vocabulary,), members)

    def test_duplicate_codes(self):
        """Term codes must be unique within a vocabulary."""
        with pytest.raises(
            ValueError,
            match="Duplicate term code 'PLANNED'.*STATUS",
        ):

            class Status(Vocabulary):
                defs = VocabularyDef(
                    code="STATUS",
                    description="Activity status",
                )

                planned = ActivityStatus.planned

                scheduled = VocabularyTerm(
                    code="PLANNED",
                    label="Scheduled",
                    description="Scheduled activity",
                )

    def test_inheritance_rejected(self):
        """Concrete vocabularies cannot be extended through inheritance."""
        with pytest.raises(TypeError, match="must inherit directly from Vocabulary"):

            class Extended(ActivityStatus):
                defs = VocabularyDef(
                    code="EXTENDED",
                    description="Extended status",
                )

    def test_lookup(self):
        """Existing terms are retrieved by their exact codes."""
        assert ActivityStatus.has_term("PLANNED")
        assert ActivityStatus.get_term("PLANNED") is ActivityStatus.planned

    @pytest.mark.parametrize("code", ["UNKNOWN", "planned", "Planned", ""])
    def test_unknown_code(self, code):
        """Unknown codes and labels are rejected."""
        assert not ActivityStatus.has_term(code)

        with pytest.raises(KeyError) as exc:
            ActivityStatus.get_term(code)

        assert exc.value.args == (code,)

    def test_term_code_is_frozen(self):
        """Changing a term code would invalidate the lookup index."""
        term = ActivityStatus.get_term("PLANNED")

        with pytest.raises(ValidationError) as exc:
            term.code = "SCHEDULED"

        assert exc.value.errors()[0]["type"] == "frozen_field"
        assert term.code == "PLANNED"
        assert ActivityStatus.get_term("PLANNED") is term

    def test_term_index_is_read_only(self):
        """The lookup index cannot be modified in place."""
        with pytest.raises(TypeError):
            ActivityStatus._terms_by_code["PLANNED"] = ActivityStatus.completed


class Root(ObjectType):
    defs = ObjectTypeDef(
        code="ROOT",
        description="Root object",
        code_prefix="ROOT",
    )

    name = PropertyTypeAssignment(
        code="$NAME",
        data_type="VARCHAR",
        property_label="Name",
        description="Name of the object.",
        mandatory=True,
        section="General",
    )


class Sample(Root):
    defs = ObjectTypeDef(
        code="SAMPLE",
        description="Sample",
        code_prefix="SAMP",
    )

    sample_id = PropertyTypeAssignment(
        code="SAMPLE_ID",
        data_type="VARCHAR",
        property_label="Sample ID",
        description="Identifier of the sample.",
        mandatory=True,
        section="Sample Details",
    )


class TestObjectType:
    """Tests for object type declarations and property inheritance."""

    def test_inheritance(self):
        """Inherited properties precede newly declared properties."""
        assert Root.properties == (Root.name,)
        assert Sample.properties == (Root.name, Sample.sample_id)

    def test_empty_object_type(self):
        """Object types can be declared without properties."""

        class Empty(ObjectType):
            defs = ObjectTypeDef(
                code="EMPTY",
                description="Empty",
                code_prefix="EMP",
            )

        assert Empty.properties == ()

    def test_override(self):
        """Overrides preserve property positions and leave parents unchanged."""

        class OptionalName(Sample):
            name = Root.name.model_copy(update={"mandatory": False})

        assert OptionalName.defs is Sample.defs
        assert OptionalName.properties == (
            OptionalName.name,
            Sample.sample_id,
        )
        assert not OptionalName.name.mandatory
        assert Root.name.mandatory

    def test_multiple_inheritance(self):
        """Property overrides follow Python's method resolution order."""

        class Left(Root):
            name = Root.name.model_copy(update={"mandatory": False})

        class Right(Root):
            name = Root.name.model_copy(update={"section": "Details"})

        class Combined(Left, Right):
            pass

        assert Combined.properties == (Left.name,)

    def test_missing_definition(self):
        """Object types require a definition."""
        with pytest.raises(TypeError, match=r"Missing\.defs"):

            class Missing(ObjectType):
                pass

    def test_invalid_definition(self):
        """An object type requires an ObjectTypeDef."""
        with pytest.raises(TypeError, match=r"Invalid\.defs"):

            class Invalid(Sample):
                defs = ActivityStatus.defs

    @pytest.mark.parametrize(
        "name",
        ["properties", "_properties_by_code", "code"],
    )
    def test_reserved_names(self, name):
        """Reserved object type attributes cannot be overwritten."""
        with pytest.raises(TypeError, match="is reserved"):
            type("Invalid", (Root,), {name: Root.name})

    def test_duplicate_code(self):
        """Different attributes cannot declare the same property code."""
        with pytest.raises(ValueError, match=r"Duplicate property code '\$NAME'"):

            class Invalid(Sample):
                alias = Root.name

    def test_shadowed_property(self):
        """Inherited properties cannot be replaced with arbitrary values."""
        with pytest.raises(TypeError, match=r"Invalid\.name"):

            class Invalid(Sample):
                name = None
