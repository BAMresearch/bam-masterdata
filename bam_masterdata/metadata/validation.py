"""
flowchart TD
    A["definitions.py"] --> B["entities.py"]
    B --> C["registry.py"]
    C --> D["discovery.py"]
    C --> E["validation.py"]
    E --> F["Schema validation"]
    E --> G["Instance validation"]
"""

import json
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from bam_masterdata.metadata.definitions import PropertyTypeDef

if TYPE_CHECKING:
    from bam_masterdata.metadata.registry import SchemaRegistry


@dataclass(frozen=True)
class SchemaIssue:
    """
    Describe a problem with an effective property assignment.

    Missing references identify the target code. Conflicts identify the first
    registered type using this property code and all differing definition fields.
    """

    kind: Literal[
        "unknown_vocabulary", "unknown_object_type", "conflicting_property_definition"
    ]
    object_code: str
    property_code: str
    target_code: str | None = None
    first_object_code: str | None = None
    differing_fields: tuple[str, ...] = ()

    def __str__(self) -> str:
        """Identify the affected assignment and the cause of the failure."""
        location = f"{self.object_code}.{self.property_code}"
        if self.kind == "conflicting_property_definition":
            first = f"{self.first_object_code}.{self.property_code}"
            fields = ", ".join(self.differing_fields)
            return f"{location} differs from {first} in {fields}."

        problem = self.kind.replace("_", " ")
        return f"{location} refers to an {problem} {self.target_code!r}."


class SchemaValidationError(ValueError):
    """Expose all issues from one validation pass in registry and property order."""

    def __init__(self, version: str | None, errors: list[SchemaIssue]) -> None:
        self.version = version
        self.errors = tuple(errors)
        heading = f"Schema validation failed for {version or 'an unversioned schema'}"
        super().__init__("\n".join([heading, *map(str, self.errors)]))


def _definition_differences(
    first: PropertyTypeDef, current: PropertyTypeDef
) -> tuple[str, ...]:
    """
    Compare shared fields in declaration order, excluding assignment settings.

    Compare JSON metadata with sorted keys so object key order is irrelevant
    and booleans remain distinct from numbers.
    """
    differences = []

    for name in PropertyTypeDef.model_fields:
        left = getattr(first, name)
        right = getattr(current, name)

        if name == "metadata":
            left = json.dumps(left, sort_keys=True)
            right = json.dumps(right, sort_keys=True)

        if left != right:
            differences.append(name)

    return tuple(differences)


def validate_schema(registry: "SchemaRegistry") -> None:
    """
    Check reference targets and shared property definitions in one registry.

    Inspect each type's effective properties after inheritance and overrides.
    The special target (ALL) allows any registered object type. Compare each
    reuse of a property code with its first occurrence in registry order.

    Raises:
        SchemaValidationError: If references are unresolved or definitions
            conflict. Each assignment can contribute both kinds of issue.
    """
    errors: list[SchemaIssue] = []
    first_by_code: dict[str, tuple[str, PropertyTypeDef]] = {}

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

            owner, first = first_by_code.setdefault(prop.code, (cls.defs.code, prop))
            if first is prop:
                continue

            differences = _definition_differences(first, prop)
            if differences:
                errors.append(
                    SchemaIssue(
                        "conflicting_property_definition",
                        cls.defs.code,
                        prop.code,
                        first_object_code=owner,
                        differing_fields=differences,
                    )
                )

    if errors:
        raise SchemaValidationError(registry.version, errors)
