import datetime
import re
from enum import StrEnum
from tokenize import TokenError
from typing import Annotated, Self
from urllib.parse import urlsplit

from pint import UnitRegistry
from pint.errors import PintError
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    StringConstraints,
    field_validator,
    model_validator,
)


class DataType(StrEnum):
    """Data types supported by bam-masterdata property definitions."""

    VARCHAR = "VARCHAR"
    MULTILINE_VARCHAR = "MULTILINE_VARCHAR"
    HYPERLINK = "HYPERLINK"
    INTEGER = "INTEGER"
    REAL = "REAL"
    BOOLEAN = "BOOLEAN"
    DATE = "DATE"
    TIMESTAMP = "TIMESTAMP"
    CONTROLLEDVOCABULARY = "CONTROLLEDVOCABULARY"
    OBJECT = "OBJECT"
    XML = "XML"
    JSON = "JSON"
    ARRAY_STRING = "ARRAY_STRING"
    ARRAY_INTEGER = "ARRAY_INTEGER"
    ARRAY_REAL = "ARRAY_REAL"
    ARRAY_TIMESTAMP = "ARRAY_TIMESTAMP"

    @property
    def element_type(self) -> "DataType | None":
        """
        Return the data type of individual array elements.

        Returns:
            The corresponding scalar data type, or None if the
            data type does not represent an array.
        """
        return _ARRAY_ELEMENTS.get(self)

    @property
    def pytype(self) -> type | None:
        """
        Return the Python type associated with the data type.

        Array types return list. The data type of individual
        elements is available through element_type.

        Returns:
            The corresponding Python type, or None if the data type
            requires specialized handling.
        """
        if self.element_type is not None:
            return list

        return _PYTHON_TYPES.get(self)


_PYTHON_TYPES: dict[DataType, type] = {
    DataType.VARCHAR: str,
    DataType.MULTILINE_VARCHAR: str,
    DataType.HYPERLINK: str,
    DataType.INTEGER: int,
    DataType.REAL: float,
    DataType.BOOLEAN: bool,
    DataType.DATE: datetime.date,
    DataType.TIMESTAMP: datetime.datetime,
}
_ARRAY_ELEMENTS: dict[DataType, DataType] = {
    DataType.ARRAY_STRING: DataType.VARCHAR,
    DataType.ARRAY_INTEGER: DataType.INTEGER,
    DataType.ARRAY_REAL: DataType.REAL,
    DataType.ARRAY_TIMESTAMP: DataType.TIMESTAMP,
}


_UNIT_REGISTRY = UnitRegistry()


_CODE_PATTERN = r"[\w$.+-]+"
_PREV_VERSION_PATTERN = re.compile(rf"{_CODE_PATTERN}:v[0-9]+")  # ex: "INSTRUMENT:v0"

_ONTOLOGY_ID_PATTERN = re.compile(rf"{_CODE_PATTERN}_[0-9]+")  # ex: "BFO_0000001"


class EntityDef(BaseModel):
    """
    Base class for metadata definitions.

    Provides the common attributes shared by entity types, property
    definitions, property assignments and vocabulary terms.
    """

    model_config = ConfigDict(extra="forbid")

    code: str = Field(
        pattern=rf"^{_CODE_PATTERN}$",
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


class PropertyTypeDef(EntityDef):
    """
    Definition of a property that can be assigned to one or more
    object types.
    """

    property_label: str = Field(
        pattern=r"\S",
        description="Human-readable label of the property.",
    )

    property_label_de: str | None = Field(
        default=None,
        description="Optional German translation of the property label.",
    )

    data_type: DataType = Field(
        description="Data type of the property value.",
    )

    units: str | None = Field(
        default=None,
        pattern=r"\S",
        description="""
        Unit of measurement associated with a numeric property value.
        For numeric arrays, the same unit applies to every element.

        Units must be compatible with Pint. Examples include `mm`,
        `kg/m^3`, `degC` and `MPa * m**0.5`.
        """,
    )

    multivalued: bool = Field(
        default=False,
        strict=True,
        description="""
        Whether the property can reference multiple objects or
        vocabulary terms.

        Only supported for OBJECT and CONTROLLEDVOCABULARY properties.
        Use an array data type for collections of primitive values.
        """,
    )

    vocabulary_code: str | None = Field(
        default=None,
        pattern=r"^\S+$",
        description="""
        Code of the controlled vocabulary defining the allowed terms
        for this property. Required for CONTROLLEDVOCABULARY properties.
        """,
    )

    object_code: str | None = Field(
        default=None,
        pattern=r"^\S+$",
        description="""
        Code of the object type that can be referenced by this property.
        Required for OBJECT properties.

        Use `(ALL)` to allow references to any object type.
        """,
    )

    metadata: dict[str, JsonValue] | None = Field(
        default=None,
        description="""
        Additional metadata associated with the property definition.

        For example, the `custom_widget` key configures the editor
        used to enter property values in openBIS.

        Supported configurations include:
            - `{"custom_widget": "Word Processor"}` for MULTILINE_VARCHAR.
            - `{"custom_widget": "Spreadsheet"}` for XML.
        """,
    )

    @field_validator("units")
    @classmethod
    def validate_units(cls, value: str | None) -> str | None:
        """Validate the unit expression using Pint."""
        if value is None:
            return None

        value = value.strip()

        try:
            _UNIT_REGISTRY.Unit(value)
        except (PintError, ValueError, TokenError, ArithmeticError) as exc:
            raise ValueError(f"Invalid units {value!r}.") from exc

        return value

    @model_validator(mode="after")
    def validate_units_data_type(self) -> Self:
        """Ensure that units are only assigned to numeric scalars and arrays."""
        scalar_type = self.data_type.element_type or self.data_type

        if self.units is not None and scalar_type not in {
            DataType.INTEGER,
            DataType.REAL,
        }:
            raise ValueError("Units require a numeric scalar or array.")

        return self

    @model_validator(mode="after")
    def validate_multivalued(self) -> Self:
        """Restrict multiple selections to object and vocabulary references."""
        if self.multivalued and self.data_type not in {
            DataType.OBJECT,
            DataType.CONTROLLEDVOCABULARY,
        }:
            raise ValueError(
                "multivalued=True requires OBJECT or CONTROLLEDVOCABULARY."
            )

        return self

    @model_validator(mode="after")
    def validate_references(self) -> Self:
        """Check that reference fields agree with the property data type."""
        if self.data_type == DataType.CONTROLLEDVOCABULARY:
            if self.vocabulary_code is None:
                raise ValueError("CONTROLLEDVOCABULARY requires vocabulary_code.")
        elif self.vocabulary_code is not None:
            raise ValueError("vocabulary_code requires CONTROLLEDVOCABULARY.")

        if self.data_type == DataType.OBJECT:
            if self.object_code is None:
                raise ValueError("OBJECT requires object_code.")
        elif self.object_code is not None:
            raise ValueError("object_code requires OBJECT.")

        return self

    @model_validator(mode="after")
    def validate_custom_widget(self) -> Self:
        """Check that the configured widget supports the property data type."""
        if self.metadata is None or "custom_widget" not in self.metadata:
            return self

        widget = self.metadata["custom_widget"]
        supported_widgets = {
            "Word Processor": DataType.MULTILINE_VARCHAR,
            "Spreadsheet": DataType.XML,
        }

        if not isinstance(widget, str) or widget not in supported_widgets:
            raise ValueError(
                "metadata.custom_widget must be 'Word Processor' or 'Spreadsheet'."
            )

        required_type = supported_widgets[widget]
        if self.data_type != required_type:
            raise ValueError(
                f"metadata.custom_widget '{widget}' requires "
                f"data_type='{required_type.value}'."
            )

        return self


class PropertyTypeAssignment(PropertyTypeDef):
    """
    Assignment of a property to an object type.

    Extends the property definition with settings that determine
    whether the property is required, where it is displayed and
    whether it is visible when editing an object.
    """

    mandatory: bool = Field(
        strict=True,
        description="Whether this object type requires a value for the property.",
    )

    section: str = Field(
        description="Section in which this property is grouped on the object type.",
    )

    show_in_edit_views: bool = Field(
        default=True,
        strict=True,
        description="Whether the property is visible when editing an object in the frontend.",
    )

    @field_validator("section")
    @classmethod
    def validate_section(cls, value: str) -> str:
        """Strip surrounding whitespace and reject empty section names."""
        value = value.strip()
        if not value:
            raise ValueError("Section names cannot be empty.")
        return value


class VocabularyDef(EntityDef):
    """
    Definition of a controlled vocabulary that specifies a set
    of allowed terms for one or more properties.
    """


_TermLabel = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class VocabularyTerm(EntityDef):
    """
    Definition of a term belonging to a controlled vocabulary.

    Each term has a code identifying it within the vocabulary
    and a human-readable label.
    """

    label: _TermLabel = Field(
        description="Human-readable label of the vocabulary term.",
    )

    label_de: _TermLabel | None = Field(
        default=None,
        description="Optional German translation of the term label.",
    )

    @field_validator("code")
    @classmethod
    def validate_code_length(cls, value: str) -> str:
        """Validate the maximum length of vocabulary term codes."""
        if len(value) > 50:
            raise ValueError("Vocabulary term codes cannot exceed 50 characters.")
        return value
