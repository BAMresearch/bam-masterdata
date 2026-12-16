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
    while preserving their original positions.
    """

    defs: ClassVar[ObjectTypeDef]
    properties: ClassVar[tuple[PropertyTypeAssignment, ...]]
    _properties_by_code: ClassVar[Mapping[str, PropertyTypeAssignment]]

    def __init_subclass__(cls) -> None:
        """Resolve property overrides and index the effective assignments."""
        super().__init_subclass__()

        # getattr() allows someone to extend an existing schema locally without necessarily defining a new object type in the masterdata
        if not isinstance(getattr(cls, "defs", None), ObjectTypeDef):
            raise TypeError(f"{cls.__name__}.defs must be an ObjectTypeDef.")

        for name in ("properties", "_properties_by_code", "code"):
            if name in vars(cls):
                raise TypeError(f"{cls.__name__}.{name} is reserved.")

        # Resolve overrides by attribute name, preserving inherited positions.
        by_name: dict[str, PropertyTypeAssignment] = {}
        for base in reversed(cls.__mro__):
            for name, value in vars(base).items():
                if isinstance(value, PropertyTypeAssignment):
                    by_name[name] = value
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
