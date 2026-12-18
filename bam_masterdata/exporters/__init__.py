from pathlib import Path

from bam_masterdata.exporters.json import export_schema as _export_json
from bam_masterdata.exporters.json_schema import export_schema as _export_json_schema
from bam_masterdata.metadata.selection import SchemaSelection


def export(
    payload: SchemaSelection,
    *,
    format: str = "json",
    output: str | Path | None = None,
) -> str:
    """
    Return the serialized schema and optionally write it to a UTF-8 file.

    Use "json" for BAM definitions or "json_schema" for record validation.
    Create missing parent directories only after serialization succeeds.
    An existing output file is replaced.

    Raises:
        TypeError: The payload is not a schema selection.
        ValueError: The requested format is unsupported.
    """
    if not isinstance(payload, SchemaSelection):
        raise TypeError("Expected a SchemaSelection.")

    if format == "json":
        content = _export_json(payload)
    elif format == "json_schema":
        content = _export_json_schema(payload)
    else:
        raise ValueError(f"Unsupported export format: {format!r}.")

    if output is not None:
        path = Path(output)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    return content
