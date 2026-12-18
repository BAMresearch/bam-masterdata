import json
import re
from tokenize import TokenError

from pint import Unit
from pint.errors import PintError

from bam_masterdata.metadata.definitions import DataType, PropertyTypeAssignment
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

    return {
        "Code": prop.code,
        "Mandatory": prop.mandatory,
        "Show in edit views": prop.show_in_edit_views,
        "Section": prop.section,
        "Property label": _property_label(prop),
        "Data type": _data_type(prop),
        "Vocabulary code": prop.vocabulary_code,
        "Description": _translated(prop.description, prop.description_de),
        "Metadata": metadata,
        "MultiValued": prop.multivalued,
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
