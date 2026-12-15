from collections.abc import Mapping
from types import MappingProxyType
from typing import ClassVar

from bam_masterdata.metadata.definitions import VocabularyDef, VocabularyTerm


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
