import pytest

from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.validation import SchemaIssue, SchemaValidationError
from tests.schemas import ActivityStatus, Root, Sample


class Activity(Root):
    """Activity with a vocabulary, a specific target and an unrestricted target."""

    defs = ObjectTypeDef(code="ACTIVITY", description="Activity", code_prefix="ACT")

    status = PropertyTypeAssignment(
        code="STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ACTIVITY_STATUS",
        property_label="Status",
        description="Current activity status.",
        mandatory=True,
        section="General",
    )

    inputs = PropertyTypeAssignment(
        code="INPUTS",
        data_type="OBJECT",
        object_code="SAMPLE",
        multivalued=True,
        property_label="Inputs",
        description="Samples used in the activity.",
        mandatory=False,
        section="General",
    )

    related = PropertyTypeAssignment(
        code="RELATED",
        data_type="OBJECT",
        object_code="(ALL)",
        property_label="Related object",
        description="Any related object in this schema.",
        mandatory=False,
        section="General",
    )


class TestSchemaValidation:
    """Validate all effective property assignments in registry order."""

    def test_valid_references(self):
        """Resolve forward references and allow (ALL) without a matching class."""
        registry = SchemaRegistry(
            object_types=[Root, Activity, Sample],
            vocabularies=[ActivityStatus],
        )

        assert registry.validate_schema() is None

    def test_missing_targets(self, cleared_log_storage):
        """Report both missing targets in one exception without logging them."""
        registry = SchemaRegistry(version="v1", object_types=[Root, Activity])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("unknown_vocabulary", "ACTIVITY", "STATUS", "ACTIVITY_STATUS"),
            SchemaIssue("unknown_object_type", "ACTIVITY", "INPUTS", "SAMPLE"),
        )
        assert "v1" in str(exc.value)
        assert "ACTIVITY.STATUS" in str(exc.value)
        assert "ACTIVITY.INPUTS" in str(exc.value)
        assert cleared_log_storage == []

    def test_inherited_references(self):
        """Check inherited status and respect the child's replacement of inputs."""

        class Measurement(Activity):
            defs = ObjectTypeDef(
                code="MEASUREMENT", description="Measurement", code_prefix="MEAS"
            )
            inputs = Activity.inputs.model_copy(
                update={"code": "MEASURED_INPUTS", "object_code": "(ALL)"}
            )

        registry = SchemaRegistry(object_types=[Root, Activity, Measurement])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("unknown_vocabulary", "ACTIVITY", "STATUS", "ACTIVITY_STATUS"),
            SchemaIssue("unknown_object_type", "ACTIVITY", "INPUTS", "SAMPLE"),
            SchemaIssue(
                "unknown_vocabulary", "MEASUREMENT", "STATUS", "ACTIVITY_STATUS"
            ),
        )
