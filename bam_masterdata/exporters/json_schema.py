import json
from urllib.parse import quote

from bam_masterdata.metadata.definitions import DataType, PropertyTypeAssignment
from bam_masterdata.metadata.entities import ObjectType
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.selection import SchemaSelection

_NONBLANK = {"type": "string", "pattern": r"\S"}

_VALUES = {
    DataType.VARCHAR: {"type": "string"},
    DataType.MULTILINE_VARCHAR: {"type": "string"},
    DataType.INTEGER: {"type": "integer"},
    DataType.REAL: {"type": "number"},
    DataType.BOOLEAN: {"type": "boolean"},
    DataType.DATE: {"type": "string", "format": "date"},
    DataType.TIMESTAMP: {"type": "string", "format": "date-time"},
    DataType.HYPERLINK: {
        "type": "string",
        "format": "uri",
        "pattern": r"^[Hh][Tt][Tt][Pp][Ss]?://[^/\s?#]\S*$",
    },
    DataType.XML: {"type": "string"},
    DataType.JSON: {"not": {"type": "null"}},
    DataType.OBJECT: {
        "oneOf": [
            _NONBLANK,
            {
                "type": "object",
                "properties": {"ref": _NONBLANK},
                "required": ["ref"],
                "additionalProperties": False,
            },
        ]
    },
}


def _property_schema(prop: PropertyTypeAssignment, registry: SchemaRegistry) -> dict:
    """Map one effective assignment, including vocabulary and cardinality rules."""
    element = prop.data_type.element_type

    if prop.vocabulary_code is not None:
        vocab = registry.get_vocabulary(prop.vocabulary_code)
        value = {"type": "string", "enum": [term.code for term in vocab.terms]}

    elif prop.mandatory and prop.data_type in (
        DataType.VARCHAR,
        DataType.MULTILINE_VARCHAR,
    ):
        value = _NONBLANK

    else:
        value = _VALUES[element or prop.data_type]

    if element is not None or prop.multivalued:
        value = {"type": "array", "items": value}

        if prop.multivalued and prop.mandatory:
            value["minItems"] = 1

    return {"title": prop.property_label, "description": prop.description, **value}


def _object_schema(cls: type[ObjectType], registry: SchemaRegistry) -> dict:
    """Describe a record using the final assignments after inheritance and overrides."""
    return {
        "title": cls.__name__,
        "description": cls.defs.description,
        "type": "object",
        "properties": {
            "code": _NONBLANK,
            "type": {"const": cls.defs.code},
            "properties": {
                "type": "object",
                "properties": {
                    p.code: _property_schema(p, registry) for p in cls.properties
                },
                "required": [p.code for p in cls.properties if p.mandatory],
                "additionalProperties": False,
            },
        },
        "required": ["type", "properties"],
        "additionalProperties": False,
    }


def export_schema(selection: SchemaSelection) -> str:
    """
    Generate a Draft 2020-12 schema for one record of any selected object type.

    References are checked structurally. Resolving their targets requires
    an archive or a server connection.

    Raises:
        ValueError: No object types were selected.
        KeyError: A referenced vocabulary is missing from the registry.
    """
    if not selection.object_types:
        raise ValueError("JSON Schema requires at least one object type.")

    definitions = {
        cls.defs.code: _object_schema(cls, selection.registry)
        for cls in selection.object_types
    }

    document = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$defs": definitions,
        "oneOf": [{"$ref": f"#/$defs/{quote(code)}"} for code in definitions],
    }

    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"
