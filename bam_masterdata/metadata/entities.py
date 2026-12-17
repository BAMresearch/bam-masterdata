from collections.abc import Mapping
from types import MappingProxyType
from typing import ClassVar

from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
    VocabularyDef,
    VocabularyTerm,
)


class Vocabulary:
    """
    A controlled vocabulary whose terms are declared as class attributes.

    Terms are collected in declaration order and indexed by their codes.
    Each vocabulary must inherit directly from Vocabulary.
    """

    defs: ClassVar[VocabularyDef]
    terms: ClassVar[tuple[VocabularyTerm, ...]]
    _terms_by_code: ClassVar[Mapping[str, VocabularyTerm]]

    def __init_subclass__(cls) -> None:
        """Validate the declaration and index its terms by code."""
        super().__init_subclass__()

        if cls.__bases__ != (Vocabulary,):
            raise TypeError(f"{cls.__name__} must inherit directly from Vocabulary.")

        members = vars(cls)

        if not isinstance(members.get("defs"), VocabularyDef):
            raise TypeError(f"{cls.__name__}.defs must be a VocabularyDef.")

        for name in ("terms", "_terms_by_code", "get_term", "has_term"):
            if name in members:
                raise TypeError(f"{cls.__name__}.{name} is reserved.")

        terms: dict[str, VocabularyTerm] = {}
        for term in members.values():
            if not isinstance(term, VocabularyTerm):
                continue

            if term.code in terms:
                raise ValueError(
                    f"Duplicate term code {term.code!r} in vocabulary "
                    f"{cls.defs.code!r}."
                )

            terms[term.code] = term

        cls._terms_by_code = MappingProxyType(terms)
        cls.terms = tuple(terms.values())

    @classmethod
    def get_term(cls, code: str) -> VocabularyTerm:
        """Return the term with the given code or raise KeyError."""
        return cls._terms_by_code[code]

    @classmethod
    def has_term(cls, code: str) -> bool:
        """Check whether the vocabulary contains the given term code."""
        return code in cls._terms_by_code


class ObjectType:
    """
    An object schema defined by its metadata and property assignments.

    Properties are collected in declaration order, including inherited
    assignments. Subclasses can extend or override inherited properties
    while preserving their original positions. The property_origins mapping
    identifies the object type declaring each effective assignment by code.
    """

    code: str | None
    _values: dict[str, object]

    defs: ClassVar[ObjectTypeDef]

    properties: ClassVar[tuple[PropertyTypeAssignment, ...]] = ()
    property_origins: ClassVar[Mapping[str, str]] = MappingProxyType({})

    _properties_by_code: ClassVar[Mapping[str, PropertyTypeAssignment]] = (
        MappingProxyType({})
    )

    def __init_subclass__(cls) -> None:
        """Resolve property overrides and index the effective assignments."""
        super().__init_subclass__()

        # getattr() allows someone to extend an existing schema locally without necessarily defining a new object type in the masterdata
        if not isinstance(getattr(cls, "defs", None), ObjectTypeDef):
            raise TypeError(f"{cls.__name__}.defs must be an ObjectTypeDef.")

        for name in (
            "properties",
            "property_origins",
            "_properties_by_code",
            "_values",
            "code",
            "get_property",
            "has_property",
            "get_hierarchy_classes",
            "get_hierarchy",
            "get_hierarchy_path",
            "is_subtype_of",
        ):
            if name in vars(cls):
                raise TypeError(f"{cls.__name__}.{name} is reserved.")

        # Resolve overrides by attribute name, preserving inherited positions.
        by_name: dict[str, PropertyTypeAssignment] = {}
        origins: dict[str, str] = {}
        for base in reversed(cls.__mro__):
            for name, value in vars(base).items():
                if isinstance(value, PropertyTypeAssignment):
                    by_name[name] = value
                    origins[name] = getattr(base, "defs", cls.defs).code
                elif name in by_name:
                    raise TypeError(
                        f"{base.__name__}.{name} must be a PropertyTypeAssignment."
                    )

        # Ensure that each property code occurs only once.
        by_code: dict[str, PropertyTypeAssignment] = {}
        for prop in by_name.values():
            if prop.code in by_code:
                raise ValueError(
                    f"Duplicate property code {prop.code!r} in object type "
                    f"{cls.defs.code!r}."
                )

            by_code[prop.code] = prop

        cls._properties_by_code = MappingProxyType(by_code)
        cls.properties = tuple(by_code.values())
        cls.property_origins = MappingProxyType(
            {prop.code: origins[name] for name, prop in by_name.items()}
        )

    def __init__(self, *, code: str | None = None, **values: object) -> None:
        """
        Initialize an object using its Python property names.

        Args:
            code: Optional identifier of the object instance.
            **values: Values assigned to declared properties.
        """
        object.__setattr__(self, "_values", {})
        self.code = code

        for name, value in values.items():
            setattr(self, name, value)

    def __setattr__(self, name: str, value: object) -> None:
        """Allow only the instance code and declared property assignments."""
        if name == "code":
            if value is not None and not isinstance(value, str):
                raise TypeError("Object code must be a string or None.")
        elif not isinstance(getattr(type(self), name, None), PropertyTypeAssignment):
            raise AttributeError(f"{type(self).__name__} has no property {name!r}.")

        super().__setattr__(name, value)

    @classmethod
    def get_property(cls, code: str) -> PropertyTypeAssignment:
        """
        Return the property assignment identified by its exact code.

        Raises:
            KeyError: If the property is not assigned to this object type.
        """
        return cls._properties_by_code[code]

    @classmethod
    def has_property(cls, code: str) -> bool:
        """Check whether a property is declared or inherited."""
        return code in cls._properties_by_code

    @classmethod
    def get_hierarchy_classes(cls) -> list[type["ObjectType"]]:
        """
        Return the explicitly declared object type classes from root to leaf.

        The framework class ObjectType and intermediate subclasses without
        their own ObjectTypeDef are excluded.

        Raises:
            ValueError: If the hierarchy contains multiple ObjectType parents.
        """
        if cls is ObjectType:
            return []

        parents = [base for base in cls.__bases__ if issubclass(base, ObjectType)]

        if len(parents) > 1:
            raise ValueError(f"{cls.__name__} has multiple ObjectType parents.")

        hierarchy = parents[0].get_hierarchy_classes()

        if "defs" in vars(cls):
            hierarchy.append(cls)

        return hierarchy

    @classmethod
    def get_hierarchy(cls) -> list[str]:
        """
        Return the declared object type codes from root to leaf.

        Raises:
            ValueError: If the hierarchy contains multiple ObjectType parents.
        """
        return [base.defs.code for base in cls.get_hierarchy_classes()]

    @classmethod
    def get_hierarchy_path(cls) -> str:
        """Return the dot-separated object type hierarchy."""
        return ".".join(cls.get_hierarchy())

    @classmethod
    def is_subtype_of(cls, other: object) -> bool:
        """Check whether this object type is the given type or inherits from it."""
        return (
            isinstance(other, type)
            and issubclass(other, ObjectType)
            and issubclass(cls, other)
        )
