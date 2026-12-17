import pytest

from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment
from bam_masterdata.metadata.entities import ObjectType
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


class TestSharedProperties:
    """Check that a property code has one definition throughout a registry."""

    def test_assignment_settings(self):
        """One property can appear in different sections with different edit rules."""

        class Batch(Root):
            defs = ObjectTypeDef(code="BATCH", description="Batch", code_prefix="BAT")
            identifier = Sample.sample_id.model_copy(
                update={
                    "mandatory": False,
                    "section": "IDs",
                    "show_in_edit_views": True,
                }
            )

        registry = SchemaRegistry(object_types=[Root, Sample, Batch])

        assert registry.validate_schema() is None

    def test_multiple_differences(self):
        """Collect every differing field and keep the first assignment as the baseline."""

        class Oven(Root):
            defs = ObjectTypeDef(code="OVEN", description="Oven", code_prefix="OVN")
            temperature = PropertyTypeAssignment(
                code="TEMPERATURE",
                data_type="REAL",
                units="K",
                property_label="Temperature",
                description="Measured temperature.",
                mandatory=True,
                section="General",
            )

        class Furnace(Oven):
            defs = ObjectTypeDef(
                code="FURNACE", description="Furnace", code_prefix="FUR"
            )
            temperature = Oven.temperature.model_copy(
                update={"units": "degC", "description": "Set point."}
            )

        registry = SchemaRegistry(object_types=[Root, Oven, Furnace])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue(
                "conflicting_property_definition",
                "FURNACE",
                "TEMPERATURE",
                first_object_code="OVEN",
                differing_fields=("description", "units"),
            ),
        )
        assert "FURNACE.TEMPERATURE" in str(exc.value)
        assert "OVEN.TEMPERATURE" in str(exc.value)
        assert "description, units" in str(exc.value)

    def test_conflict_and_missing_target(self):
        """A missing reference must not hide a conflict on the same assignment."""

        class Measurement(Activity):
            defs = ObjectTypeDef(
                code="MEASUREMENT", description="Measurement", code_prefix="MEAS"
            )
            inputs = Activity.inputs.model_copy(
                update={"multivalued": False, "object_code": "PERSON"}
            )

        registry = SchemaRegistry(
            object_types=[Root, Sample, Activity, Measurement],
            vocabularies=[ActivityStatus],
        )

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("unknown_object_type", "MEASUREMENT", "INPUTS", "PERSON"),
            SchemaIssue(
                "conflicting_property_definition",
                "MEASUREMENT",
                "INPUTS",
                first_object_code="ACTIVITY",
                differing_fields=("multivalued", "object_code"),
            ),
        )

    def test_metadata_comparison(self):
        """Preserve JSON types, ignore key order and keep the first definition."""

        class A(Root):
            defs = ObjectTypeDef(code="A", description="First", code_prefix="A")
            tag = Sample.sample_id.model_copy(
                update={"metadata": {"editable": True, "size": 2}}
            )

        class B(A):
            defs = ObjectTypeDef(code="B", description="Second", code_prefix="B")
            tag = A.tag.model_copy(update={"metadata": {"editable": 1, "size": 2}})

        class C(A):
            defs = ObjectTypeDef(code="C", description="Third", code_prefix="C")
            tag = A.tag.model_copy(update={"metadata": {"size": 2, "editable": True}})

        with pytest.raises(SchemaValidationError) as exc:
            SchemaRegistry(object_types=[Root, A, B, C]).validate_schema()

        assert exc.value.errors == (
            SchemaIssue(
                "conflicting_property_definition",
                "B",
                "SAMPLE_ID",
                first_object_code="A",
                differing_fields=("metadata",),
            ),
        )


class TestHierarchyValidation:
    """Check declared ancestors by identity within the selected registry."""

    def test_local_extension(self):
        """Skip local extensions and allow registration in any order."""

        class LocalSample(Sample):
            pass

        class Powder(LocalSample):
            defs = ObjectTypeDef(code="POWDER", description="Powder", code_prefix="PWD")

        registry = SchemaRegistry(object_types=[Powder, Sample, Root])

        assert registry.validate_schema() is None

    @pytest.mark.parametrize("version", ["v0", "v1"])
    def test_missing_ancestors(self, version):
        """Report all missing ancestors from root to parent in either version."""

        class Powder(Sample):
            defs = ObjectTypeDef(code="POWDER", description="Powder", code_prefix="PWD")

        registry = SchemaRegistry(version=version, object_types=[Powder])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("missing_ancestor", "POWDER", target_code="ROOT"),
            SchemaIssue("missing_ancestor", "POWDER", target_code="SAMPLE"),
        )
        assert exc.value.version == version

    def test_ancestor_mismatch(self):
        """A different class with identical metadata cannot stand in for Root."""

        class OtherRoot(ObjectType):
            defs = Root.defs

        registry = SchemaRegistry(object_types=[OtherRoot, Sample])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("ancestor_mismatch", "SAMPLE", target_code="ROOT"),
        )

    def test_ambiguous_hierarchy(self):
        """Keep checking references even if the hierarchy has multiple parents."""

        class Combined(Sample, Activity):
            defs = ObjectTypeDef(
                code="COMBINED", description="Combined", code_prefix="C"
            )

        registry = SchemaRegistry(object_types=[Root, Sample, Activity, Combined])

        with pytest.raises(SchemaValidationError) as exc:
            registry.validate_schema()

        assert exc.value.errors == (
            SchemaIssue("unknown_vocabulary", "ACTIVITY", "STATUS", "ACTIVITY_STATUS"),
            SchemaIssue("ambiguous_hierarchy", "COMBINED"),
            SchemaIssue("unknown_vocabulary", "COMBINED", "STATUS", "ACTIVITY_STATUS"),
        )
