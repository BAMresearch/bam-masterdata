import json

import pytest

from bam_masterdata.datamodel import ThermographySetup
from bam_masterdata.exporters import export
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.registry import SchemaRegistry


@pytest.fixture(scope="module")
def registry():
    """Use the actual v1 assignments, migration mappings and vocabulary terms."""
    return discover_schema("v1")


def test_object_export(registry, tmp_path):
    """Preserve inherited assignments and resolve vocabulary codes locally."""
    selection = registry.select_schema(object_types=[ThermographySetup])
    path = tmp_path / "schemas" / "setup.json"
    content = export(selection, format="json", output=path)

    assert path.read_text(encoding="utf-8") == content == export(selection)

    data = json.loads(content)
    assert data["version"] == "v1"

    (setup,) = data["object_types"]
    assert setup["code"] == "THERMOGRAPHY_SETUP"
    assert setup["hierarchy"] == ThermographySetup.get_hierarchy()

    props = {p["code"]: p for p in setup["properties"]}
    assert props["$NAME"]["origin"] == "ROOT"

    distance = props["CAMERA_SAMPLE_DISTANCE_MM"]
    assert distance["origin"] == "THERMOGRAPHY_SETUP"
    assert distance["units"] == "mm"
    assert distance["mandatory"] is True
    assert "enum" not in distance

    config = props["THERMOGRAPHY_SETUP_CONFIGURATION"]
    assert config["prev_versions"] == ["SETUP_CONFIGURATION:v0"]
    assert config["enum"] == ["INDETERMINED", "REFLECTION", "TRANSMISSION"]

    assert {v["code"] for v in data["vocabularies"]} == {
        "THERMOGRAPHIC_SETUP_CONFIG",
        "THERMOGRAPHIC_SETUP_HS_ORIENT",
    }

    assert selection.vocabularies == ()


def test_full_export(registry):
    """Keep every definition and avoid duplicating referenced vocabularies."""
    data = json.loads(export(registry.select_schema()))

    for row, cls in zip(data["object_types"], registry.object_types, strict=True):
        assert row["code"] == cls.defs.code
        assert [p["code"] for p in row["properties"]] == [
            prop.code for prop in cls.properties
        ]

    assert [v["code"] for v in data["vocabularies"]] == [
        cls.defs.code for cls in registry.vocabularies
    ]


def test_vocabulary_only(registry):
    """Include selected terms even when no object uses them in the selection."""
    selection = registry.select_schema(vocabularies=["THERMOGRAPHIC_SETUP_CONFIG"])
    data = json.loads(export(selection))

    assert data["object_types"] == []

    (vocab,) = data["vocabularies"]
    assert vocab["terms"] == [
        term.model_dump(mode="json") for term in selection.vocabularies[0].terms
    ]


def test_missing_vocabulary(registry, tmp_path):
    """A failed lookup must leave an existing export intact."""
    incomplete = SchemaRegistry(
        object_types=[ThermographySetup],
        vocabularies=[
            v
            for v in registry.vocabularies
            if v.defs.code != "THERMOGRAPHIC_SETUP_CONFIG"
        ],
    )

    path = tmp_path / "schema.json"
    path.write_text("previous", encoding="utf-8")

    with pytest.raises(KeyError, match="THERMOGRAPHIC_SETUP_CONFIG"):
        export(incomplete.select_schema(), output=path)

    assert path.read_text(encoding="utf-8") == "previous"


def test_unsupported_export(registry):
    """Reject unsupported inputs and formats explicitly."""
    with pytest.raises(TypeError, match="SchemaSelection"):
        export(registry)

    with pytest.raises(ValueError, match="unknown"):
        export(registry.select_schema(), format="unknown")
