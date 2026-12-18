import json
from io import BytesIO

import pytest
from openpyxl import load_workbook

from bam_masterdata.datamodel import (
    Activity,
    Entity,
    Instrument,
    Location,
    Person,
    Root,
    Simulation,
)
from bam_masterdata.exporters import export
from bam_masterdata.exporters.excel import _excel_selection, _property_row
from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
    VocabularyDef,
)
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.entities import Vocabulary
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
    assert row["Multivalued"] is multiple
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


def test_schema_workbook(tmp_path):
    """Check both sheets, dependency expansion and inherited property values."""
    selection = discover_schema("v1").select_schema(object_types=[Simulation])
    path = tmp_path / "schemas" / "simulation.xlsx"
    content = export(selection, format="openbis_excel", output=path)

    assert isinstance(content, bytes)
    assert path.read_bytes() == content
    workbook = load_workbook(path)

    assert workbook.sheetnames == ["Vocabularies", "Object Types"]
    assert workbook["Vocabularies"]["A3"].value == "ACTIVITY_STATUS"

    rows = list(workbook["Object Types"].values)
    assert rows[0][0] == "SAMPLE_TYPE"
    assert rows[1][:5] == (
        "Code",
        "Description",
        "Auto generate codes",
        "Validation script",
        "Generated code prefix",
    )
    assert rows[2][:5] == (
        "SIMULATION",
        Simulation.defs.description,
        "TRUE",
        None,
        "SIMUL",
    )

    end = 4 + len(Simulation.properties)
    props = {row[0]: dict(zip(rows[3], row, strict=True)) for row in rows[4:end]}
    assert list(props) == [
        "NAME" if prop.code == "$NAME" else prop.code for prop in Simulation.properties
    ]
    assert all(prop["Dynamic script"] is None for prop in props.values())
    assert props["NAME"]["Internal"] == "TRUE"
    assert props["NAME"]["Internal Assignment"] == "FALSE"
    assert props["INPUT"]["Internal"] == "FALSE"
    assert props["INPUT"]["Data type"] == "SAMPLE:ENTITY"
    assert props["INPUT"]["Multivalued"] == "TRUE"
    assert props["SIMULATED_SYSTEM"]["Data type"] == "SAMPLE"
    assert all(value is None for value in rows[end])
    assert rows[end + 1][0] == "SAMPLE_TYPE"


def test_vocabulary_workbook():
    """Keep terms in order and separate blocks even when a vocabulary is empty."""

    class Empty(Vocabulary):
        defs = VocabularyDef(code="EMPTY", description="=1+2")

    registry = SchemaRegistry(vocabularies=[Empty, ActivityStatus])
    content = export(registry.select_schema(), format="openbis_excel")
    workbook = load_workbook(BytesIO(content))

    assert workbook.sheetnames == ["Vocabularies"]
    sheet = workbook.active
    assert sheet["B3"].data_type == "s"
    assert list(sheet.values) == [
        ("VOCABULARY_TYPE", None, None),
        ("Code", "Description", None),
        ("EMPTY", "=1+2", None),
        (None, None, None),
        ("VOCABULARY_TYPE", None, None),
        ("Code", "Description", None),
        ("ACTIVITY_STATUS", "Activity status", None),
        ("Code", "Label", "Description"),
        ("PLANNED", "Planned", "The activity is planned."),
        ("COMPLETED", "Completed", "The activity has finished."),
    ]


def test_object_only_workbook():
    """Allow a partial workbook when referenced definitions already exist."""
    selection = SchemaRegistry(object_types=[Activity]).select_schema()
    content = export(selection, format="openbis_excel", include_dependencies=False)
    workbook = load_workbook(BytesIO(content))

    assert workbook.sheetnames == ["Object Types"]
    assert workbook.active.max_row == 4 + len(Activity.properties)


def test_empty_workbook():
    """Reject an empty selection rather than creating a blank worksheet."""
    with pytest.raises(ValueError, match="empty schema selection"):
        export(SchemaRegistry().select_schema(), format="openbis_excel")


def test_oversized_cell():
    """Fail before any description can be truncated silently."""

    class Oversized(Vocabulary):
        defs = VocabularyDef(code="LONG", description="x" * 32768)

    selection = SchemaRegistry(vocabularies=[Oversized]).select_schema()
    with pytest.raises(ValueError, match="LONG.*Description.*32767"):
        export(selection, format="openbis_excel")


@pytest.mark.parametrize("format", ["json", "json_schema"])
def test_excel_option_rejected_for_json(format):
    """Reject Excel-specific options instead of silently ignoring them."""
    selection = SchemaRegistry(object_types=[Root]).select_schema()

    with pytest.raises(ValueError, match="include_dependencies"):
        export(selection, format=format, include_dependencies=False)


def test_invalid_dependency_flag():
    """Reject strings such as 'false' that Python would treat as true."""
    selection = SchemaRegistry(object_types=[Root]).select_schema()

    with pytest.raises(TypeError, match="include_dependencies"):
        export(selection, format="openbis_excel", include_dependencies="false")


def test_failed_excel_export(tmp_path):
    """Preserve the previous file when a required vocabulary is missing."""
    registry = SchemaRegistry(object_types=[Activity, Entity, Person])
    selection = registry.select_schema(object_types=[Activity])
    path = tmp_path / "activity.xlsx"
    path.write_bytes(b"previous")

    with pytest.raises(KeyError, match="ACTIVITY_STATUS"):
        export(
            selection, format="openbis_excel", include_dependencies=True, output=path
        )

    assert path.read_bytes() == b"previous"
