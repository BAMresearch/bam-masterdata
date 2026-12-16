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
        assert OptionalName.get_property("$NAME") is OptionalName.name
        assert OptionalName.get_hierarchy() == Sample.get_hierarchy()
        assert OptionalName(name="Steel").name == "Steel"

    def test_multiple_inheritance(self):
        """Property overrides follow Python's method resolution order."""

        class Left(Root):
            name = Root.name.model_copy(update={"mandatory": False})

        class Right(Root):
            name = Root.name.model_copy(update={"section": "Details"})

        class Combined(Left, Right):
            pass

        assert Combined.properties == (Left.name,)
        assert Combined.is_subtype_of(Left)
        assert Combined.is_subtype_of(Right)

        with pytest.raises(ValueError, match="multiple ObjectType parents"):
            Combined.get_hierarchy()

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
        [
            "properties",
            "_properties_by_code",
            "_values",
            "code",
            "get_property",
            "has_property",
            "get_hierarchy",
            "get_hierarchy_path",
            "is_subtype_of",
        ],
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

    def test_property_lookup(self):
        """Declared and inherited properties are accessible by code."""
        assert Sample.get_property("$NAME") is Root.name
        assert Sample.get_property("SAMPLE_ID") is Sample.sample_id

        assert Sample.has_property("$NAME")
        assert not Root.has_property("SAMPLE_ID")
        assert not ObjectType.has_property("$NAME")

    @pytest.mark.parametrize("code", ["sample_id", "Sample ID", "UNKNOWN"])
    def test_unknown_property(self, code):
        """Unknown codes, attribute names and labels are rejected."""
        assert not Sample.has_property(code)

        with pytest.raises(KeyError) as exc:
            Sample.get_property(code)

        assert exc.value.args == (code,)

    def test_hierarchy(self):
        """Hierarchies contain explicitly declared object type codes."""

        class LocalSample(Sample):
            pass

        class SteelSample(LocalSample):
            defs = ObjectTypeDef(
                code="STEEL_SAMPLE",
                description="Steel sample",
                code_prefix="STEEL",
            )

        assert ObjectType.get_hierarchy() == []
        assert Root.get_hierarchy() == ["ROOT"]
        assert SteelSample.get_hierarchy() == [
            "ROOT",
            "SAMPLE",
            "STEEL_SAMPLE",
        ]
        assert SteelSample.get_hierarchy_path() == "ROOT.SAMPLE.STEEL_SAMPLE"

    def test_is_subtype_of(self):
        """Subtype checks support ancestors, identity and unrelated types."""
        assert Sample.is_subtype_of(Root)
        assert Sample.is_subtype_of(Sample)
        assert not Root.is_subtype_of(Sample)
        assert not Sample.is_subtype_of(str)
        assert not Sample.is_subtype_of("ROOT")


class TestObjectInstance:
    """Tests for creating and populating objects."""

    def test_partial_object(self):
        """Objects can be created before all properties are populated."""
        sample = Sample()

        assert sample.code is None
        assert sample.name is None
        assert sample.sample_id is None

    def test_class_and_instance_access(self):
        """Class access returns metadata and instance access returns values."""
        sample = Sample(
            code="SAMP0001",
            name="Steel",
            sample_id="A-01",
        )

        assert sample.code == "SAMP0001"
        assert sample.name == "Steel"
        assert sample.sample_id == "A-01"

        assert Sample.defs.code == "SAMPLE"
        assert Sample.name is Root.name
        assert Sample.sample_id is Sample.get_property("SAMPLE_ID")

    def test_unset_and_explicit_none(self):
        """Unset properties can be distinguished from explicitly cleared values."""
        sample = Sample()

        assert "$NAME" not in sample._values

        sample.name = None

        assert sample._values == {"$NAME": None}

    def test_instance_isolation(self):
        """Modifying one instance leaves other instances unchanged."""
        first = Sample(name="Steel")
        second = Sample(name="Copper")

        first.name = "Aluminium"
        first.code = "SAMP0002"

        assert first.name == "Aluminium"
        assert first.code == "SAMP0002"

        assert second.name == "Copper"
        assert second.code is None

    @pytest.mark.parametrize(
        "name",
        ["typo", "SAMPLE_ID", "defs", "properties", "_values"],
    )
    def test_invalid_attribute(self, name):
        """Unknown and reserved attributes cannot be assigned."""
        with pytest.raises(AttributeError, match=name):
            Sample(**{name: "invalid"})

        with pytest.raises(AttributeError, match=name):
            setattr(Sample(), name, "invalid")

    def test_invalid_code(self):
        """Instance codes must be strings or None."""
        with pytest.raises(TypeError, match="Object code"):
            Sample(code=42)

    def test_invalid_initial_value(self):
        """Constructor arguments undergo property value validation."""
        with pytest.raises(ValidationError):
            Sample(name=42)

    def test_failed_assignment_preserves_value(self):
        """Failed assignments leave existing property values unchanged."""
        sample = Sample(name="Steel")

        with pytest.raises(ValidationError):
            sample.name = 42

        assert sample.name == "Steel"

        sample.name = None

        assert sample.name is None
