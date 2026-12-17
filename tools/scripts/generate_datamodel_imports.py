import argparse
import ast
from pathlib import Path

PACKAGE = Path(__file__).resolve().parents[2] / "bam_masterdata" / "datamodel"


def declares_object_type(node: ast.ClassDef) -> bool:
    """Recognize a local defs assignment without importing the datamodel."""
    for stmt in node.body:
        if isinstance(stmt, ast.Assign):
            targets = stmt.targets
        elif isinstance(stmt, ast.AnnAssign):
            targets = [stmt.target]
        else:
            continue

        if (
            any(isinstance(t, ast.Name) and t.id == "defs" for t in targets)
            and isinstance(stmt.value, ast.Call)
            and isinstance(stmt.value.func, ast.Name)
            and stmt.value.func.id == "ObjectTypeDef"
        ):
            return True

    return False


def render_imports(package: Path) -> str:
    """
    Generate explicit imports for all object types declared in v1.

    Traverse nested modules without executing them. Exclude vocabularies,
    imported classes and local extensions without their own definitions.

    Raises:
        ValueError: If multiple definitions share a Python class name
            or no object types are found.
    """
    modules: dict[str, list[str]] = {}
    owners: dict[str, str] = {}

    for path in sorted((package / "v1").rglob("*.py")):
        relative = path.relative_to(package).with_suffix("")

        if path.name == "__init__.py":
            relative = relative.parent

        module = ".".join(relative.parts)
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))

        for node in tree.body:
            if not isinstance(node, ast.ClassDef) or not declares_object_type(node):
                continue

            name = node.name

            if name in owners:
                raise ValueError(f"{name} declared in both {owners[name]} and {module}")

            owners[name] = module
            modules.setdefault(module, []).append(name)

    if not owners:
        raise ValueError("No v1 object types found.")

    lines = []

    for module, names in sorted(modules.items()):
        lines.append(f"from .{module} import (")

        for name in sorted(names, key=lambda n: (not n.isupper(), n.casefold())):
            lines.append(f"    {name},")

        lines.append(")")

    lines.extend(["", "__all__ = ["])
    lines.extend(f'    "{name}",' for name in sorted(owners))
    lines.append("]")

    return "\n".join(lines) + "\n"


def main() -> None:
    """Regenerate the public imports or check the committed file."""
    parser = argparse.ArgumentParser()

    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")

    args = parser.parse_args()

    output = PACKAGE / "__init__.py"
    expected = render_imports(PACKAGE)

    if output.exists() and output.read_text(encoding="utf-8") == expected:
        return

    if args.check:
        raise SystemExit("Outdated datamodel imports. Run with --write.")

    output.write_text(expected, encoding="utf-8")


if __name__ == "__main__":
    main()
