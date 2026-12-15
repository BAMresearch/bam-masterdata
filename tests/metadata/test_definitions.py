import datetime

import pytest

from bam_masterdata.metadata.definitions import DataType


class TestDataType:
    @pytest.mark.parametrize(
        "data_type, expected_type",
        [
            (DataType.BOOLEAN, bool),
            (DataType.CONTROLLEDVOCABULARY, None),
            (DataType.DATE, datetime.date),
            (DataType.HYPERLINK, str),
            (DataType.INTEGER, int),
            (DataType.MULTILINE_VARCHAR, str),
            (DataType.OBJECT, None),
            (DataType.SAMPLE, None),
            (DataType.REAL, float),
            (DataType.TIMESTAMP, datetime.datetime),
            (DataType.VARCHAR, str),
            (DataType.XML, None),
            (DataType.JSON, None),
        ],
    )
    def test_pytype(self, data_type: DataType, expected_type: type | None):
        """Test the Python type associated with each data type."""
        assert data_type.pytype is expected_type

    @pytest.mark.parametrize("data_type", list(DataType))
    def test_string_representation(self, data_type: DataType):
        """Data types preserve their string representation."""
        assert str(data_type) == data_type.value

    @pytest.mark.parametrize("value", ["UNKNOWN", "boolean", "", "FLOAT"])
    def test_invalid_data_type(self, value: str):
        """Unsupported data type values are rejected."""
        with pytest.raises(ValueError):
            DataType(value)
