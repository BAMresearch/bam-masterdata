import json

import pytest
from jsonschema import Draft202012Validator

from bam_masterdata.datamodel import Sample, Synthesis
from bam_masterdata.exporters import export
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.registry import SchemaRegistry
from tests.schemas import ActivityStatus, Root


@pytest.fixture(scope="module")
def registry():
    """Discover the actual v1 definitions once."""
    return discover_schema("v1")


@pytest.fixture(scope="module")
def validator(registry):
    """Validate records against two selected types and their inherited properties."""
    selection = registry.select_schema(object_types=[Sample, Synthesis])
    schema = json.loads(export(selection, format="json_schema"))

    return Draft202012Validator(
        schema, format_checker=Draft202012Validator.FORMAT_CHECKER
    )


def test_full_schema(registry, tmp_path):
    """Check the complete export against the official Draft 2020-12 meta-schema."""
    path = tmp_path / "v1.schema.json"
    content = export(registry.select_schema(), format="json_schema", output=path)

    assert path.read_text(encoding="utf-8") == content

    schema = json.loads(content)
    Draft202012Validator.check_schema(schema)

    assert list(schema["$defs"]) == [cls.defs.code for cls in registry.object_types]
    assert len(schema["oneOf"]) == len(registry.object_types)


def test_records(validator):
    """Use the supplied code unchanged and allow mixed local and external references."""
    sample = {
        "code": "powder-001",
        "type": "SAMPLE",
        "properties": {
            "$NAME": "Powder",
            "SAMPLE_ID": "A",
            "EXTERNAL_IDENTIFIER": ["x"],
        },
    }

    synthesis = {
        "type": "SYNTHESIS",
        "properties": {
            "$NAME": "Sintering",
            "ACTIVITY_STATUS": "PLANNED",
            "INPUT": [{"ref": sample["code"]}, "/SPACE/SAMPLE-002", "12345-67"],
        },
    }

    validator.validate(sample)
    validator.validate(synthesis)


def test_closed_record(validator):
    """Only allow selected types and the agreed record fields."""
    record = {"type": "SAMPLE", "properties": {"$NAME": "Powder", "SAMPLE_ID": "A"}}

    for change in ({"code": " "}, {"id": "extra"}, {"type": "ROOT"}):
        assert not validator.is_valid(record | change)


@pytest.mark.parametrize(
    "values",
    [
        {"SAMPLE_ID": "A"},
        {"$NAME": "  ", "SAMPLE_ID": "A"},
        {"$NAME": "Powder", "SAMPLE_ID": "A", "EXTRA": 1},
        {"$NAME": "Powder", "SAMPLE_ID": "A", "EXTERNAL_IDENTIFIER": [1]},
        {"$NAME": "Powder", "SAMPLE_ID": "A", "DATE_OF_PRODUCTION": "2026-02-30"},
    ],
)
def test_invalid_sample(validator, values):
    """Check inherited requirements, unknown properties, arrays and dates."""
    assert not validator.is_valid({"type": "SAMPLE", "properties": values})


@pytest.mark.parametrize(
    "values",
    [
        {"ACTIVITY_STATUS": "Planned"},
        {"INPUT": "powder-001"},
        {"INPUT": [{"ref": " "}]},
        {"INPUT": [{"ref": "a", "extra": 1}]},
        {"INPUT": [42]},
    ],
)
def test_invalid_synthesis(validator, values):
    """Reject labels, scalar inputs and malformed references."""
    record = {"type": "SYNTHESIS", "properties": {"$NAME": "Sintering", **values}}
    assert not validator.is_valid(record)


def test_formats(registry):
    """Emit timestamp annotations and restrict hyperlinks to HTTP(S)."""
    selection = registry.select_schema(object_types=["SOFTWARE", "SYNTHESIS"])
    schema = json.loads(export(selection, format="json_schema"))

    fields = schema["$defs"]["SYNTHESIS"]["properties"]["properties"]["properties"]
    assert fields["END_DATE"]["format"] == "date-time"

    validator = Draft202012Validator(schema)
    props = {"$NAME": "Tool", "LINK": "https://example.org"}

    validator.validate({"type": "SOFTWARE", "properties": props})

    props["LINK"] = "ftp://example.org"
    assert not validator.is_valid({"type": "SOFTWARE", "properties": props})


def test_override_and_multivalued_vocabulary():
    """Respect relaxed mandatory flags and validate each selected term."""

    class Batch(Root):
        defs = ObjectTypeDef(code="BATCH", description="Batch", code_prefix="BAT")

        name = Root.name.model_copy(update={"mandatory": False})

        statuses = PropertyTypeAssignment(
            code="STATUSES",
            data_type="CONTROLLEDVOCABULARY",
            vocabulary_code="ACTIVITY_STATUS",
            property_label="Statuses",
            description="Applicable statuses",
            mandatory=True,
            multivalued=True,
            section="General",
        )

    registry = SchemaRegistry(object_types=[Root, Batch], vocabularies=[ActivityStatus])
    selection = registry.select_schema(object_types=[Batch])
    schema = json.loads(export(selection, format="json_schema"))

    validator = Draft202012Validator(schema)

    validator.validate({"type": "BATCH", "properties": {"STATUSES": ["PLANNED"]}})

    for terms in ([], ["PLANNED", "UNKNOWN"], "PLANNED"):
        assert not validator.is_valid(
            {"type": "BATCH", "properties": {"STATUSES": terms}}
        )


def test_no_object_types(registry):
    """A vocabulary alone cannot define a record."""
    selection = registry.select_schema(vocabularies=["ACTIVITY_STATUS"])

    with pytest.raises(ValueError, match="at least one object type"):
        export(selection, format="json_schema")
