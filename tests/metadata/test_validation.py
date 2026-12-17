import pytest

from bam_masterdata.metadata.definitions import (
    DataType,
    ObjectTypeDef,
    PropertyTypeAssignment,
)
from bam_masterdata.metadata.entities import ObjectType
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.validation import (
    InstanceIssue,
    InstanceValidationError,
    SchemaIssue,
    SchemaValidationError,
)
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
        """Allow assignment-specific display rules, requirements and migration history."""

        class Batch(Root):
            defs = ObjectTypeDef(
                code="BATCH",
                description="Batch",
                code_prefix="BAT",
            )
            identifier = Sample.sample_id.model_copy(
                update={
                    "mandatory": False,
                    "section": "IDs",
                    "show_in_edit_views": True,
                    "prev_versions": ["BATCH_ID:v0"],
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


class TestInstanceValidation:
    """Check one record against the selected schema without traversing references."""

    @pytest.fixture
    def registry(self):
        """Provide a complete schema for samples and activities."""
        return SchemaRegistry(
            version="v1",
            object_types=[Root, Sample, Activity],
            vocabularies=[ActivityStatus],
        )

    @pytest.mark.parametrize("value", [Sample, ObjectType(), None])
    def test_invalid_argument(self, registry, value):
        """Reject classes, the framework base instance and unrelated values."""
        with pytest.raises(TypeError, match="ObjectType"):
            registry.validate_instance(value)

    def test_missing_values(self, registry):
        """Collect inherited and explicitly cleared fields without changing the record."""
        sample = Sample(code="S1", sample_id=None)

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(sample)

        assert exc.value.version == "v1"
        assert exc.value.instance_code == "S1"
        assert exc.value.errors == (
            InstanceIssue("missing_mandatory", "SAMPLE", "$NAME"),
            InstanceIssue("missing_mandatory", "SAMPLE", "SAMPLE_ID"),
        )
        assert sample._values == {"SAMPLE_ID": None}

        sample.name = "Steel"
        sample.sample_id = "A1"
        assert registry.validate_instance(sample) is None

    @pytest.mark.parametrize(
        "data_type, value",
        [
            (DataType.VARCHAR, ""),
            (DataType.MULTILINE_VARCHAR, " \t "),
        ],
    )
    def test_blank_text(self, registry, data_type, value):
        """Required text must contain a non-whitespace character."""

        class Note(Root):
            text = Root.name.model_copy(update={"code": "TEXT", "data_type": data_type})

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(Note(name="Note", text=value))

        assert exc.value.errors == (InstanceIssue("missing_mandatory", "ROOT", "TEXT"),)

    @pytest.mark.parametrize(
        "data_type, value",
        [
            (DataType.INTEGER, 0),
            (DataType.REAL, 0.0),
            (DataType.BOOLEAN, False),
            (DataType.ARRAY_INTEGER, []),
            (DataType.JSON, {}),
        ],
    )
    def test_present_values(self, registry, data_type, value):
        """A required local field accepts zero, False and empty arrays or JSON."""

        class Reading(Root):
            result = Root.name.model_copy(
                update={"code": "RESULT", "data_type": data_type}
            )

        reading = Reading(name="Test")
        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(reading)

        assert exc.value.errors == (
            InstanceIssue("missing_mandatory", "ROOT", "RESULT"),
        )
        reading.result = value
        assert registry.validate_instance(reading) is None

    def test_local_overrides(self, registry):
        """Relax and tighten requirements locally without changing Activity."""

        class Run(Activity):
            name = Activity.name.model_copy(update={"mandatory": False})
            inputs = Activity.inputs.model_copy(update={"mandatory": True})

        run = Run(status="PLANNED", inputs=[])
        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(run)

        assert exc.value.errors == (
            InstanceIssue("missing_mandatory", "ACTIVITY", "INPUTS"),
        )

        run.inputs = [Sample()]
        assert registry.validate_instance(run) is None

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(Activity(status="PLANNED", inputs=[]))

        assert exc.value.errors == (
            InstanceIssue("missing_mandatory", "ACTIVITY", "$NAME"),
        )

    def test_unregistered_type(self, registry):
        """An explicit definition cannot fall back to a registered parent."""

        class Powder(Sample):
            defs = ObjectTypeDef(code="POWDER", description="Powder", code_prefix="PWD")

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(Powder())

        assert exc.value.errors == (InstanceIssue("unregistered_type", "POWDER"),)

    def test_type_mismatch(self, registry):
        """A matching code does not establish Python class identity."""

        class OtherSample(Root):
            defs = Sample.defs

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(OtherSample())

        assert exc.value.errors == (InstanceIssue("type_mismatch", "SAMPLE"),)

    def test_ambiguous_hierarchy(self, registry):
        """Reject a local extension without a unique declared lineage."""

        class Combined(Sample, Activity):
            pass

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(Combined())

        assert exc.value.errors == (InstanceIssue("ambiguous_hierarchy"),)

    def test_reference_errors(self, registry):
        """Collect missing values, exact term failures and incompatible list items."""
        record = Activity(status="Planned", inputs=[Sample(), Root(), "/LAB/P/S1"])

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(record)

        assert exc.value.errors == (
            InstanceIssue("missing_mandatory", "ACTIVITY", "$NAME"),
            InstanceIssue("unknown_term", "ACTIVITY", "STATUS", "ACTIVITY_STATUS"),
            InstanceIssue("incompatible_object", "ACTIVITY", "INPUTS", "SAMPLE", 1),
        )
        assert "ACTIVITY.INPUTS[1]" in str(exc.value)

    def test_local_vocabulary(self, registry):
        """Check each code in a multivalued property declared only on the extension."""

        class Run(Activity):
            history = Activity.status.model_copy(
                update={"code": "HISTORY", "multivalued": True}
            )

        run = Run(name="Test", status="PLANNED", history=["bad", "COMPLETED", "bad"])
        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(run)

        assert exc.value.errors == (
            InstanceIssue("unknown_term", "ACTIVITY", "HISTORY", "ACTIVITY_STATUS", 0),
            InstanceIssue("unknown_term", "ACTIVITY", "HISTORY", "ACTIVITY_STATUS", 2),
        )

    def test_polymorphism(self, registry):
        """Accept registered subtypes, local extensions and unresolved identifiers."""

        class Powder(Sample):
            defs = ObjectTypeDef(code="POWDER", description="Powder", code_prefix="PWD")

        class LocalPowder(Powder):
            pass

        extended = SchemaRegistry(
            object_types=[*registry.object_types, Powder],
            vocabularies=registry.vocabularies,
        )
        record = Activity(
            name="Test",
            status="PLANNED",
            inputs=[Powder(), LocalPowder(), "/LAB/P/S1"],
            related=Root(),
        )
        assert extended.validate_instance(record) is None

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(record)

        assert exc.value.errors == (
            InstanceIssue("invalid_reference", "ACTIVITY", "INPUTS", "SAMPLE", 0),
            InstanceIssue("invalid_reference", "ACTIVITY", "INPUTS", "SAMPLE", 1),
        )

    def test_external_object_references(self, registry):
        """Preserve openBIS identifiers and permIDs for later server lookup."""
        identifier = "/LAB/P/S1"
        perm_id = "20170518112808649-52"
        record = Activity(
            name="Test",
            status="PLANNED",
            inputs=[identifier, perm_id],
            related=perm_id,
        )

        assert registry.validate_instance(record) is None
        assert record.inputs == [identifier, perm_id]
        assert record.related == perm_id

    def test_all_requires_membership(self, registry):
        """Even an unrestricted reference must belong to the selected registry."""

        class OtherSample(Root):
            defs = Sample.defs

        record = Activity(name="Test", status="PLANNED", related=OtherSample())
        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(record)

        assert exc.value.errors == (
            InstanceIssue("invalid_reference", "ACTIVITY", "RELATED", "(ALL)"),
        )

    def test_missing_local_targets(self, registry):
        """Report unresolved local targets once per property before checking items."""

        class Run(Activity):
            status = Activity.status.model_copy(update={"vocabulary_code": "STATE"})
            inputs = Activity.inputs.model_copy(update={"object_code": "PERSON"})

        run = Run(name="Test", status="PLANNED", inputs=["P1", "P2"])
        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(run)

        assert exc.value.errors == (
            InstanceIssue("unknown_vocabulary", "ACTIVITY", "STATUS", "STATE"),
            InstanceIssue("unknown_object_type", "ACTIVITY", "INPUTS", "PERSON"),
        )

    def test_cyclic_reference(self, registry):
        """A reference to the record itself must not trigger recursive validation."""
        record = Activity(name="Test", status="PLANNED")
        record.related = record

        assert registry.validate_instance(record) is None

    def test_in_place_edit(self, registry):
        """Detect invalid items appended after assignment without modifying the list."""
        record = Activity(name="Test", status="PLANNED", inputs=[Sample()])
        record.inputs.extend([" ", ObjectType()])

        with pytest.raises(InstanceValidationError) as exc:
            registry.validate_instance(record)

        assert exc.value.errors == (
            InstanceIssue("invalid_reference", "ACTIVITY", "INPUTS", "SAMPLE", 1),
            InstanceIssue("invalid_reference", "ACTIVITY", "INPUTS", "SAMPLE", 2),
        )
        assert len(record.inputs) == 3
