import json

import pytest

from bam_masterdata.datamodel import (
    Activity,
    Entity,
    Instrument,
    Location,
    Person,
    Root,
    Simulation,
)
from bam_masterdata.exporters.excel import _excel_selection, _property_row
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.registry import SchemaRegistry
from tests.schemas import ActivityStatus


@pytest.mark.parametrize(
    "prop, expected, multiple, vocabulary",
    [
        (Activity.inputs, "SAMPLE:ENTITY", True, None),
        (Activity.responsible_persons, "SAMPLE:PERSON", True, None),
        (Simulation.simulated_system, "SAMPLE", True, None),
        (Root.external_identifiers, "ARRAY_STRING", False, None),
        (Location.coordinates, "JSON", False, None),
        (
            Instrument.control_interface,
            "CONTROLLEDVOCABULARY",
            True,
            "CONTROL_INTERFACE",
        ),
    ],
)
def test_property_types(prop, expected, multiple, vocabulary):
    """Keep reference targets, primitive arrays and cardinality independent."""
    row = _property_row(prop)

    assert row["Data type"] == expected
    assert row["MultiValued"] is multiple
    assert row["Vocabulary code"] == vocabulary
    assert row["Metadata"] is None


@pytest.fixture
def length():
    """Provide a fresh bilingual assignment with units for each test."""
    return PropertyTypeAssignment(
        code="LENGTH",
        data_type="REAL",
        units="m",
        property_label="Length",
        property_label_de="Länge",
        description="See https://example.org",
        description_de="Siehe Anleitung",
        metadata={"note": "Größe", "visible": True},
        mandatory=True,
        show_in_edit_views=False,
        section="Geometry",
    )


def test_property_row(length):
    """Format the Excel cells without changing the original definition."""
    before = length.model_dump()
    row = _property_row(length)

    assert row["Code"] == "LENGTH"
    assert row["Property label"] == "Length in [m]//Länge"
    assert row["Description"] == "See https://example.org//Siehe Anleitung"
    assert row["Mandatory"] is True
    assert row["Show in edit views"] is False
    assert row["Section"] == "Geometry"
    assert json.loads(row["Metadata"]) == length.metadata
    assert length.model_dump() == before


def test_property_label_limit(length):
    """Count the unit suffix and translation separator in the 128 characters."""
    length.property_label = "x" * 56
    length.property_label_de = "y" * 63
    assert len(_property_row(length)["Property label"]) == 128

    length.property_label += "x"
    with pytest.raises(ValueError, match="LENGTH.*128"):
        _property_row(length)


def test_preformatted_label(length):
    """Preserve equivalent unit names, an existing translation and empty metadata."""
    length.property_label = "Length in [meter]//Länge"
    length.metadata = {}
    row = _property_row(length)

    assert row["Property label"] == length.property_label
    assert row["Metadata"] == "{}"


@pytest.mark.parametrize(
    "label", ["Length in [mm]", "Length [m]", "Length in [badunit]"]
)
def test_conflicting_units(length, label):
    """Reject malformed or conflicting units instead of exporting a misleading label."""
    length.property_label = label
    with pytest.raises(ValueError, match="LENGTH.*units"):
        _property_row(length)


def test_excel_dependencies():
    """Follow inherited references while preserving explicit choices and order."""
    registry = discover_schema("v1")
    selection = registry.select_schema(
        object_types=[Simulation], vocabularies=["SAMPLE_STATUS"]
    )

    result = _excel_selection(selection, include_dependencies=True)

    assert result == registry.select_schema(
        object_types=["SIMULATION", "ENTITY", "PERSON", "SOFTWARE"],
        vocabularies=["ACTIVITY_STATUS", "SAMPLE_STATUS"],
    )
    assert selection.object_types == (Simulation,)
    assert selection.vocabularies == (registry.get_vocabulary("SAMPLE_STATUS"),)


def test_circular_dependencies():
    """Follow Batch to Run and back, including dependencies declared only on Run."""

    class Batch(Root):
        defs = ObjectTypeDef(code="BATCH", description="Batch", code_prefix="B")

        run = PropertyTypeAssignment(
            code="RUN",
            data_type="OBJECT",
            object_code="RUN",
            property_label="Run",
            description="Producing run.",
            mandatory=False,
            section="General",
        )

    class Run(Root):
        defs = ObjectTypeDef(code="RUN", description="Run", code_prefix="R")

        batch = PropertyTypeAssignment(
            code="BATCH",
            data_type="OBJECT",
            object_code="BATCH",
            property_label="Batch",
            description="Resulting batch.",
            mandatory=False,
            section="General",
        )

        inputs = Activity.inputs
        status = Activity.activity_status

    registry = SchemaRegistry(
        object_types=[Run, Root, Batch, Entity], vocabularies=[ActivityStatus]
    )
    selection = registry.select_schema(object_types=[Batch])
    result = _excel_selection(selection, include_dependencies=True)

    assert result.object_types == (Run, Batch, Entity)
    assert result.vocabularies == (ActivityStatus,)


@pytest.mark.parametrize(
    "registry, missing",
    [
        (SchemaRegistry(object_types=[Activity, Entity, Person]), "ACTIVITY_STATUS"),
        (
            SchemaRegistry(
                object_types=[Activity, Entity], vocabularies=[ActivityStatus]
            ),
            "PERSON",
        ),
    ],
)
def test_missing_excel_dependencies(registry, missing):
    """Only require referenced definitions when expansion is enabled."""
    selection = registry.select_schema(object_types=[Activity])

    assert _excel_selection(selection, include_dependencies=False) == selection
    with pytest.raises(KeyError, match=missing):
        _excel_selection(selection, include_dependencies=True)


def test_vocabulary_selection():
    """An empty object selection must never expand to the full registry."""
    registry = SchemaRegistry(object_types=[Root], vocabularies=[ActivityStatus])
    selection = registry.select_schema(vocabularies=[ActivityStatus])

    assert _excel_selection(selection, include_dependencies=True) == selection
