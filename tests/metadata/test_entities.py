import pytest
from pydantic import ValidationError

from bam_masterdata.metadata.definitions import VocabularyDef, VocabularyTerm
from bam_masterdata.metadata.entities import Vocabulary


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
