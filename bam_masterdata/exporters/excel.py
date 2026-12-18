import json
import re
from collections.abc import Iterable, Mapping
from io import BytesIO
from tokenize import TokenError

from openpyxl import Workbook
from openpyxl.cell import Cell
from openpyxl.worksheet.worksheet import Worksheet
from pint import Unit
from pint.errors import PintError

from bam_masterdata.metadata.definitions import (
    DataType,
    PropertyTypeAssignment,
    VocabularyTerm,
)
from bam_masterdata.metadata.selection import SchemaSelection


def _translated(english: str, german: str | None) -> str:
    """Combine translations once, preserving URLs in the English text."""
    if german is None or english.endswith(f"//{german}"):
        return english
    return f"{english}//{german}"


def _property_label(prop: PropertyTypeAssignment) -> str:
    """Add units to the English label and check the final bilingual length."""
    label = _translated(prop.property_label, prop.property_label_de)

    if prop.units is not None:
        parts = re.split(r"(?<!:)//", label, maxsplit=1)
        if "[" in parts[0] or "]" in parts[0]:
            match = re.fullmatch(r"[^\[\]]+ in \[([^\[\]]+)\]", parts[0])
            try:
                valid = match is not None and Unit(match[1]) == Unit(prop.units)
            except (PintError, ValueError, TokenError, ArithmeticError, AssertionError):
                valid = False
            if not valid:
                raise ValueError(f"{prop.code}: expected units in [{prop.units}].")
        else:
            parts[0] += f" in [{prop.units}]"
        label = "//".join(parts)

    if len(label) > 128:
        raise ValueError(f"{prop.code}: property label exceeds 128 characters.")
    return label


def _data_type(prop: PropertyTypeAssignment) -> str:
    """Preserve native types and encode the declared object reference target."""
    if prop.data_type != DataType.OBJECT:
        return prop.data_type.value
    return "SAMPLE" if prop.object_code == "(ALL)" else f"SAMPLE:{prop.object_code}"


def _property_row(prop: PropertyTypeAssignment) -> dict[str, str | bool | None]:
    """Map one effective assignment to Excel cells without changing the model."""
    metadata = None
    if prop.metadata is not None:
        metadata = json.dumps(
            prop.metadata, ensure_ascii=False, allow_nan=False, sort_keys=True
        )

    is_name = prop.code == "$NAME"

    return {
        "Code": "NAME" if is_name else prop.code,
        "Internal": is_name,
        "Internal Assignment": False,
        "Mandatory": prop.mandatory,
        "Show in edit views": prop.show_in_edit_views,
        "Section": prop.section,
        "Property label": _property_label(prop),
        "Data type": _data_type(prop),
        "Vocabulary code": prop.vocabulary_code,
        "Description": _translated(prop.description, prop.description_de),
        "Metadata": metadata,
        "Dynamic script": None,
        "Multivalued": prop.multivalued,
    }


def _excel_selection(
    selection: SchemaSelection, *, include_dependencies: bool
) -> SchemaSelection:
    """
    Expand an Excel selection through effective property assignments.

    Follow declared object targets once and include their vocabularies.
    Unrestricted references add no targets. Inheritance alone adds no types.

    Raises:
        KeyError: A required object type or vocabulary is missing.
    """
    if not include_dependencies:
        return selection

    registry = selection.registry
    objects = set(selection.object_types)
    vocabularies = set(selection.vocabularies)
    pending = list(selection.object_types)

    while pending:
        cls = pending.pop()
        for prop in cls.properties:
            if prop.vocabulary_code is not None:
                vocabularies.add(registry.get_vocabulary(prop.vocabulary_code))

            if prop.object_code is None or prop.object_code == "(ALL)":
                continue

            target = registry.get_object_type(prop.object_code)
            if target not in objects:
                objects.add(target)
                pending.append(target)

    return registry.select_schema(object_types=objects, vocabularies=vocabularies)


def _term_row(term: VocabularyTerm) -> dict[str, str]:
    """Format a vocabulary term using the same translations as property labels."""
    return {
        "Code": term.code,
        "Label": _translated(term.label, term.label_de),
        "Description": _translated(term.description, term.description_de),
    }


def _write_table(
    sheet: Worksheet, rows: Iterable[Mapping[str, str | bool | None]]
) -> None:
    """
    Write one header followed by its data rows, omitting empty tables.

    Write booleans as uppercase text to match openBIS 7.0.0 exports.
    Keep strings literal even when Excel would interpret them as formulas
    or errors. Reject oversized text before openpyxl silently truncates it.
    """
    for index, row in enumerate(rows):
        if index == 0:
            sheet.append(list(row))

        cells = []
        for column, value in row.items():
            if isinstance(value, bool):
                value = "TRUE" if value else "FALSE"

            if isinstance(value, str) and len(value) > 32767:
                raise ValueError(f"{row['Code']}: {column} exceeds 32767 characters.")

            cell = Cell(sheet, value=value)
            if isinstance(value, str):
                cell.data_type = "s"
            cells.append(cell)

        sheet.append(cells)


def export_schema(
    selection: SchemaSelection, *, include_dependencies: bool = True
) -> bytes:
    """
    Serialize a schema selection as an in-memory openBIS Excel workbook.

    Write vocabularies before object types and include effective assignments.
    Omit unused sheets and separate consecutive definitions by one blank row.

    Raises:
        KeyError: A requested dependency is missing.
        ValueError: The selection is empty or a value exceeds a format limit.
    """
    selected = _excel_selection(selection, include_dependencies=include_dependencies)
    if not selected.object_types and not selected.vocabularies:
        raise ValueError("Cannot export an empty schema selection to Excel.")

    workbook = Workbook()
    workbook.remove(workbook.active)

    if selected.vocabularies:
        sheet = workbook.create_sheet("Vocabularies")
        for index, vocab in enumerate(selected.vocabularies):
            if index:
                sheet.append([])
            sheet.append(["VOCABULARY_TYPE"])

            vocab_def = vocab.defs
            vocabulary = {
                "Code": vocab_def.code,
                "Description": _translated(
                    vocab_def.description, vocab_def.description_de
                ),
            }
            _write_table(sheet, [vocabulary])
            _write_table(sheet, (_term_row(term) for term in vocab.terms))

    if selected.object_types:
        sheet = workbook.create_sheet("Object Types")
        for index, cls in enumerate(selected.object_types):
            if index:
                sheet.append([])
            sheet.append(["SAMPLE_TYPE"])

            obj = cls.defs
            definition = {
                "Code": obj.code,
                "Description": _translated(obj.description, obj.description_de),
                "Auto generate codes": True,
                "Validation script": None,
                "Generated code prefix": obj.code_prefix,
            }
            _write_table(sheet, [definition])
            _write_table(sheet, (_property_row(prop) for prop in cls.properties))

    with BytesIO() as output:
        workbook.save(output)
        return output.getvalue()
