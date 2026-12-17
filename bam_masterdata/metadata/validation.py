"""
flowchart TD
    A["definitions.py"] --> B["entities.py"]
    B --> C["registry.py"]
    C --> D["discovery.py"]
    C --> E["validation.py"]
    E --> F["Schema validation"]
    E --> G["Instance validation"]
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from bam_masterdata.metadata.registry import SchemaRegistry


@dataclass(frozen=True)
class SchemaIssue:
    """
    Describe a validation failure on one effective property assignment.

    object_code identifies the affected type, including a type that inherits
    the property. target_code identifies the missing definition.
    """

    kind: Literal["unknown_vocabulary", "unknown_object_type"]
    object_code: str
    property_code: str
    target_code: str

    def __str__(self) -> str:
        """Format the affected property and its unresolved reference."""
        location = f"{self.object_code}.{self.property_code}"
        problem = self.kind.replace("_", " ")
        return f"{location} refers to an {problem} {self.target_code!r}."


class SchemaValidationError(ValueError):
    """Expose all issues from one validation pass in registry and property order."""

    def __init__(self, version: str | None, errors: list[SchemaIssue]) -> None:
        self.version = version
        self.errors = tuple(errors)
        heading = f"Schema validation failed for {version or 'an unversioned schema'}"
        super().__init__("\n".join([heading, *map(str, self.errors)]))


def validate_schema(registry: "SchemaRegistry") -> None:
    """
    Resolve vocabulary and object references within the selected registry.

    Inspect each type's effective properties after inheritance and overrides.
    The special target (ALL) allows any registered object type.

    Raises:
        SchemaValidationError: If any reference targets are missing. The
            errors tuple contains one issue per affected assignment.
    """
    errors: list[SchemaIssue] = []

    for cls in registry.object_types:
        for prop in cls.properties:
            vocab = prop.vocabulary_code
            target = prop.object_code

            if vocab is not None and not registry.has_vocabulary(vocab):
                errors.append(
                    SchemaIssue("unknown_vocabulary", cls.defs.code, prop.code, vocab)
                )

            if (
                target is not None
                and target != "(ALL)"
                and not registry.has_object_type(target)
            ):
                errors.append(
                    SchemaIssue("unknown_object_type", cls.defs.code, prop.code, target)
                )

    if errors:
        raise SchemaValidationError(registry.version, errors)
