from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass
from inspect import getfile
from pathlib import Path
from typing import TYPE_CHECKING

from bam_masterdata.metadata.entities import ObjectType, Vocabulary

if TYPE_CHECKING:
    from bam_masterdata.metadata.registry import SchemaRegistry


@dataclass(frozen=True)
class SchemaSelection:
    """Keep the original registry and the requested classes in registry order."""

    registry: SchemaRegistry
    object_types: tuple[type[ObjectType], ...]
    vocabularies: tuple[type[Vocabulary], ...]


def _select_sources(
    registry: SchemaRegistry, modules: Iterable[str], paths: Iterable[str | Path]
) -> set[type]:
    """Match defining files and their parent packages relative to the version."""
    root = registry.source_root
    if root is None:
        raise ValueError("Module and path selection require a schema source root.")

    sources = {}
    for cls in (*registry.object_types, *registry.vocabularies):
        file = Path(getfile(cls)).resolve()
        relative = file.relative_to(root)
        module = (
            relative.parent if file.name == "__init__.py" else relative.with_suffix("")
        )
        sources[cls] = (file, ".".join(module.parts))

    selected = set()
    for name in modules:
        matches = {
            cls
            for cls, (_, module) in sources.items()
            if module == name or module.startswith(f"{name}.")
        }
        if not name or not matches:
            raise ValueError(f"No definitions found in module {name!r}.")
        selected.update(matches)

    for path in paths:
        target = (root / path).resolve()
        if ".." in Path(path).parts or root not in target.parents:
            raise ValueError(f"Invalid schema path {path!r}.")
        matches = {
            cls
            for cls, (file, _) in sources.items()
            if target == file or target in file.parents
        }
        if not matches:
            raise ValueError(f"No definitions found at {path!r}.")
        selected.update(matches)

    return selected


def select_schema(
    registry: SchemaRegistry,
    *,
    object_types: Iterable[str | type[ObjectType]] | None = None,
    vocabularies: Iterable[str | type[Vocabulary]] | None = None,
    modules: Iterable[str] | None = None,
    paths: Iterable[str | Path] | None = None,
    include_descendants: bool = False,
) -> SchemaSelection:
    """
    Combine exact codes, registered classes, dotted modules and source paths.

    Omitting every selector returns the full schema. Empty selectors contribute
    nothing. Packages and directories include nested modules. Descendants
    expand only the selected object types, without following references.

    Raises:
        KeyError: A code is absent from the requested namespace.
        ValueError: A class or source selector is invalid for this registry.
        TypeError: A bare string or path was passed instead of a collection.
    """
    selectors = (object_types, vocabularies, modules, paths)
    if all(value is None for value in selectors):
        return SchemaSelection(registry, registry.object_types, registry.vocabularies)

    if any(isinstance(value, (str, Path)) for value in selectors):
        raise TypeError("Pass selectors as collections, e.g. object_types=['SAMPLE'].")

    selected = set()
    for items, registered, lookup in (
        (object_types, registry.object_types, registry.get_object_type),
        (vocabularies, registry.vocabularies, registry.get_vocabulary),
    ):
        for item in items or ():
            cls = lookup(item) if isinstance(item, str) else item
            if cls not in registered:
                raise ValueError(f"Unregistered class for this selector: {cls!r}.")
            selected.add(cls)

    names, files = tuple(modules or ()), tuple(paths or ())
    if names or files:
        selected.update(_select_sources(registry, names, files))

    objects = tuple(cls for cls in registry.object_types if cls in selected)
    if include_descendants:
        objects = tuple(
            cls for cls in registry.object_types if issubclass(cls, objects)
        )

    return SchemaSelection(
        registry,
        objects,
        tuple(cls for cls in registry.vocabularies if cls in selected),
    )
