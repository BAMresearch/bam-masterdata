import datetime

import pytest
from pydantic import AnyHttpUrl, ValidationError

from bam_masterdata.metadata.definitions import (
    DataType,
    EntityDef,
    ObjectTypeDef,
    PropertyTypeAssignment,
    PropertyTypeDef,
    VocabularyDef,
    VocabularyTerm,
)
from tests.schemas import ActivityStatus, Sample


class TestDataType:
    @pytest.mark.parametrize(
        "data_type, expected_type",
        [
            (DataType.BOOLEAN, bool),
            (DataType.CONTROLLEDVOCABULARY, None),
            (DataType.DATE, datetime.date),
            (DataType.HYPERLINK, AnyHttpUrl),
            (DataType.INTEGER, int),
            (DataType.MULTILINE_VARCHAR, str),
            (DataType.OBJECT, None),
            (DataType.REAL, float),
            (DataType.TIMESTAMP, datetime.datetime),
            (DataType.VARCHAR, str),
            (DataType.XML, str),
            (DataType.JSON, None),
        ],
    )
    def test_pytype(self, data_type: DataType, expected_type: type | None):
        """Test the Python type associated with each data type."""
        assert data_type.pytype is expected_type

    @pytest.mark.parametrize(
        "array_type, element_type",
        [
            (DataType.ARRAY_STRING, DataType.VARCHAR),
            (DataType.ARRAY_INTEGER, DataType.INTEGER),
            (DataType.ARRAY_REAL, DataType.REAL),
            (DataType.ARRAY_TIMESTAMP, DataType.TIMESTAMP),
        ],
    )
    def test_array_types(self, array_type, element_type):
        """Array types expose their container and scalar element types."""
        assert array_type.pytype is list
        assert array_type.element_type is element_type
        assert element_type.element_type is None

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

    @pytest.mark.parametrize("field", ["description", "description_de"])
    @pytest.mark.parametrize("value", ["", " \t", 2])
    def test_invalid_description(self, field, value):
        """Descriptions must be nonempty strings when provided."""
        fields = {"code": "INSTRUMENT", "description": "Instrument"}
        fields[field] = value

        with pytest.raises(ValidationError) as exc:
            EntityDef(**fields)

        assert exc.value.errors()[0]["loc"] == (field,)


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
            ["IM-0001:v0"],
            ["Fe2+:v0"],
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
            ["MATERIAL/ENTITY:v0"],
            ["MATERIAL ENTITY:v0"],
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
            ["$NAME_1"],
            ["123_3"],
            ["BFO__123"],
            ["https://example.org:abc/id"],
            ["https://example.org:99999/id"],
            ["https://example.org/abc\x00"],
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


class TestPropertyTypeDef:
    """Tests for property type definitions."""

    @pytest.fixture
    def fields(self):
        """Provide the minimum fields for a valid property definition."""
        return {
            "code": "CONTENT",
            "description": "Content of the record.",
            "property_label": "Record content",
            "data_type": "VARCHAR",
        }

    def test_property_labels(self, fields):
        """Property labels are stripped of surrounding whitespace."""
        fields["property_label"] = "  Record content  "
        prop = PropertyTypeDef(**fields, property_label_de="  Inhalt  ")

        assert prop.property_label == "Record content"
        assert prop.property_label_de == "Inhalt"

    def test_defaults(self, fields):
        """Optional fields default to None."""
        prop = PropertyTypeDef(**fields)

        assert prop.property_label == "Record content"
        assert prop.property_label_de is None
        assert prop.metadata is None
        assert prop.units is None
        assert prop.multivalued is False

    @pytest.mark.parametrize("field", ["property_label", "data_type"])
    def test_required_fields(self, fields, field):
        """Property labels and data types are required."""
        del fields[field]

        with pytest.raises(ValidationError) as exc:
            PropertyTypeDef(**fields)

        error = exc.value.errors()[0]
        assert error["loc"] == (field,)
        assert error["type"] == "missing"

    @pytest.mark.parametrize(
        "field, value",
        [
            ("property_label", None),
            ("property_label", ""),
            ("property_label", " \t"),
            ("property_label_de", 42),
            ("data_type", "SAMPLE"),
            ("metadata", []),
            ("metadata", {"bad": object()}),
            ("property_label_de", ""),
            ("property_label_de", " \t"),
        ],
    )
    def test_invalid_fields(self, fields, field, value):
        """Invalid property fields are rejected."""
        fields[field] = value

        with pytest.raises(ValidationError) as exc:
            PropertyTypeDef(**fields)

        assert exc.value.errors()[0]["loc"][0] == field

    @pytest.mark.parametrize(
        "data_type, units, expected",
        [
            ("VARCHAR", None, None),
            ("INTEGER", "s", "s"),
            ("REAL", "  kg/m^3  ", "kg/m^3"),
            ("REAL", "MPa * m**0.5", "MPa * m**0.5"),
            ("REAL", "µm", "µm"),
            ("ARRAY_INTEGER", "s", "s"),
            ("ARRAY_REAL", "mm", "mm"),
        ],
    )
    def test_valid_units(self, fields, data_type, units, expected):
        """Valid units preserve their notation without modifying the label."""
        fields["data_type"] = data_type
        prop = PropertyTypeDef(**fields, units=units)

        assert prop.units == expected
        assert prop.property_label == fields["property_label"]

    @pytest.mark.parametrize(
        "units",
        [
            "",
            "  ",
            42,
            "unknown_bam_unit",
            "10 mm",
            "m/",
            "kg/(s",
            "m**(1/0)",
        ],
    )
    def test_invalid_units(self, fields, units):
        """Empty, malformed and unrecognized units are rejected."""
        fields["data_type"] = "REAL"

        with pytest.raises(ValidationError) as exc:
            PropertyTypeDef(**fields, units=units)

        assert exc.value.errors()[0]["loc"] == ("units",)

    @pytest.mark.parametrize(
        "data_type",
        ["VARCHAR", "BOOLEAN", "DATE", "ARRAY_STRING", "ARRAY_TIMESTAMP"],
    )
    def test_units_require_numeric_type(self, fields, data_type):
        """Units are restricted to numeric scalars and arrays."""
        fields["data_type"] = data_type

        with pytest.raises(ValidationError, match="numeric scalar or array"):
            PropertyTypeDef(**fields, units="m")

    @pytest.mark.parametrize(
        "data_type, refs",
        [
            ("OBJECT", {"object_code": "PERSON"}),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": "STATUS"}),
        ],
    )
    def test_multivalued(self, fields, data_type, refs):
        """Object and vocabulary references support multiple values."""
        fields["data_type"] = data_type
        prop = PropertyTypeDef(**fields, **refs, multivalued=True)

        assert prop.multivalued is True

    @pytest.mark.parametrize(
        "data_type",
        [
            dt
            for dt in DataType
            if dt not in {DataType.OBJECT, DataType.CONTROLLEDVOCABULARY}
        ],
    )
    def test_multivalued_requires_reference(self, fields, data_type):
        """All other data types reject multivalued properties."""
        fields["data_type"] = data_type

        PropertyTypeDef(**fields, multivalued=False)

        with pytest.raises(ValidationError, match="multivalued=True requires"):
            PropertyTypeDef(**fields, multivalued=True)

    @pytest.mark.parametrize("value", [0, 1, "true", "false", None, []])
    def test_invalid_multivalued(self, fields, value):
        """Non-boolean values are rejected without implicit conversion."""
        with pytest.raises(ValidationError) as exc:
            PropertyTypeDef(**fields, multivalued=value)

        assert exc.value.errors()[0]["loc"] == ("multivalued",)

    @pytest.mark.parametrize(
        "data_type, refs",
        [
            ("VARCHAR", {}),
            ("OBJECT", {"object_code": "SAMPLE"}),
            ("OBJECT", {"object_code": "(ALL)"}),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": "STATUS"}),
        ],
    )
    def test_valid_references(self, fields, data_type, refs):
        """Valid references are preserved and data types are converted to DataType."""
        fields["data_type"] = data_type
        prop = PropertyTypeDef(**fields, **refs)

        assert prop.data_type is DataType(data_type)
        assert prop.object_code == refs.get("object_code")
        assert prop.vocabulary_code == refs.get("vocabulary_code")

    both_refs = {"object_code": "PERSON", "vocabulary_code": "STATUS"}

    @pytest.mark.parametrize(
        "data_type, refs, field",
        [
            # Empty or malformed references
            ("OBJECT", {"object_code": "A/B"}, "object_code"),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": "(ALL)"}, "vocabulary_code"),
            ("OBJECT", {"object_code": ""}, "object_code"),
            ("OBJECT", {"object_code": "A B"}, "object_code"),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": " "}, "vocabulary_code"),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": "A B"}, "vocabulary_code"),
            # Missing references
            ("OBJECT", {}, "object_code"),
            ("OBJECT", {"object_code": None}, "object_code"),
            ("CONTROLLEDVOCABULARY", {}, "vocabulary_code"),
            ("CONTROLLEDVOCABULARY", {"vocabulary_code": None}, "vocabulary_code"),
            # Incompatible references
            ("VARCHAR", {"object_code": "PERSON"}, "object_code"),
            ("VARCHAR", {"vocabulary_code": "STATUS"}, "vocabulary_code"),
            ("OBJECT", both_refs, "vocabulary_code"),
            ("CONTROLLEDVOCABULARY", both_refs, "object_code"),
        ],
    )
    def test_invalid_references(self, fields, data_type, refs, field):
        """References must agree with the property data type."""
        fields["data_type"] = data_type

        with pytest.raises(ValidationError) as exc:
            PropertyTypeDef(**fields, **refs)

        error = exc.value.errors()[0]
        assert field in error["loc"] or field in error["msg"]

    @pytest.mark.parametrize(
        "data_type, metadata",
        [
            ("VARCHAR", None),
            ("VARCHAR", {}),
            ("REAL", {"display": {"precision": 2, "choices": [1, 2]}}),
            ("MULTILINE_VARCHAR", {"custom_widget": "Word Processor", "other": True}),
            ("XML", {"custom_widget": "Spreadsheet"}),
        ],
    )
    def test_metadata_round_trip(self, fields, data_type, metadata):
        """Metadata and translated labels survive JSON serialization."""
        fields["data_type"] = data_type
        prop = PropertyTypeDef(**fields, metadata=metadata, property_label_de="Inhalt")

        assert prop.metadata == metadata
        assert prop.property_label_de == "Inhalt"
        assert PropertyTypeDef.model_validate_json(prop.model_dump_json()) == prop

    @pytest.mark.parametrize(
        "data_type, widget",
        [
            ("MULTILINE_VARCHAR", "Unsupported"),
            ("MULTILINE_VARCHAR", ""),
            ("MULTILINE_VARCHAR", None),
            ("MULTILINE_VARCHAR", 42),
            ("MULTILINE_VARCHAR", []),
            ("MULTILINE_VARCHAR", {}),
            ("XML", "Word Processor"),
            ("MULTILINE_VARCHAR", "Spreadsheet"),
        ],
    )
    def test_invalid_custom_widget(self, fields, data_type, widget):
        """Unsupported widgets and incompatible data types are rejected."""
        fields["data_type"] = data_type

        with pytest.raises(ValidationError, match=r"metadata\.custom_widget"):
            PropertyTypeDef(**fields, metadata={"custom_widget": widget})

    day = datetime.date(2026, 12, 16)
    timestamp = datetime.datetime(2026, 12, 16, 10, 30)

    @pytest.mark.parametrize(
        "data_type, valid, invalid",
        [
            ("VARCHAR", "Steel", 42),
            ("MULTILINE_VARCHAR", "Line 1\nLine 2", True),
            ("INTEGER", 5, True),
            ("INTEGER", 0, 1.5),
            ("REAL", 2.5, "2.5"),
            ("REAL", 0.0, False),
            ("BOOLEAN", False, 1),
            ("DATE", day, timestamp),
            ("TIMESTAMP", timestamp, day),
            ("JSON", {"name": "Steel"}, {1: "Steel"}),
            ("JSON", [1, True, None, {"x": 2.5}], {"x": {1, 2}}),
            ("JSON", "Steel", b"Steel"),
            ("JSON", 42, (1, 2)),
            ("JSON", 2.5, float("nan")),
            ("JSON", False, {"x": [float("inf")]}),
            ("XML", "<sample/>", b"<sample/>"),
            ("XML", "<a>1 &amp; 2</a>", "<a>1 & 2</a>"),
            ("XML", "<a><b/></a>", "<a></b>"),
            ("XML", "<a>µm</a>", "<a/><b/>"),
            ("XML", "<a/>", ""),
            ("XML", "<a/>", "<!DOCTYPE a><a/>"),
            ("ARRAY_STRING", ["A", "B"], ["A", 2]),
            ("ARRAY_INTEGER", [1, 2], [1, True]),
            ("ARRAY_REAL", [1.0, 2.5], [1.0, "2.5"]),
            ("ARRAY_TIMESTAMP", [timestamp], [timestamp, "2026-12-16"]),
            ("ARRAY_INTEGER", [], (1, 2)),
            ("ARRAY_REAL", [], [None]),
        ],
    )
    def test_values(self, fields, data_type, valid, invalid):
        """Property values must conform to their declared data types."""
        fields["data_type"] = data_type
        prop = PropertyTypeDef(**fields)

        assert prop.validate_value(valid) == valid

        with pytest.raises(ValidationError):
            prop.validate_value(invalid)

    @pytest.mark.parametrize(
        "value, expected",
        [
            ("https://example.org", "https://example.org/"),
            ("http://example.org/a?x=1#ref", "http://example.org/a?x=1#ref"),
        ],
    )
    def test_hyperlink(self, fields, value, expected):
        """Web addresses are validated and normalized as HTTP URLs."""
        fields["data_type"] = "HYPERLINK"
        prop = PropertyTypeDef(**fields)

        url = prop.validate_value(value)

        assert isinstance(url, AnyHttpUrl)
        assert str(url) == expected

    @pytest.mark.parametrize(
        "value", [42, "not a URL", "https://", "ftp://example.org"]
    )
    def test_invalid_hyperlink(self, fields, value):
        """Reject invalid addresses and unsupported schemes."""
        fields["data_type"] = "HYPERLINK"
        prop = PropertyTypeDef(**fields)

        with pytest.raises(ValidationError):
            prop.validate_value(value)

    def test_real_normalization(self, fields):
        """Integer values assigned to REAL properties become floats."""
        fields["data_type"] = "REAL"
        prop = PropertyTypeDef(**fields)

        assert type(prop.validate_value(2)) is float

    def test_array_isolation(self, fields):
        """Validated arrays are independent of the original input list."""
        fields["data_type"] = "ARRAY_INTEGER"
        prop = PropertyTypeDef(**fields)

        values = [1, 2]
        result = prop.validate_value(values)

        values.append(3)

        assert result == [1, 2]

    def test_xml_value(self, fields):
        """XML declarations, attributes and whitespace are preserved."""
        fields["data_type"] = "XML"
        prop = PropertyTypeDef(**fields)

        value = '<?xml version="1.0"?>\n<sample id="1"> Steel </sample>\n'

        assert prop.validate_value(value) == value

    @pytest.mark.parametrize(
        "multivalued, valid, invalid",
        [
            (False, "PLANNED", ["PLANNED"]),
            (False, "PLANNED", ActivityStatus.planned),
            (False, "Fe2+", " PLANNED"),
            (False, "A" * 50, "A" * 51),
            (False, "BAM_LAB", ""),
            (False, "A-B", 42),
            (True, ["PLANNED", "COMPLETED"], "PLANNED"),
            (True, [], ("PLANNED",)),
            (True, ["A"], ["A", None]),
            (True, ["A"], ["A", "B/C"]),
        ],
    )
    def test_vocabulary_values(self, fields, multivalued, valid, invalid):
        """Check vocabulary code syntax and single or multiple selection."""
        fields["data_type"] = "CONTROLLEDVOCABULARY"
        prop = PropertyTypeDef(
            **fields,
            vocabulary_code="STATUS",
            multivalued=multivalued,
        )

        assert prop.validate_value(valid) == valid
        with pytest.raises(ValidationError):
            prop.validate_value(invalid)

    def test_object_reference(self, fields):
        """Keep Python objects intact and strip surrounding identifier whitespace."""
        fields["data_type"] = "OBJECT"
        prop = PropertyTypeDef(**fields, object_code="ROOT")
        sample = Sample(name="Steel")

        assert prop.validate_value(sample) is sample
        assert prop.validate_value(" /LAB/PROJECT/S1 ") == "/LAB/PROJECT/S1"
        assert prop.validate_value(None) is None

    def test_multiple_object_references(self, fields):
        """Copy the input list while preserving object identity and reference order."""
        fields["data_type"] = "OBJECT"
        prop = PropertyTypeDef(**fields, object_code="(ALL)", multivalued=True)
        sample = Sample()
        values = [sample, "/LAB/PROJECT/S1"]

        result = prop.validate_value(values)

        assert result is not values
        assert result[0] is sample
        assert result[1] == "/LAB/PROJECT/S1"
        assert prop.validate_value([]) == []

    @pytest.mark.parametrize(
        "multivalued, value",
        [
            (False, ""),
            (False, "   "),
            (False, 42),
            (False, Sample),
            (False, [Sample()]),
            (True, Sample()),
            (True, (Sample(),)),
            (True, [Sample(), None]),
            (True, [Sample(), " "]),
        ],
    )
    def test_invalid_object_references(self, fields, multivalued, value):
        """Reject invalid references, including invalid elements of a mixed list."""
        fields["data_type"] = "OBJECT"
        prop = PropertyTypeDef(**fields, object_code="SAMPLE", multivalued=multivalued)

        with pytest.raises(ValidationError):
            prop.validate_value(value)


class TestPropertyTypeAssignment:
    """Tests for assigning properties to object types."""

    @pytest.fixture
    def definition(self):
        """Provide a reusable property definition."""
        return PropertyTypeDef(
            code="SAMPLE_ID",
            description="The identifier of the sample.",
            property_label="Sample ID",
            data_type="VARCHAR",
        )

    @pytest.fixture
    def fields(self, definition):
        """Provide the minimum fields for a valid assignment."""
        return {
            **definition.model_dump(),
            "mandatory": True,
            "section": "Sample Details",
        }

    def test_assignment(self, fields):
        """Assignments preserve their settings and normalize section names."""
        fields["section"] = "  Sample Details  "
        prop = PropertyTypeAssignment(**fields)

        assert prop.section == "Sample Details"
        assert prop.mandatory is True
        assert prop.show_in_edit_views is True
        assert (
            PropertyTypeAssignment.model_validate_json(prop.model_dump_json()) == prop
        )

    def test_object_assignment(self):
        """A failed reassignment must leave the previous object reference intact."""

        class LinkedSample(Sample):
            parent = PropertyTypeAssignment(
                code="PARENT",
                description="Sample from which this sample was prepared.",
                property_label="Parent sample",
                data_type="OBJECT",
                object_code="SAMPLE",
                mandatory=False,
                section="Sample Details",
            )

        parent = Sample()
        child = LinkedSample(parent=parent)

        with pytest.raises(ValidationError):
            child.parent = 42

        assert child.parent is parent

        child.parent = None
        assert child.parent is None

    def test_reuse_definition(self, definition, fields):
        """A property definition can be assigned with different settings."""
        sample = PropertyTypeAssignment(**fields)
        experiment = PropertyTypeAssignment(
            **definition.model_dump(),
            mandatory=False,
            section="Experiment Details",
            show_in_edit_views=False,
        )

        assert sample.code == experiment.code == definition.code
        assert sample.section == "Sample Details"
        assert experiment.section == "Experiment Details"
        assert sample.mandatory is True
        assert experiment.mandatory is False
        assert experiment.show_in_edit_views is False

    @pytest.mark.parametrize("field", ["mandatory", "section"])
    def test_required_fields(self, fields, field):
        """Mandatory and section must be explicitly defined."""
        del fields[field]

        with pytest.raises(ValidationError) as exc:
            PropertyTypeAssignment(**fields)

        error = exc.value.errors()[0]
        assert error["loc"] == (field,)
        assert error["type"] == "missing"

    @pytest.mark.parametrize("field", ["mandatory", "show_in_edit_views"])
    @pytest.mark.parametrize("value", [0, 1, "true", "false", None])
    def test_strict_booleans(self, fields, field, value):
        """Assignment flags require actual boolean values."""
        fields[field] = value

        with pytest.raises(ValidationError) as exc:
            PropertyTypeAssignment(**fields)

        assert exc.value.errors()[0]["loc"] == (field,)

    @pytest.mark.parametrize("section", ["", " \t", None, 42])
    def test_invalid_section(self, fields, section):
        """Sections must be nonempty strings."""
        fields["section"] = section

        with pytest.raises(ValidationError) as exc:
            PropertyTypeAssignment(**fields)

        assert exc.value.errors()[0]["loc"] == ("section",)

    def test_inherited_validation(self, fields):
        """Assignments inherit validation from PropertyTypeDef."""
        fields["data_type"] = "OBJECT"

        with pytest.raises(ValidationError, match="OBJECT requires object_code"):
            PropertyTypeAssignment(**fields)

    @pytest.mark.parametrize(
        "field",
        ["ordinal", "unique", "internal_assignment", "dynamic_script"],
    )
    def test_removed_fields(self, fields, field):
        """Unsupported assignment settings are explicitly rejected."""
        fields[field] = 1

        with pytest.raises(ValidationError) as exc:
            PropertyTypeAssignment(**fields)

        assert exc.value.errors()[0]["type"] == "extra_forbidden"


class TestVocabularyDef:
    """Tests for controlled vocabulary definitions."""

    def test_definition(self):
        """Vocabulary definitions preserve inherited metadata."""
        vocab = VocabularyDef(
            code="SAMPLE_ORIGIN",
            description="Origin of a sample.",
            prev_versions=["SAMPLE_ORIGIN:v0"],
        )

        assert VocabularyDef.model_validate_json(vocab.model_dump_json()) == vocab

    def test_removed_url_template(self):
        """The legacy URL template field is rejected."""
        with pytest.raises(ValidationError) as exc:
            VocabularyDef(
                code="SAMPLE_ORIGIN",
                description="Origin of a sample.",
                url_template="https://example.org/{code}",
            )

        assert exc.value.errors()[0]["loc"] == ("url_template",)
        assert exc.value.errors()[0]["type"] == "extra_forbidden"


class TestVocabularyTerm:
    """Tests for controlled vocabulary terms."""

    @pytest.fixture
    def fields(self):
        """Provide the minimum fields for a valid vocabulary term."""
        return {
            "code": "BAM_LAB",
            "label": "BAM Laboratory",
            "description": "A laboratory operated by BAM.",
        }

    def test_labels(self, fields):
        """Labels are normalized and translations are optional."""
        assert VocabularyTerm(**fields).label_de is None

        fields["label"] = "  BAM Laboratory  "
        term = VocabularyTerm(**fields, label_de="  BAM-Labor  ")

        assert term.label == "BAM Laboratory"
        assert term.label_de == "BAM-Labor"
        assert VocabularyTerm.model_validate_json(term.model_dump_json()) == term

    def test_label_required(self, fields):
        """A vocabulary term requires an explicit label."""
        del fields["label"]

        with pytest.raises(ValidationError) as exc:
            VocabularyTerm(**fields)

        assert exc.value.errors()[0]["loc"] == ("label",)

    @pytest.mark.parametrize(
        "field, value",
        [
            ("label", None),
            ("label", ""),
            ("label", " \t"),
            ("label", 42),
            ("label_de", ""),
            ("label_de", " \t"),
            ("label_de", 42),
        ],
    )
    def test_invalid_labels(self, fields, field, value):
        """Labels must be nonempty strings when provided."""
        fields[field] = value

        with pytest.raises(ValidationError) as exc:
            VocabularyTerm(**fields)

        assert exc.value.errors()[0]["loc"] == (field,)

    def test_code_length(self, fields):
        """Vocabulary term codes must not exceed 50 characters."""
        fields["code"] = "A" * 50
        assert VocabularyTerm(**fields).code == fields["code"]

        fields["code"] += "A"

        with pytest.raises(ValidationError, match="50 characters"):
            VocabularyTerm(**fields)

    def test_removed_official(self, fields):
        """The legacy official field is rejected."""
        with pytest.raises(ValidationError) as exc:
            VocabularyTerm(**fields, official=True)

        assert exc.value.errors()[0]["loc"] == ("official",)
        assert exc.value.errors()[0]["type"] == "extra_forbidden"
