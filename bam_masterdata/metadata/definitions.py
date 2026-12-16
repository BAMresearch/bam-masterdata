import datetime
import re
from enum import StrEnum
from functools import cache
from tokenize import TokenError
from typing import TYPE_CHECKING, Annotated, Self, overload
from urllib.parse import urlsplit

from defusedxml import ElementTree as ET
from pint import UnitRegistry
from pint.errors import PintError
from pydantic import (
    AfterValidator,
    AnyHttpUrl,
    BaseModel,
    ConfigDict,
    Field,
    InstanceOf,
    JsonValue,
    StringConstraints,
    TypeAdapter,
    field_validator,
    model_validator,
)

if TYPE_CHECKING:
    from bam_masterdata.metadata.entities import ObjectType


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
    DataType.HYPERLINK: AnyHttpUrl,
    DataType.INTEGER: int,
    DataType.REAL: float,
    DataType.BOOLEAN: bool,
    DataType.DATE: datetime.date,
    DataType.TIMESTAMP: datetime.datetime,
    DataType.XML: str,
}
_ARRAY_ELEMENTS: dict[DataType, DataType] = {
    DataType.ARRAY_STRING: DataType.VARCHAR,
    DataType.ARRAY_INTEGER: DataType.INTEGER,
    DataType.ARRAY_REAL: DataType.REAL,
    DataType.ARRAY_TIMESTAMP: DataType.TIMESTAMP,
}

_CODE_PATTERN = r"[\w$.+-]+"

_TermCode = Annotated[
    str, StringConstraints(pattern=rf"^{_CODE_PATTERN}$", max_length=50)
]


def _validate_xml(value: str) -> str:
    """Check XML syntax and preserve the original text."""
    try:
        ET.fromstring(value, forbid_dtd=True)
    except ET.ParseError as exc:
        raise ValueError(f"Invalid XML: {exc}") from exc

    return value


# Value adapters for property data types that require specialized validation
_VALUE_ADAPTERS: dict[DataType, TypeAdapter] = {
    data_type: TypeAdapter(pytype)
    for data_type, pytype in _PYTHON_TYPES.items()
    if data_type is not DataType.XML
}
_VALUE_ADAPTERS[DataType.XML] = TypeAdapter(
    Annotated[str, AfterValidator(_validate_xml)]
)
_VALUE_ADAPTERS.update(
    {
        data_type: TypeAdapter(list[_PYTHON_TYPES[element_type]])
        for data_type, element_type in _ARRAY_ELEMENTS.items()
    }
)
_VALUE_ADAPTERS[DataType.JSON] = TypeAdapter(  # pytype returns None
    JsonValue,
    config=ConfigDict(allow_inf_nan=False),
)
_VALUE_ADAPTERS[DataType.CONTROLLEDVOCABULARY] = TypeAdapter(_TermCode)
_TERM_LIST_ADAPTER = TypeAdapter(list[_TermCode])


_UNIT_REGISTRY = UnitRegistry()


_PREV_VERSION_PATTERN = re.compile(rf"{_CODE_PATTERN}:v[0-9]+")  # ex: "INSTRUMENT:v0"
_ONTOLOGY_ID_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9]*_[0-9]+")  # ex: "BFO_0000001"


_NonBlankStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


@cache
def _object_adapter(multivalued: bool) -> TypeAdapter:
    """
    Build one reusable adapter for each object reference cardinality.

    A reference is an ObjectType instance or a nonblank identifier string.
    A multivalued property accepts a list containing either kind of reference.

    Import ObjectType on first use because entities imports these definitions
    during module initialization.
    """
    from bam_masterdata.metadata.entities import ObjectType  # noqa: PLC0415

    Reference = InstanceOf[ObjectType] | _NonBlankStr
    return TypeAdapter(list[Reference] if multivalued else Reference)


class EntityDef(BaseModel):
    """
    Base class for metadata definitions.

    Provides the common attributes shared by entity types, property
    definitions, property assignments and vocabulary terms.
    """

    model_config = ConfigDict(extra="forbid")

    code: str = Field(
        frozen=True,
        pattern=rf"^{_CODE_PATTERN}$",
        description="""
        Code identifying the definition within its scope.

        Examples include `EXPERIMENTAL_STEP`, `$NAME` and `WELDING_EQUIPMENT.INSTRUMENT`.
        """,
    )

    description: _NonBlankStr = Field(
        description="Human-readable description of the definition.",
    )

    description_de: _NonBlankStr | None = Field(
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
                _ = parsed.port  # Accessing port validates its format and range.
                valid = (
                    parsed.scheme in {"http", "https"}
                    and bool(parsed.hostname)
                    and reference.isprintable()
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

    property_label: _NonBlankStr = Field(
        description="Human-readable label of the property.",
    )

    property_label_de: _NonBlankStr | None = Field(
        default=None,
        description="Optional German translation of the property label.",
    )

    data_type: DataType = Field(
        description="Data type of the property value.",
    )

    units: _NonBlankStr | None = Field(
        default=None,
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
        pattern=rf"^{_CODE_PATTERN}$",
        description="""
        Code of the controlled vocabulary defining the allowed terms
        for this property. Required for CONTROLLEDVOCABULARY properties.
        """,
    )

    object_code: str | None = Field(
        default=None,
        pattern=rf"^(?:{_CODE_PATTERN}|\(ALL\))$",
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

    def validate_value(self, value: object) -> object:
        """
        Validate a property value before storing it on an object.

        Vocabulary values must be term codes. Object references may be
        Python objects or identifier strings. Checking term membership
        and target types requires the selected schema.

        Args:
            value: A scalar or a list as required by the property.
                None clears the value or leaves the object incomplete.

        Returns:
            The validated value, preserving referenced object identities.

        Raises:
            ValidationError: If the value has the wrong type or cardinality,
                or an element fails validation.
        """
        if value is None:
            return None

        if self.data_type is DataType.OBJECT:
            adapter = _object_adapter(self.multivalued)
        elif self.data_type is DataType.CONTROLLEDVOCABULARY and self.multivalued:
            adapter = _TERM_LIST_ADAPTER
        else:
            adapter = _VALUE_ADAPTERS[self.data_type]

        return adapter.validate_python(value, strict=True)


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

    section: _NonBlankStr = Field(
        description="Section in which this property is grouped on the object type.",
    )

    show_in_edit_views: bool = Field(
        default=True,
        strict=True,
        description="Whether the property is visible when editing an object in the frontend.",
    )

    @overload
    def __get__(self, instance: None, owner: type) -> Self: ...

    @overload
    def __get__(self, instance: "ObjectType", owner: type) -> object: ...

    def __get__(self, instance: "ObjectType | None", owner: type) -> object:
        """
        Return the property assignment when accessed through the class
        and its stored value when accessed through an instance.
        """
        if instance is None:
            return self

        return instance._values.get(self.code)

    def __set__(self, instance: "ObjectType", value: object) -> None:
        """Validate and store the property value on the object instance."""
        instance._values[self.code] = self.validate_value(value)


class VocabularyDef(EntityDef):
    """
    Definition of a controlled vocabulary that specifies a set
    of allowed terms for one or more properties.
    """


class VocabularyTerm(EntityDef):
    """
    Definition of a term belonging to a controlled vocabulary.

    Each term has a code identifying it within the vocabulary
    and a human-readable label.
    """

    code: _TermCode = Field(
        frozen=True,
        description="Code identifying the term within its vocabulary.",
    )

    label: _NonBlankStr = Field(
        description="Human-readable label of the vocabulary term.",
    )

    label_de: _NonBlankStr | None = Field(
        default=None,
        description="Optional German translation of the term label.",
    )
