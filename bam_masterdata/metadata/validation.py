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
from collections.abc import Iterator
from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

from bam_masterdata.metadata.definitions import DataType, PropertyTypeDef
from bam_masterdata.metadata.entities import ObjectType

if TYPE_CHECKING:
    from bam_masterdata.metadata.registry import SchemaRegistry


@dataclass(frozen=True)
class SchemaIssue:
    """
    Describe a problem with an object type or an effective property assignment.

    Hierarchy issues omit property_code. target_code identifies an ancestor or
    reference target. Property conflicts identify the first registered type
    using the code and all differing definition fields.
    """

    kind: Literal[
        "unknown_vocabulary",
        "unknown_object_type",
        "conflicting_property_definition",
        "missing_ancestor",
        "ancestor_mismatch",
        "ambiguous_hierarchy",
    ]
    object_code: str
    property_code: str | None = None
    target_code: str | None = None
    first_object_code: str | None = None
    differing_fields: tuple[str, ...] = ()

    def __str__(self) -> str:
        """Identify the affected type or property and the cause of the failure."""
        if self.kind == "missing_ancestor":
            return f"{self.object_code} requires unregistered ancestor {self.target_code!r}."
        if self.kind == "ancestor_mismatch":
            return (
                f"{self.object_code} inherits from a different class than the one "
                f"registered as {self.target_code!r}."
            )
        if self.kind == "ambiguous_hierarchy":
            return (
                f"{self.object_code} has multiple ObjectType parents in its hierarchy."
            )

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


@dataclass(frozen=True)
class InstanceIssue:
    """
    Describe a problem with one record or one of its assigned properties.

    object_code identifies the declared schema type. The exception holds the
    record identifier.
    An ambiguous local hierarchy has no unique object code.
    """

    kind: Literal[
        "unregistered_type", "type_mismatch", "ambiguous_hierarchy", "missing_mandatory"
    ]
    object_code: str | None = None
    property_code: str | None = None

    def __str__(self) -> str:
        """Explain the failure without including the submitted property value."""
        if self.kind == "ambiguous_hierarchy":
            return "The instance has multiple ObjectType parents in its hierarchy."
        if self.kind == "unregistered_type":
            return f"Object type {self.object_code!r} is not registered."
        if self.kind == "type_mismatch":
            return f"A different class is registered as {self.object_code!r}."
        return f"{self.object_code}.{self.property_code} requires a value."


class InstanceValidationError(ValueError):
    """Report one record's validation issues in property declaration order."""

    def __init__(
        self, version: str | None, instance: ObjectType, errors: list[InstanceIssue]
    ) -> None:
        self.version = version
        self.instance_code = instance.code
        self.errors = tuple(errors)
        heading = (
            f"Instance validation failed for {type(instance).__name__} "
            f"({instance.code or 'no code'}) in {version or 'an unversioned schema'}"
        )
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


def _hierarchy_issues(
    registry: "SchemaRegistry", cls: type[ObjectType]
) -> Iterator[SchemaIssue]:
    """
    Check every declared ancestor by code and Python class identity.

    The final class is the registered type itself. An ambiguous hierarchy
    has no unique path, so report it and leave property checks to the caller.
    """
    code = cls.defs.code
    try:
        hierarchy = cls.get_hierarchy_classes()
    except ValueError:
        yield SchemaIssue("ambiguous_hierarchy", code)
        return

    for ancestor in hierarchy[:-1]:
        target = ancestor.defs.code
        if not registry.has_object_type(target):
            yield SchemaIssue("missing_ancestor", code, target_code=target)
        elif registry.get_object_type(target) is not ancestor:
            yield SchemaIssue("ancestor_mismatch", code, target_code=target)


def validate_schema(registry: "SchemaRegistry") -> None:
    """
    Check object hierarchies, reference targets and shared property definitions.

    Check declared ancestors before each type's effective property assignments.
    The special target (ALL) allows any registered object type. Compare each
    reuse of a property code with its first occurrence in registry order.

    ```flowchart TD
        A["Registered object type"] --> B["Check declared ancestors"]
        B --> C["Iterate over effective properties"]
        C --> D["Check vocabulary and object references"]
        D --> E["Compare shared property definitions"]
        E --> F{"More properties?"}
        F -->|Yes| C
        F -->|No| G{"More object types?"}
        G -->|Yes| A
        G -->|No| H{"Issues collected?"}
        H -->|Yes| I["Raise SchemaValidationError"]
        H -->|No| J["Return None"]
    ```

    Raises:
        SchemaValidationError: If any hierarchy, reference or shared definition
            is inconsistent. All issues are reported in registry order.
    """
    errors: list[SchemaIssue] = []
    first_by_code: dict[str, tuple[str, PropertyTypeDef]] = {}

    for cls in registry.object_types:
        errors.extend(_hierarchy_issues(registry, cls))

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


def _is_missing(prop: PropertyTypeDef, value: object) -> bool:
    """Treat absent values, blank text and empty reference selections as missing."""
    if value is None:
        return True
    if prop.data_type in (DataType.VARCHAR, DataType.MULTILINE_VARCHAR):
        return isinstance(value, str) and not value.strip()
    return prop.multivalued and value == []


def validate_instance(registry: "SchemaRegistry", instance: ObjectType) -> None:
    """
    Validate membership and collect missing mandatory values for one record.

    The nearest explicitly declared type determines registry membership.
    The concrete class supplies the effective assignments, including local
    overrides in either direction. Referenced records are not visited.

    Raises:
        TypeError: If the argument is not a concrete ObjectType instance.
        InstanceValidationError: If membership fails or required values are missing.
    """
    cls = type(instance)
    if not isinstance(instance, ObjectType) or cls is ObjectType:
        raise TypeError("Expected an instance of an ObjectType subclass.")

    try:
        declared = cls.get_hierarchy_classes()[-1]
    except ValueError as exc:
        raise InstanceValidationError(
            registry.version, instance, [InstanceIssue("ambiguous_hierarchy")]
        ) from exc

    code = declared.defs.code
    if not registry.has_object_type(code):
        raise InstanceValidationError(
            registry.version, instance, [InstanceIssue("unregistered_type", code)]
        )
    if registry.get_object_type(code) is not declared:
        raise InstanceValidationError(
            registry.version, instance, [InstanceIssue("type_mismatch", code)]
        )

    errors = [
        InstanceIssue("missing_mandatory", code, prop.code)
        for prop in cls.properties
        if prop.mandatory and _is_missing(prop, instance._values.get(prop.code))
    ]
    if errors:
        raise InstanceValidationError(registry.version, instance, errors)
