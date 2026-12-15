import datetime

import pytest
from pydantic import ValidationError

from bam_masterdata.metadata.definitions import DataType, EntityDef, ObjectTypeDef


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


class TestEntityDef:
    @pytest.mark.parametrize(
        "code",
        [
            "EXPERIMENTAL_STEP",
            "$NAME",
            "A.B",
            "Fe2+",
            "A-B",
        ],
    )
    def test_valid_code(self, code):
        """Valid entity codes are preserved."""
        entity = EntityDef(code=code, description="Example")

        assert entity.code == code

    @pytest.mark.parametrize("code", ["", "A B", "A/B", "A\n"])
    def test_invalid_code(self, code):
        """Invalid entity codes are rejected."""
        with pytest.raises(ValidationError) as exc:
            EntityDef(code=code, description="Example")

        assert exc.value.errors()[0]["loc"] == ("code",)

    @pytest.mark.parametrize("german", [None, "  Messgerät  "])
    def test_descriptions(self, german):
        """Descriptions are stripped of surrounding whitespace."""
        entity = EntityDef(
            code="INSTRUMENT",
            description="  Instrument  ",
            description_de=german,
        )

        assert entity.description == "Instrument"
        assert entity.description_de == ("Messgerät" if german else None)

    def test_invalid_description(self):
        """Descriptions must be strings."""
        with pytest.raises(ValidationError):
            EntityDef(code="INSTRUMENT", description=2)


class TestPreviousVersions:
    """Tests for EntityDef.prev_versions validation."""

    @pytest.mark.parametrize(
        "prev_versions",
        [
            None,
            ["EXPERIMENTAL_STEP:v0"],
            ["EXPERIMENT:v1"],
            ["EXPERIMENTAL_STEP:v0", "EXPERIMENT:v1"],
            ["INSTRUMENT.DEVICE:v0"],
            ["TEMPERATURE_1:v2"],
            ["EXPERIMENT:v12"],
            ["$NAME:v0"],
        ],
    )
    def test_valid_prev_versions(self, prev_versions):
        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            prev_versions=prev_versions,
        )

        assert entity.prev_versions == prev_versions

    @pytest.mark.parametrize(
        "prev_versions",
        [
            [],
            [""],
            ["EXPERIMENT"],
            ["EXPERIMENT:0"],
            ["EXPERIMENT:v"],
            ["EXPERIMENT:vX"],
            ["EXPERIMENT:v1.0"],
            ["EXPERIMENT:v-1"],
            ["EXPERIMENT:v0:extra"],
            ["EXPERIMENT:v0 "],
            [" EXPERIMENT:v0"],
            ["EXPERIMENT:v0", "INVALID"],
            ["EXPERIMENT:v0", "EXPERIMENT:v0"],
            ["MATERIAL-ENTITY:v0"],
        ],
    )
    def test_invalid_prev_versions(self, prev_versions):
        with pytest.raises(ValidationError):
            EntityDef(
                code="TEST_ENTITY",
                description="Test entity",
                prev_versions=prev_versions,
            )

    def test_prev_versions_default_none(self):
        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
        )

        assert entity.prev_versions is None

    def test_prev_versions_preserves_order(self):
        versions = [
            "EXPERIMENTAL_STEP:v0",
            "EXPERIMENT:v1",
            "EXPERIMENT:v2",
        ]

        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            prev_versions=versions,
        )

        assert entity.prev_versions == versions

    def test_prev_versions_serialization(self):
        versions = [
            "EXPERIMENTAL_STEP:v0",
            "EXPERIMENT:v1",
        ]

        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            prev_versions=versions,
        )

        serialized = entity.model_dump()

        assert serialized["prev_versions"] == versions


class TestIRI:
    """Tests for EntityDef.iri validation."""

    @pytest.mark.parametrize(
        "iri",
        [
            None,
            ["BFO_0000001"],
            ["CHEBI_15377"],
            ["ENVO_00002006"],
            ["https://w3id.org/pmd/co/PMD_0000001"],
            ["http://purl.obolibrary.org/obo/BFO_0000001"],
            ["https://example.org/ontology#Instrument"],
            ["https://example.org/ontology/Instrument"],
            [
                "BFO_0000001",
                "CHEBI_15377",
            ],
            [
                "https://w3id.org/pmd/co/PMD_0000001",
                "BFO_0000001",
            ],
        ],
    )
    def test_valid_iri(self, iri):
        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            iri=iri,
        )

        assert entity.iri == iri

    @pytest.mark.parametrize(
        "iri",
        [
            [],
            [""],
            [" "],
            ["not an IRI"],
            ["BFO_ABC"],
            ["BFO_"],
            ["BFO_123 456"],
            ["ftp://example.org/ontology"],
            ["http://"],
            ["https://[broken"],
            ["https://"],
            ["https://example.org/ontology with spaces"],
            ["BFO_0000001", "BFO_0000001"],
            [
                "https://example.org/Instrument",
                "https://example.org/Instrument",
            ],
        ],
    )
    def test_invalid_iri(self, iri):
        with pytest.raises(ValidationError):
            EntityDef(
                code="TEST_ENTITY",
                description="Test entity",
                iri=iri,
            )

    def test_iri_rejects_single_string(self):
        with pytest.raises(ValidationError):
            EntityDef(
                code="TEST_ENTITY",
                description="Test entity",
                iri="BFO_0000001",
            )

    def test_iri_default_none(self):
        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
        )

        assert entity.iri is None

    def test_iri_preserves_order(self):
        references = [
            "BFO_0000001",
            "CHEBI_15377",
            "https://w3id.org/pmd/co/PMD_0000001",
        ]

        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            iri=references,
        )

        assert entity.iri == references

    def test_iri_serialization(self):
        references = [
            "BFO_0000001",
            "https://w3id.org/pmd/co/PMD_0000001",
        ]

        entity = EntityDef(
            code="TEST_ENTITY",
            description="Test entity",
            iri=references,
        )

        serialized = entity.model_dump()

        assert serialized["iri"] == references


class TestObjectTypeDef:
    @pytest.mark.parametrize(
        "prefix",
        ["SAMP", "THERM_SETUP", "EXP.DCPD", "SEARCH_QUERY."],
    )
    def test_code_prefix(self, prefix):
        """Valid prefixes are preserved during initialization and serialization."""
        obj = ObjectTypeDef(
            code="EXAMPLE",
            description="Example",
            code_prefix=prefix,
        )

        assert obj.code_prefix == prefix
        assert ObjectTypeDef.model_validate(obj.model_dump()) == obj

    @pytest.mark.parametrize(
        "prefix",
        [None, "", " ", " A", "A ", "A B", "A\n", 123],
    )
    def test_invalid_code_prefix(self, prefix):
        """Empty, non-string and whitespace-containing prefixes are rejected."""
        with pytest.raises(ValidationError) as exc:
            ObjectTypeDef(
                code="EXAMPLE",
                description="Example",
                code_prefix=prefix,
            )

        assert exc.value.errors()[0]["loc"] == ("code_prefix",)

    def test_code_prefix_required(self):
        """An explicit code prefix is required."""
        with pytest.raises(ValidationError) as exc:
            ObjectTypeDef(code="EXAMPLE", description="Example")

        assert exc.value.errors()[0]["loc"] == ("code_prefix",)
        assert exc.value.errors()[0]["type"] == "missing"
