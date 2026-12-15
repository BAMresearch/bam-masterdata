import datetime
from enum import StrEnum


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
