"""
flowchart TD
    A["registry.py"] --> B["entities.py"]
    A --> C["definitions.py"]
    B --> C
    D["datamodel/v1/"] --> B
    D --> C
"""

from collections.abc import Iterable, Mapping
from pathlib import Path
from types import MappingProxyType
from typing import Self, TypeVar

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    PrivateAttr,
    model_validator,
)

from bam_masterdata.metadata import selection, validation
from bam_masterdata.metadata.entities import ObjectType, Vocabulary

_T = TypeVar("_T", ObjectType, Vocabulary)


def _index_by_code(classes: tuple[type[_T], ...]) -> Mapping[str, type[_T]]:
    """Index explicit schema definitions by their exact codes."""
    index: dict[str, type[_T]] = {}

    for cls in classes:
        if "defs" not in vars(cls):
            raise ValueError(f"{cls.__name__} must declare its own defs.")

        code = cls.defs.code
        if code in index:
            previous = index[code]

            if previous is cls:
                raise ValueError(f"{cls.__name__} is registered more than once.")

            raise ValueError(
                f"Duplicate code {code!r} in "
                f"{previous.__module__}.{previous.__qualname__} and "
                f"{cls.__module__}.{cls.__qualname__}."
            )

        index[code] = cls

    return MappingProxyType(index)


class SchemaRegistry(BaseModel):
    """Index explicitly registered object types and vocabularies for one schema."""

    model_config = ConfigDict(extra="forbid", frozen=True)

    version: str | None = None
    source_root: Path | None = Field(default=None, exclude=True, repr=False)
    object_types: tuple[type[ObjectType], ...] = ()
    vocabularies: tuple[type[Vocabulary], ...] = ()

    _object_types_by_code: Mapping[str, type[ObjectType]] = PrivateAttr()
    _vocabularies_by_code: Mapping[str, type[Vocabulary]] = PrivateAttr()

    @model_validator(mode="after")
    def validate_and_index(self) -> Self:
        """Build independent indexes for object types and vocabularies."""
        self._object_types_by_code = _index_by_code(self.object_types)
        self._vocabularies_by_code = _index_by_code(self.vocabularies)
        return self

    def get_object_type(self, code: str) -> type[ObjectType]:
        """Return the object type with the given code or raise KeyError."""
        return self._object_types_by_code[code]

    def get_vocabulary(self, code: str) -> type[Vocabulary]:
        """Return the vocabulary with the given code or raise KeyError."""
        return self._vocabularies_by_code[code]

    def has_object_type(self, code: str) -> bool:
        """Check whether an object type is registered."""
        return code in self._object_types_by_code

    def has_vocabulary(self, code: str) -> bool:
        """Check whether a vocabulary is registered."""
        return code in self._vocabularies_by_code

    def validate_schema(self) -> None:
        """
        Check object hierarchies, reference targets and shared property definitions.

        Raises:
            SchemaValidationError: If any of these checks fail. The exception
                contains all issues in registry order.
        """
        validation.validate_schema(self)

    def validate_instance(self, instance: ObjectType) -> None:
        """
        Check membership, mandatory values and references for one record.

        Respect local overrides and check linked objects without following
        their references. Resolution of openBIS identifiers and permIDs
        requires a server connection.

        Raises:
            TypeError: If the argument is not a concrete ObjectType instance.
            InstanceValidationError: If membership or property checks fail.
        """
        validation.validate_instance(self, instance)

    def select_schema(
        self,
        *,
        object_types: Iterable[str | type[ObjectType]] | None = None,
        vocabularies: Iterable[str | type[Vocabulary]] | None = None,
        modules: Iterable[str] | None = None,
        paths: Iterable[str | Path] | None = None,
        include_descendants: bool = False,
    ) -> selection.SchemaSelection:
        """Select registered definitions by code, class, module or source path."""
        return selection.select_schema(
            self,
            object_types=object_types,
            vocabularies=vocabularies,
            modules=modules,
            paths=paths,
            include_descendants=include_descendants,
        )
