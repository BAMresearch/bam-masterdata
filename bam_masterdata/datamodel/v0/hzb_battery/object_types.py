from bam_masterdata.datamodel.v0.object_types import Sample
from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
)
from bam_masterdata.metadata.entities import ObjectType


class CoinCell(Sample):
    defs = ObjectTypeDef(
        code="COIN_CELL",
        description="Coin cell battery sample",
        generated_code_prefix="CCELL",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_assembly_package.CoinCellBattery",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the battery sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    case_id = PropertyTypeAssignment(
        code="CASE_ID",
        data_type="VARCHAR",
        property_label="Case ID",
        description="Identifier of the coin cell case.",
        mandatory=False,
        section="Battery Assembly",
    )

    case_crimp = PropertyTypeAssignment(
        code="CASE_CRIMP",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CASE_CRIMP",
        property_label="Case crimping method",
        description="Method used to crimp the coin cell case.",
        mandatory=False,
        section="Battery Assembly",
    )

    # TODO: change into ARRAY_STRING data type for v1
    aggregated_elements = PropertyTypeAssignment(
        code="AGGREGATED_ELEMENTS",
        data_type="MULTILINE_VARCHAR",
        property_label="Aggregated elements",
        description="Chemical elements present in the coin cell.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the coin cell.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrolyteStock(Sample):
    defs = ObjectTypeDef(
        code="ELECTROLYTE_STOCK",
        description="Electrolyte stock solution sample",
        generated_code_prefix="ELECTROLYTE",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrolyteStock",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the electrolyte stock solution sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the electrolyte stock solution.",
        mandatory=False,
        section="Battery Assembly",
    )
    volume = PropertyTypeAssignment(
        code="VOLUME",
        data_type="REAL",
        property_label="Volume",
        description="Volume of the electrolyte stock solution in milliliters.",
        mandatory=False,
        section="Battery Assembly",
    )
    # TODO: change into ARRAY_STRING data type for v1
    aggregated_elements = PropertyTypeAssignment(
        code="AGGREGATED_ELEMENTS",
        data_type="MULTILINE_VARCHAR",
        property_label="Aggregated elements",
        description="Chemical elements present in the electrolyte stock solution.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrolyteSample(Sample):
    defs = ObjectTypeDef(
        code="ELECTROLYTE_SAMPLE",
        description="Electrolyte sample solution sample",
        generated_code_prefix="ELECTROLYTE",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrolyteSample",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the electrolyte sample solution sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the electrolyte sample solution.",
        mandatory=False,
        section="Battery Assembly",
    )

    volume = PropertyTypeAssignment(
        code="VOLUME",
        data_type="REAL",
        property_label="Volume",
        description="Volume of the electrolyte sample solution in milliliters.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrodeSheet(Sample):
    defs = ObjectTypeDef(
        code="ELECTRODE_SHEET",
        description="Electrode sheet sample",
        generated_code_prefix="ELECTRODE",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrodeSheet",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the electrode sheet sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the electrode sheet sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    aggregated_elements = PropertyTypeAssignment(
        code="AGGREGATED_ELEMENTS",
        data_type="MULTILINE_VARCHAR",
        property_label="Aggregated elements",
        description="Chemical elements present in the electrode sheet sample.",
        mandatory=False,
        section="Battery Assembly",
    )
    # TODO: check if this is a controlled vocabulary or a free text field
    casting_procedure = PropertyTypeAssignment(
        code="CASTING_PROCEDURE",
        data_type="VARCHAR",
        property_label="Casting procedure",
        description="Procedure used to cast the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )
    # TODO: maybe change into ARRAY_OBJECT data type for v1
    thickness = PropertyTypeAssignment(
        code="THICKNESS",
        data_type="REAL",
        property_label="Thickness",
        description="Thickness of the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )
    length = PropertyTypeAssignment(
        code="LENGTH",
        data_type="REAL",
        property_label="Length",
        description="Length of the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )
    width = PropertyTypeAssignment(
        code="WIDTH",
        data_type="REAL",
        property_label="Width",
        description="Width of the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )
    area = PropertyTypeAssignment(
        code="AREA",
        data_type="REAL",
        property_label="Area",
        description="Area of the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrodeSample(Sample):
    defs = ObjectTypeDef(
        code="ELECTRODE_SAMPLE",
        description="Electrode sample",
        generated_code_prefix="ELECTRODE",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrodeSample",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    mass = PropertyTypeAssignment(
        code="MASS",
        data_type="REAL",
        property_label="Mass",
        description="Mass of the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    diameter = PropertyTypeAssignment(
        code="DIAMETER",
        data_type="REAL",
        property_label="Diameter",
        description="Diameter of the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    thickness = PropertyTypeAssignment(
        code="THICKNESS",
        data_type="REAL",
        property_label="Thickness",
        description="Thickness of the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    shape = PropertyTypeAssignment(
        code="SHAPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ELECTRODE_SHAPE",
        property_label="Shape",
        description="Shape of the electrode sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    # TODO: check, GitHub issues mentions Area aswell but not in the file


class SeparatorStock(Sample):
    defs = ObjectTypeDef(
        code="SEPARATOR_STOCK",
        description="Separator stock solution sample",
        generated_code_prefix="SEPARATOR",
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the separator stock solution sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the separator stock solution.",
        mandatory=False,
        section="Battery Assembly",
    )


class SeparatorSample(Sample):
    defs = ObjectTypeDef(
        code="SEPARATOR_SAMPLE",
        description="Separator sample",
        generated_code_prefix="SEPARATOR",
        external_annotations={
            "NOMAD": "nomad_battery_space.schema_packages.hzb_bs_package.SeparatorSample",
        },
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="DateTime",
        description="Date and time of the separator sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the separator sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    shape = PropertyTypeAssignment(
        code="SHAPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SEPARATOR_SHAPE",
        property_label="Shape",
        description="Shape of the separator sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    thickness = PropertyTypeAssignment(
        code="THICKNESS",
        data_type="REAL",
        property_label="Thickness",
        description="Thickness of the separator sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    diameter = PropertyTypeAssignment(
        code="DIAMETER",
        data_type="REAL",
        property_label="Diameter",
        description="Diameter of the separator sample.",
        mandatory=False,
        section="Battery Assembly",
    )
