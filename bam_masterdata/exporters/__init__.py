from pathlib import Path

from bam_masterdata.exporters.excel import export_schema as _export_excel
from bam_masterdata.exporters.json import export_schema as _export_json
from bam_masterdata.exporters.json_schema import export_schema as _export_json_schema
from bam_masterdata.metadata.selection import SchemaSelection


def export(
    payload: SchemaSelection,
    *,
    format: str = "json",
    output: str | Path | None = None,
    include_dependencies: bool | None = None,
) -> str | bytes:
    """
    Serialize a schema selection and optionally write it to a file.

    Return text for "json" and "json_schema", or XLSX bytes for "openbis_excel".
    Excel includes referenced object types and vocabularies by default.
    Pass include_dependencies=False to export only the selected definitions.

    Create missing parent directories and replace the output file only after
    serialization succeeds.

    Raises:
        TypeError: The payload or dependency flag has an invalid type.
        ValueError: The format, option combination or selection is invalid.
        KeyError: A required definition is missing from the registry.
    """
    if not isinstance(payload, SchemaSelection):
        raise TypeError("Expected a SchemaSelection.")

    if include_dependencies is not None:
        if format != "openbis_excel":
            raise ValueError(
                "include_dependencies is only supported for openbis_excel."
            )
        if not isinstance(include_dependencies, bool):
            raise TypeError("include_dependencies must be a boolean.")

    content: str | bytes
    if format == "json":
        content = _export_json(payload)
    elif format == "json_schema":
        content = _export_json_schema(payload)
    elif format == "openbis_excel":
        if include_dependencies is None:
            content = _export_excel(payload)
        else:
            content = _export_excel(payload, include_dependencies=include_dependencies)
    else:
        raise ValueError(f"Unsupported export format: {format!r}.")

    if output is not None:
        path = Path(output)
        path.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(content, bytes):
            path.write_bytes(content)
        else:
            path.write_text(content, encoding="utf-8")

    return content
