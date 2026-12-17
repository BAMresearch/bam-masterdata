"""
flowchart TD
    A["datamodel/v1/"] --> B["discovery.py"]
    B --> C["SchemaRegistry"]
    C --> D["Schema validation"]
    C --> E["openBIS synchronization"]
    C --> F["Schema Explorer"]
    C --> G["Metadata export"]
"""

import re
from collections.abc import Iterator
from importlib import import_module
from operator import attrgetter
from pathlib import Path
from pkgutil import walk_packages
from types import ModuleType

from bam_masterdata.metadata.entities import ObjectType, Vocabulary
from bam_masterdata.metadata.registry import SchemaRegistry

_DATAMODEL = "bam_masterdata.datamodel"


def _iter_modules(package: ModuleType) -> Iterator[ModuleType]:
    """Include the package itself and import each submodule as it is found."""
    yield package

    for info in walk_packages(package.__path__, prefix=f"{package.__name__}."):
        yield import_module(info.name)


def discover_schema(version: str) -> SchemaRegistry:
    """Discover all explicit object types and vocabularies in one datamodel version."""
    if not re.fullmatch(r"v[0-9]+", version):
        raise ValueError(f"Invalid datamodel version: {version!r}")

    name = f"{_DATAMODEL}.{version}"

    try:
        package = import_module(name)
    except ModuleNotFoundError as exc:
        if exc.name in {_DATAMODEL, name}:
            raise ValueError(f"Datamodel version {version!r} does not exist.") from exc
        raise

    object_types: set[type[ObjectType]] = set()
    vocabularies: set[type[Vocabulary]] = set()

    for module in _iter_modules(package):
        for cls in vars(module).values():
            if not isinstance(cls, type) or cls.__module__ != module.__name__:
                continue

            if "defs" not in vars(cls):
                continue

            if issubclass(cls, ObjectType):
                object_types.add(cls)
            elif issubclass(cls, Vocabulary):
                vocabularies.add(cls)

    order = attrgetter("__module__", "__qualname__")

    return SchemaRegistry(
        version=version,
        source_root=Path(next(iter(package.__path__))).resolve(),
        object_types=tuple(sorted(object_types, key=order)),
        vocabularies=tuple(sorted(vocabularies, key=order)),
    )
