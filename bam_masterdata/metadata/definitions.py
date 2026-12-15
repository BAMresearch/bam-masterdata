import datetime
import re
from enum import StrEnum
from urllib.parse import urlsplit

from pydantic import BaseModel, Field, field_validator


class DataType(StrEnum):
    """Data types supported by bam-masterdata property definitions."""

    BOOLEAN = "BOOLEAN"
    CONTROLLEDVOCABULARY = "CONTROLLEDVOCABULARY"
    DATE = "DATE"
    HYPERLINK = "HYPERLINK"
    INTEGER = "INTEGER"
    MULTILINE_VARCHAR = "MULTILINE_VARCHAR"
    OBJECT = "OBJECT"
    SAMPLE = "SAMPLE"
    REAL = "REAL"
    TIMESTAMP = "TIMESTAMP"
    VARCHAR = "VARCHAR"
    XML = "XML"
    JSON = "JSON"

    @property
    def pytype(self) -> type | None:
        """
        Return the Python type associated with the data type.

        Returns:
            The corresponding Python type, or None if the data type
            requires specialized handling.
        """
        return _PYTHON_TYPES.get(self)


_PYTHON_TYPES: dict[DataType, type] = {
    DataType.BOOLEAN: bool,
    DataType.DATE: datetime.date,
    DataType.HYPERLINK: str,
    DataType.INTEGER: int,
    DataType.MULTILINE_VARCHAR: str,
    DataType.REAL: float,
    DataType.TIMESTAMP: datetime.datetime,
    DataType.VARCHAR: str,
}


_PREV_VERSION_PATTERN = re.compile(r"[A-Za-z0-9_$.]+:v[0-9]+")  # ex: "INSTRUMENT:v0"
_ONTOLOGY_ID_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9]*_[0-9]+")  # ex: "BFO_0000001"


class EntityDef(BaseModel):
    """
    Base class for metadata definitions.

    Provides the common attributes shared by entity types, property
    definitions, property assignments and vocabulary terms.
    """

    code: str = Field(
        pattern=r"^[\w$.+-]+$",
        description="""
        Code identifying the definition within its scope.

        Examples include `EXPERIMENTAL_STEP`, `$NAME` and `WELDING_EQUIPMENT.INSTRUMENT`.
        """,
    )

    description: str = Field(
        description="Human-readable description of the definition.",
    )

    description_de: str | None = Field(
        default=None,
        description="Optional German translation of the description.",
    )

    prev_versions: list[str] | None = Field(
        default=None,
        min_length=1,
        description="""
        References to previous definitions from which this definition
        originates. Each reference follows the format `<code>:v<number>`.

        Example: ["SAMPLE:v0", "SAMPLE_NDT:v0"].
        """,
    )

    iri: list[str] | None = Field(
        default=None,
        min_length=1,
        description="""
        Ontology references associated with this definition.

        Each reference must be an HTTP(S) IRI or an OBO-style ontology
        identifier, such as `https://w3id.org/pmd/co/PMD_0000001`
        or `BFO_0000001`.
        """,
    )

    @field_validator("description", "description_de")
    @classmethod
    def strip_description(cls, value: str | None) -> str | None:
        """Remove leading and trailing whitespace from descriptions."""
        return value.strip() if value is not None else None

    @field_validator("prev_versions", "iri")
    @classmethod
    def validate_unique_references(cls, value: list[str] | None) -> list[str] | None:
        """Ensure that references are unique within each field."""
        if value is not None and len(value) != len(set(value)):
            raise ValueError("Duplicate references are not allowed.")
        return value

    @field_validator("prev_versions")
    @classmethod
    def validate_prev_versions(cls, value: list[str] | None) -> list[str] | None:
        """Validate references to previous schema definitions."""
        for reference in value or ():
            if not _PREV_VERSION_PATTERN.fullmatch(reference):
                raise ValueError(f"Invalid previous version reference {reference!r}.")
        return value

    @field_validator("iri")
    @classmethod
    def validate_iri(cls, value: list[str] | None) -> list[str] | None:
        """Validate ontology references."""
        for reference in value or ():
            if _ONTOLOGY_ID_PATTERN.fullmatch(reference):
                continue

            try:
                parsed = urlsplit(reference)
                valid = (
                    parsed.scheme in {"http", "https"}
                    and bool(parsed.hostname)
                    and not any(char.isspace() for char in reference)
                )
            except ValueError:
                valid = False

            if not valid:
                raise ValueError(f"Invalid ontology reference {reference!r}.")

        return value


class ObjectTypeDef(EntityDef):
    """
    Definition of an object type and its instance code generation settings.
    """

    code_prefix: str = Field(
        min_length=1,
        pattern=r"^\S+$",
        description="""
        Prefix used when generating identifiers for instances of
        this object type. It should be short, meaningful and
        distinguishable from the prefixes of other object types.

        Examples include `SAMP`, `INSTR` and `THERM_SETUP`.
        """,
    )
