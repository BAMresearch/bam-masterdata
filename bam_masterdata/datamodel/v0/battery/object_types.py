from bam_masterdata.datamodel.v0.object_types import Sample
from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
)


class BatterySample(Sample):
    defs = ObjectTypeDef(
        code="BATTERY_SAMPLE",
        description="Battery sample",
        generated_code_prefix="BATTERY",
    )

    datetime = PropertyTypeAssignment(
        code="DATETIME",
        data_type="TIMESTAMP",
        property_label="Date and time",
        description="Date and time associated with the battery sample.",
        mandatory=False,
        section="Battery Assembly",
    )

    substance_identifiers = PropertyTypeAssignment(
        code="SUBSTANCE_IDENTIFIERS",
        data_type="OBJECT",
        property_label="Substance identifiers",
        description="Identifiers for the substances used in the battery sample.",
        mandatory=False,
        section="Battery Assembly",
    )


class AggregatedBatterySample(BatterySample):
    defs = ObjectTypeDef(
        code="AGGREGATED_SAMPLE",
        description="Aggregated battery sample",
        generated_code_prefix="AGG",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.AggregatedSample",
        },
    )
    # TODO: Use ARRAY_STRING in v1.
    aggregated_elements = PropertyTypeAssignment(
        code="AGGREGATED_ELEMENTS",
        data_type="MULTILINE_VARCHAR",
        property_label="Aggregated elements",
        description="Chemical elements present in the aggregated battery sample.",
        mandatory=False,
        section="Battery Assembly",
    )


class CoinCell(AggregatedBatterySample):
    defs = ObjectTypeDef(
        code="COIN_CELL",
        description="Coin cell battery",
        generated_code_prefix="CCELL",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_assembly_package.CoinCellBattery",
        },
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


class ElectrolyteStock(AggregatedBatterySample):
    defs = ObjectTypeDef(
        code="ELECTROLYTE_STOCK",
        description="Electrolyte stock solution",
        generated_code_prefix="ELECTROLYTE",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrolyteStock",
        },
    )

    volume = PropertyTypeAssignment(
        code="VOLUME",
        data_type="REAL",
        property_label="Volume",
        description="Volume of the electrolyte stock solution in milliliters.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrolyteSample(BatterySample):
    defs = ObjectTypeDef(
        code="ELECTROLYTE_SAMPLE",
        description="Sample of an electrolyte solution",
        generated_code_prefix="ELECTROLYTE",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrolyteSample",
        },
    )

    volume = PropertyTypeAssignment(
        code="VOLUME",
        data_type="REAL",
        property_label="Volume",
        description="Volume of the electrolyte sample in milliliters.",
        mandatory=False,
        section="Battery Assembly",
    )


class ElectrodeSheet(AggregatedBatterySample):
    defs = ObjectTypeDef(
        code="ELECTRODE_SHEET",
        description="Electrode sheet",
        generated_code_prefix="ELECTRODE",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrodeSheet",
        },
    )

    # TODO: Confirm whether the casting procedure needs a controlled vocabulary.
    casting_procedure = PropertyTypeAssignment(
        code="CASTING_PROCEDURE",
        data_type="VARCHAR",
        property_label="Casting procedure",
        description="Procedure used to cast the electrode sheet.",
        mandatory=False,
        section="Battery Assembly",
    )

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


class ElectrodeSample(BatterySample):
    defs = ObjectTypeDef(
        code="ELECTRODE_SAMPLE",
        description="Electrode sample",
        generated_code_prefix="ELECTRODE",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.ElectrodeSample",
        },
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


class SeparatorStock(BatterySample):
    defs = ObjectTypeDef(
        code="SEPARATOR_STOCK",
        description="Stock material for separator samples",
        generated_code_prefix="SEPARATOR",
    )

    lot_number = PropertyTypeAssignment(
        code="LOT_NUMBER",
        data_type="VARCHAR",
        property_label="Lot number",
        description="Lot number of the separator stock material.",
        mandatory=False,
        section="Battery Assembly",
    )


class SeparatorSample(BatterySample):
    defs = ObjectTypeDef(
        code="SEPARATOR_SAMPLE",
        description="Separator sample",
        generated_code_prefix="SEPARATOR",
        external_annotations={
            "NOMAD_HZB": "nomad_battery_space.schema_packages.hzb_bs_package.SeparatorSample",
        },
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
