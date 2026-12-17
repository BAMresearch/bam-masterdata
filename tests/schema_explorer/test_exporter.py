import json

import pytest

from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.validation import SchemaIssue
from bam_masterdata.schema_explorer.exporter import export_schema, write_schema
from tests.schemas import Root, Sample


def test_v1_graph():
    """Export direct inheritance, effective references and property origins."""
    registry = discover_schema("v1")
    schema = export_schema(registry)
    nodes = {node.id: node for node in schema.nodes}

    assert schema.issues == []
    assert list(nodes) == sorted(cls.defs.code for cls in registry.object_types)

    assert all(
        set(node.property_origins) == {prop.code for prop in node.properties}
        for node in schema.nodes
    )

    assert nodes["SIMULATION"].property_origins["$NAME"] == "ROOT"
    assert nodes["SIMULATION"].property_origins["SOFTWARE"] == "COMPUTATION"

    parents = [
        e.source
        for e in schema.edges
        if e.type == "inheritance" and e.target == "SIMULATION"
    ]

    assert parents == ["COMPUTATION"]

    assert all(e.source in nodes and e.target in nodes for e in schema.edges)
    assert not any(e.target == "(ALL)" for e in schema.edges)

    refs = [
        e
        for e in schema.edges
        if e.source == "SIMULATION" and e.property_code == "RESPONSIBLE_PERSON"
    ]

    assert len(refs) == 1
    assert refs[0].target == "PERSON"
    assert refs[0].multivalued is True
    assert refs[0].mandatory is False


def test_v1_json():
    """Keep the output deterministic and exclude legacy mappings from JSON."""
    registry = discover_schema("v1")
    payload = export_schema(registry).model_dump_json()

    assert payload == export_schema(registry).model_dump_json()
    assert json.loads(payload)["version"] == "v1"
    assert '"prev_versions"' not in payload

    # Serialization must preserve the original metadata definitions.
    assert registry.get_object_type("ROOT").get_property("$NAME").prev_versions


def test_missing_target():
    """Show an unresolved assignment without drawing an edge to a missing node."""

    class Batch(Root):
        defs = ObjectTypeDef(
            code="BATCH",
            description="Batch",
            code_prefix="BAT",
        )

        source = PropertyTypeAssignment(
            code="SOURCE",
            data_type="OBJECT",
            object_code="MISSING",
            property_label="Source",
            description="Source object",
            mandatory=False,
            section="General",
        )

    schema = export_schema(SchemaRegistry(version="v1", object_types=(Root, Batch)))

    assert schema.issues == [
        SchemaIssue("unknown_object_type", "BATCH", "SOURCE", "MISSING")
    ]

    assert schema.nodes[0].property_origins["SOURCE"] == "BATCH"
    assert [(e.source, e.target) for e in schema.edges] == [("ROOT", "BATCH")]


def test_ambiguous_hierarchy():
    """Retain the node without choosing an arbitrary parent."""

    class Other(Root):
        defs = ObjectTypeDef(
            code="OTHER",
            description="Other",
            code_prefix="OTH",
        )

    class Mixed(Sample, Other):
        defs = ObjectTypeDef(
            code="MIXED",
            description="Mixed",
            code_prefix="MIX",
        )

    registry = SchemaRegistry(
        version="v1",
        object_types=(Root, Sample, Other, Mixed),
    )

    schema = export_schema(registry)

    assert schema.issues == [SchemaIssue("ambiguous_hierarchy", "MIXED")]
    assert not any(e.target == "MIXED" for e in schema.edges)


def test_wrong_version():
    """Never label a different registry as v1."""
    with pytest.raises(ValueError, match="v1 registry"):
        export_schema(SchemaRegistry(version="v0"))


def test_write_schema(tmp_path):
    """Write a complete v1 export to a new directory and reload its public data."""
    schema = export_schema(discover_schema("v1"))
    output = tmp_path / "data" / "schema-v1.json"

    write_schema(schema, output)

    payload = output.read_text(encoding="utf-8")

    assert json.loads(payload) == schema.model_dump(mode="json")
    assert payload.endswith("\n")
