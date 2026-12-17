"""Generate the v1 JSON consumed by the Schema Explorer."""

from pathlib import Path

from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.schema_explorer.exporter import export_schema, write_schema

REPO_ROOT = Path(__file__).resolve().parents[2]
OUTPUT_DIR = REPO_ROOT / "frontend" / "public" / "data"


def main() -> None:
    """Export v1 and report validation issues without blocking local inspection."""
    registry = discover_schema("v1")
    schema = export_schema(registry)

    output = OUTPUT_DIR / f"schema-{schema.version}.json"

    write_schema(schema, output)

    print(f"Generated {output.relative_to(REPO_ROOT)}")
    print(
        f"{len(schema.nodes)} nodes, "
        f"{len(schema.edges)} edges, "
        f"{len(schema.issues)} issues"
    )

    for issue in schema.issues:
        print(f"  - {issue}")


if __name__ == "__main__":
    main()
