import datetime

import pytest
from pydantic import ValidationError

from bam_masterdata.checker.schema_validator import get_object_types
from bam_masterdata.metadata.definitions import (
    BaseObjectTypeDef,
    CollectionTypeDef,
    DatasetTypeDef,
    DataType,
    EntityDef,
    ObjectTypeDef,
    PropertyTypeAssignment,
    PropertyTypeDef,
    VocabularyTerm,
    VocabularyTypeDef,
)


class TestDataType:
    @pytest.mark.parametrize(
        "data_type, result",
        [
            (DataType.BOOLEAN, bool),
            (DataType.CONTROLLEDVOCABULARY, None),
            (DataType.DATE, datetime.date),
            (DataType.HYPERLINK, str),
            (DataType.INTEGER, int),
            (DataType.MULTILINE_VARCHAR, str),
            (DataType.OBJECT, None),
            (DataType.REAL, float),
            (DataType.TIMESTAMP, datetime.datetime),
            (DataType.VARCHAR, str),
            (DataType.XML, None),
            (DataType.JSON, None),
        ],
    )
    def test_pytype(self, data_type: DataType, result: type):
        """Test the `pytype` property of `DataType`."""
        assert data_type.pytype == result


@pytest.mark.parametrize(
    "model, expected_fields",
    [
        (
            EntityDef,
            {
                "code": str,
                "description": str,
                "description_de": str | None,
                "prev_versions": list[str] | None,
                "iri": list[str] | None,
                "id": str | None,
                "row_location": str | None,
            },
        ),
        (
            BaseObjectTypeDef,
            {
                "validation_script": str | None,
            },
        ),
        (
            DatasetTypeDef,
            {
                "main_dataset_pattern": str | None,
                "main_dataset_path": str | None,
            },
        ),
        (
            ObjectTypeDef,
            {
                "generated_code_prefix": str | None,
                "auto_generate_codes": bool,
            },
        ),
        (
            PropertyTypeDef,
            {
                "property_label": str,
                "property_label_de": str | None,
                "units": str | None,
                "data_type": DataType,
                "vocabulary_code": str | None,
                "object_code": str | None,
                "multivalued": bool,
                "metadata": dict | None,
                "dynamic_script": str | None,
                "ordinal": int | None,
            },
        ),
        (
            PropertyTypeAssignment,
            {
                "mandatory": bool,
                "show_in_edit_views": bool,
                "section": str,
                "unique": str | None,
                "internal_assignment": str | None,
            },
        ),
        (
            VocabularyTypeDef,
            {
                "url_template": str | None,
            },
        ),
        (
            VocabularyTerm,
            {
                "label": str,
                "label_de": str | None,
                "official": bool,
            },
        ),
    ],
)
def test_definition_fields(model, expected_fields):
    for name, expected_type in expected_fields.items():
        assert name in model.model_fields
        assert model.model_fields[name].annotation == expected_type


class TestEntityDef:
    @pytest.mark.parametrize(
        "code, description, id, is_valid",
        [
            # `code` in capital and separated by underscores
            ("EXPERIMENTAL_STEP", "Valid description", "ExperimentalStep", True),
            # `code` starting with $ symbol
            ("$NAME", "Valid description", "Name", True),
            # `code` separating inheritance with points
            ("WELDING_EQUIPMENT.INSTRUMENT", "Valid description", "Instrument", True),
            # Invalid `code`
            ("INVALID CODE", "Valid description", None, False),
            # `description` is not a string
            ("EXPERIMENTAL_STEP", 2, None, False),
            # Empty `code`
            ("", "Valid description", "", False),
        ],
    )
    def test_entity_def(self, code: str, description: str, id: str, is_valid: bool):
        """Test creation of `EntityDef` and field validation."""
        if is_valid:
            entity = EntityDef(code=code, description=description)
            assert entity.code == code
            assert entity.description == description
            assert entity.id == id
        else:
            with pytest.raises(ValueError):
                EntityDef(code=code, description=description)

    @pytest.mark.parametrize(
        "code, is_valid",
        [
            # `code` in capital and separated by underscores
            ("EXPERIMENTAL_STEP", True),
            # `code` starting with $ symbol
            ("$NAME", True),
            # `code` separating inheritance with points
            ("WELDING_EQUIPMENT.INSTRUMENT", True),
            # Invalid `code`
            ("INVALID CODE", False),
            # Empty code
            ("", False),
        ],
    )
    def test_validate_code(self, code: str, is_valid: bool):
        """Test the code validator."""
        if is_valid:
            entity = EntityDef(code=code, description="Valid description")
            assert entity.code == code
        else:
            with pytest.raises(ValueError):
                EntityDef(code=code, description="Valid description")

    def test_strip_description(self):
        """Test the `strip_description` method."""
        entity = EntityDef(
            code="EXPERIMENTAL_STEP", description="  Valid description  "
        )
        assert entity.description == "Valid description"

    @pytest.mark.parametrize(
        "entity, expected_name",
        [
            (
                CollectionTypeDef(code="COLLECTION", description="Collection"),
                "EXPERIMENT_TYPE",
            ),
            (DatasetTypeDef(code="RAW_DATA", description="Raw data"), "DATASET_TYPE"),
            (ObjectTypeDef(code="INSTRUMENT", description="Instrument"), "SAMPLE_TYPE"),
            (
                VocabularyTypeDef(code="DOCUMENT_TYPE", description="Document type"),
                "VOCABULARY_TYPE",
            ),
            (
                PropertyTypeDef(
                    code="PROPERTY_CODE",
                    description="Property",
                    property_label="Property",
                    data_type=DataType.VARCHAR,
                ),
                None,
            ),
        ],
    )
    def test_excel_name(self, entity, expected_name):
        assert entity.excel_name == expected_name

    def test_excel_headers_map_excludes_internal_fields(self):
        entity = ObjectTypeDef(
            code="INSTRUMENT",
            description="Instrument",
            validation_script="validate.instrument",
        )
        assert entity.excel_headers_map == {
            "code": "Code",
            "description": "Description",
            "validation_script": "Validation script",
            "generated_code_prefix": "Generated code prefix",
            "auto_generate_codes": "Auto generate codes",
            "external_annotations": "External annotations",
        }


class TestObjectTypeDef:
    @pytest.mark.parametrize(
        "code, generated_code_prefix, result",
        [
            # No `generated_code_prefix`
            ("INSTRUMENT", None, "INS"),
            ("INSTRUMENT", "", "INS"),
            # `generated_code_prefix` is already set
            ("INSTRUMENT", "INSTRU", "INSTRU"),
        ],
    )
    def test_model_validator_after_init(
        self, code: str, generated_code_prefix: str | None, result: str
    ):
        """Test the after-init model validator for `ObjectTypeDef`."""
        entity = ObjectTypeDef(
            code=code,
            description="Valid description",
            generated_code_prefix=generated_code_prefix,
        )
        assert entity.generated_code_prefix == result


class TestPropertyTypeDef:
    @pytest.mark.parametrize(
        "label, units, expected",
        [
            ("Length", "m", "Length in [m]"),
            ("Length in [m]", "m", "Length in [m]"),
            ("Length in [meter]", "m", "Length in [meter]"),
        ],
    )
    def test_units_label_consistency(self, label, units, expected):
        prop = PropertyTypeDef(
            code="LENGTH",
            description="Length",
            property_label=label,
            data_type=DataType.REAL,
            units=units,
        )

        assert prop.property_label == expected

    @pytest.mark.parametrize(
        "label, units",
        [
            ("Length in [mm]", "m"),
            ("Length in [kg]", "m"),
            ("Length in [cm]", "mm"),
        ],
    )
    def test_units_label_mismatch(self, label, units):
        with pytest.raises(ValueError, match="Unit mismatch"):
            PropertyTypeDef(
                code="LENGTH",
                description="Length",
                property_label=label,
                data_type=DataType.REAL,
                units=units,
            )

    def test_units_label_idempotency(self):
        prop = PropertyTypeDef(
            code="LENGTH",
            description="Length",
            property_label="Length",
            data_type=DataType.REAL,
            units="m",
        )

        revalidated = PropertyTypeDef.model_validate(prop.model_dump())

        assert revalidated.property_label == "Length in [m]"

    @pytest.mark.parametrize(
        "label",
        [
            "Length in [m] extra text",
            "Length in [m] in [cm]",
            "Length [m]",
            "Length in [[m]]",
            "Length in [invalid_unit_xyz]",
        ],
    )
    def test_units_reject_invalid_label_patterns(self, label):
        with pytest.raises(ValueError):
            PropertyTypeDef(
                code="LENGTH",
                description="Length",
                property_label=label,
                data_type=DataType.REAL,
                units="m",
            )

    @pytest.mark.parametrize(
        "data_type",
        [DataType.REAL, DataType.INTEGER],
    )
    def test_units_valid_numeric_data_types(self, data_type):
        prop = PropertyTypeDef(
            code="LENGTH",
            description="Length",
            property_label="Length",
            data_type=data_type,
            units="meter",
        )

        assert prop.units == "meter"
        assert prop.property_label == "Length in [meter]"

    @pytest.mark.parametrize("data_type", list(DataType))
    def test_units_none_allowed_for_all_data_types(self, data_type):
        prop = PropertyTypeDef(
            code="TEST_PROPERTY",
            description="Test property",
            property_label="Test property",
            data_type=data_type,
            units=None,
        )

        assert prop.units is None

    @pytest.mark.parametrize(
        "data_type",
        [
            data_type
            for data_type in DataType
            if data_type not in {DataType.REAL, DataType.INTEGER}
        ],
    )
    def test_units_rejected_for_non_numeric_data_types(self, data_type):
        with pytest.raises(
            ValueError,
            match=f"Got data_type='{data_type.value}'",
        ):
            PropertyTypeDef(
                code="TEST_PROPERTY",
                description="Test property",
                property_label="Test property",
                data_type=data_type,
                units="meter",
            )

    def test_units_validation_in_property_assignment(self):
        with pytest.raises(
            ValueError,
            match="Units are only supported for REAL and INTEGER",
        ):
            PropertyTypeAssignment(
                code="NAME",
                data_type=DataType.VARCHAR,
                property_label="Name",
                description="Name",
                units="meter",
                mandatory=False,
                section="General Information",
            )

    @pytest.mark.parametrize(
        "property_cls, extra_kwargs",
        [
            (PropertyTypeDef, {}),
            (
                PropertyTypeAssignment,
                {"mandatory": False, "section": "General Information"},
            ),
        ],
    )
    @pytest.mark.parametrize(
        "data_type, metadata",
        [
            (DataType.VARCHAR, None),
            (DataType.VARCHAR, {}),
            (DataType.VARCHAR, {"other_setting": "keep"}),
            (
                DataType.MULTILINE_VARCHAR,
                {"custom_widget": "Word Processor", "other_setting": "keep"},
            ),
            (
                DataType.XML,
                {"custom_widget": "Spreadsheet", "other_setting": "keep"},
            ),
        ],
    )
    def test_custom_widget_accepts_valid_metadata(
        self, property_cls, extra_kwargs, data_type, metadata
    ):
        prop = property_cls(
            code="CONTENT",
            property_label="Content",
            description="Content",
            data_type=data_type,
            metadata=metadata,
            **extra_kwargs,
        )

        assert prop.metadata == metadata

    @pytest.mark.parametrize(
        "property_cls, extra_kwargs",
        [
            (PropertyTypeDef, {}),
            (
                PropertyTypeAssignment,
                {"mandatory": False, "section": "General Information"},
            ),
        ],
    )
    @pytest.mark.parametrize(
        "data_type, widget",
        [
            (DataType.MULTILINE_VARCHAR, "Unsupported"),
            (DataType.MULTILINE_VARCHAR, ""),
            (DataType.MULTILINE_VARCHAR, None),
            (DataType.MULTILINE_VARCHAR, 42),
            (DataType.MULTILINE_VARCHAR, []),
            (DataType.MULTILINE_VARCHAR, {}),
            (DataType.XML, "Word Processor"),
            (DataType.MULTILINE_VARCHAR, "Spreadsheet"),
            (DataType.INTEGER, "Spreadsheet"),
        ],
    )
    def test_custom_widget_rejects_invalid_configuration(
        self, property_cls, extra_kwargs, data_type, widget
    ):
        with pytest.raises(ValidationError, match="metadata.custom_widget"):
            property_cls(
                code="CONTENT",
                property_label="Content",
                description="Content",
                data_type=data_type,
                metadata={"custom_widget": widget},
                **extra_kwargs,
            )

    def test_model_id_uses_property_conversion(self):
        prop = PropertyTypeDef(
            code="$STORAGE.STORAGE_VALIDATION_LEVEL",
            description="Validation level",
            property_label="Validation level",
            data_type=DataType.VARCHAR,
        )
        assert prop.id == "StorageStorageValidationLevel"

    def test_json_data_type(self):
        prop = PropertyTypeDef(
            code="JSON_METADATA",
            description="Structured metadata",
            property_label="JSON metadata",
            data_type=DataType.JSON,
        )

        assert prop.data_type == DataType.JSON
        assert prop.data_type.value == "JSON"
        assert prop.data_type.pytype is None

    def test_json_data_type_from_string(self):
        prop = PropertyTypeDef(
            code="JSON_METADATA",
            description="Structured metadata",
            property_label="JSON metadata",
            data_type="JSON",
        )

        assert prop.data_type is DataType.JSON

    def test_invalid_json_data_type(self):
        with pytest.raises(ValidationError):
            PropertyTypeDef(
                code="JSON_METADATA",
                description="Structured metadata",
                property_label="JSON metadata",
                data_type="JSON_INVALID",
            )

    def test_multivalued_default(self):
        prop = PropertyTypeDef(
            code="TEST",
            description="Test property",
            property_label="Test",
            data_type=DataType.VARCHAR,
        )

        assert prop.multivalued is False

    def test_multivalued_true(self):
        prop = PropertyTypeDef(
            code="TEST",
            description="Test property",
            property_label="Test",
            data_type=DataType.VARCHAR,
            multivalued=True,
        )

        assert prop.multivalued is True

    @pytest.mark.parametrize(
        "value",
        [1, 0, "true", "false", "yes", None, []],
    )
    def test_multivalued_invalid(self, value):
        with pytest.raises(ValidationError):
            PropertyTypeDef(
                code="TEST",
                description="Test property",
                property_label="Test",
                data_type=DataType.VARCHAR,
                multivalued=value,
            )

    def test_multivalued_property_assignment(self):
        prop = PropertyTypeAssignment(
            code="TEST",
            description="Test property",
            property_label="Test",
            data_type=DataType.VARCHAR,
            multivalued=True,
            mandatory=False,
            section="General",
        )

        assert prop.multivalued is True

    @pytest.mark.parametrize(
        "label, extra",
        [
            ("ä" * 128, {}),
            ("x" * 121, {"units": "m"}),
            ("x" * 63, {"property_label_de": "y" * 63}),
            ("x" * 63 + "//" + "y" * 63, {}),
        ],
        ids=["plain", "units", "translation", "legacy-translation"],
    )
    def test_openbis_property_label_length_boundary(self, label, extra):
        fields = dict(code="LENGTH", description="Length", data_type="REAL", **extra)

        prop = PropertyTypeDef(property_label=label, **fields)
        assert len(prop.openbis_property_label) == 128

        with pytest.raises(
            ValidationError, match=r"'LENGTH'.*129 characters \(maximum 128\)"
        ):
            PropertyTypeDef(property_label="x" + label, **fields)

    def test_property_assignment_inherits_label_length_validation(self):
        with pytest.raises(
            ValidationError, match=r"'LENGTH'.*129 characters \(maximum 128\)"
        ):
            PropertyTypeAssignment(
                code="LENGTH",
                description="Length",
                data_type="VARCHAR",
                property_label="x" * 129,
                mandatory=False,
                section="General",
            )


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


class TestOpenbisTranslations:
    def test_english_only(self):
        entity = EntityDef(
            code="INSTRUMENT",
            description="Instrument",
        )

        assert entity.openbis_description == "Instrument"

    def test_english_and_german(self):
        entity = EntityDef(
            code="INSTRUMENT",
            description="Instrument",
            description_de="Messgerät",
        )

        assert entity.openbis_description == "Instrument//Messgerät"

    def test_legacy_format(self):
        entity = EntityDef(
            code="INSTRUMENT",
            description="Instrument//Messgerät",
        )

        assert entity.openbis_description == "Instrument//Messgerät"

    def test_no_duplicate_translation(self):
        entity = EntityDef(
            code="INSTRUMENT",
            description="Instrument//Messgerät",
            description_de="Gerät",
        )

        assert entity.openbis_description == "Instrument//Messgerät"

    def test_property_label(self):
        prop = PropertyTypeDef(
            code="LENGTH",
            description="Length",
            property_label="Length",
            property_label_de="Länge",
            data_type=DataType.REAL,
        )

        assert prop.openbis_property_label == "Length//Länge"

    def test_vocabulary_label(self):
        term = VocabularyTerm(
            code="SOLID",
            description="Solid",
            label="Solid",
            label_de="Fest",
        )

        assert term.openbis_label == "Solid//Fest"


@pytest.mark.parametrize(
    "version",
    ["v0", "v1"],
)
def test_existing_datamodel_units_compatible(version):
    """All existing property definitions must satisfy unit validation."""

    object_types = get_object_types(version)

    assert object_types

    for object_type in object_types:
        # Instantiation exercises Pydantic validation of the effective
        # property definitions.
        obj = object_type()

        for prop in obj.properties:
            if prop.units is not None:
                assert prop.data_type in {
                    DataType.REAL,
                    DataType.INTEGER,
                }, (
                    f"{object_type.defs.code}.{prop.code} declares "
                    f"units={prop.units!r} with datatype={prop.data_type.value}"
                )
