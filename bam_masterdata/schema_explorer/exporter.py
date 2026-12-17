from pathlib import Path

from bam_masterdata.metadata.definitions import DataType, PropertyTypeAssignment
from bam_masterdata.metadata.entities import ObjectType
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.validation import SchemaValidationError
from bam_masterdata.schema_explorer.models import SchemaEdge, SchemaExport, SchemaNode


def _property_origins(cls: type[ObjectType]) -> dict[str, str]:
    """Identify the declaration of each effective assignment, including overrides."""
    by_name = {}

    for base in reversed(cls.__mro__):
        for name, value in vars(base).items():
            if isinstance(value, PropertyTypeAssignment):
                owner = getattr(base, "defs", cls.defs)
                by_name[name] = (value.code, owner.code)

    return dict(by_name.values())


def export_schema(registry: SchemaRegistry) -> SchemaExport:
    """
    Build a deterministic graph without instantiating scientific records.

    Keep schema issues visible while excluding edges with missing or ambiguous
    endpoints. Discovery and registration errors remain fatal.

    Args:
        registry: Discovered registry containing the v1 schema definitions.

    Returns:
        The object type nodes, relationships and schema validation issues.

    Raises:
        ValueError: If the registry does not represent v1.
    """
    if registry.version != "v1":
        raise ValueError("The Schema Explorer requires a v1 registry.")

    schema = SchemaExport(version=registry.version)

    try:
        registry.validate_schema()
    except SchemaValidationError as exc:
        schema.issues.extend(exc.errors)

    ambiguous = {
        i.object_code for i in schema.issues if i.kind == "ambiguous_hierarchy"
    }

    registered = set(registry.object_types)

    for cls in sorted(registered, key=lambda item: item.defs.code):
        code = cls.defs.code

        # Object type node with its effective property assignments.
        schema.nodes.append(
            SchemaNode(
                id=code,
                name=cls.__name__,
                description=cls.defs.description,
                iri=cls.defs.iri or [],
                properties=list(cls.properties),
                property_origins=_property_origins(cls),
            )
        )

        # Direct inheritance relationship.
        hierarchy = [] if code in ambiguous else cls.get_hierarchy_classes()

        if len(hierarchy) > 1 and hierarchy[-2] in registered:
            schema.edges.append(
                SchemaEdge(
                    source=hierarchy[-2].defs.code,
                    target=code,
                    type="inheritance",
                )
            )

        # OBJECT reference relationships.
        for prop in cls.properties:
            target = prop.object_code

            if (
                prop.data_type != DataType.OBJECT
                or target is None
                or target == "(ALL)"
                or not registry.has_object_type(target)
            ):
                continue

            schema.edges.append(
                SchemaEdge(
                    source=code,
                    target=target,
                    type="object_reference",
                    property_code=prop.code,
                    mandatory=prop.mandatory,
                    multivalued=prop.multivalued,
                )
            )

    schema.edges.sort(key=lambda e: (e.source, e.target, e.type, e.property_code or ""))

    return schema


def write_schema(schema: SchemaExport, output: str | Path) -> None:
    """
    Write an exported schema to a UTF-8 encoded JSON file.

    Create missing parent directories and preserve the serialization
    rules defined by the Schema Explorer models.

    Args:
        schema: Schema representation produced by export_schema().
        output: Destination path for the generated JSON file.
    """
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(schema.model_dump_json(indent=2) + "\n", encoding="utf-8")
