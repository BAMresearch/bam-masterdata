# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Sensor*
# ├── ForceTransducer
# ├── RTD
# └── Thermocouple
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.entities import Sensor
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class ForceTransducer(Sensor):
    defs = ObjectTypeDef(
        code="FORCE_TRANSDUCER",
        description="A ForceTransducer is a sensor that converts a force into an electrical signal, e.g. "
        "the load cell of a testing machine.",
        generated_code_prefix="FORCE_TRANSD",
        prev_versions=["INSTRUMENT.FORCE_TRANSDUCER:v0"],
    )

    type_code = PropertyTypeAssignment(
        code="TYPE_CODE",
        data_type="VARCHAR",
        property_label="Type code",
        description="Type code as specified by the manufacturer.",
        mandatory=False,
        section="Force Transducer Specifications",
        prev_versions=["FORCE_TRANSDUCER_TYPE:v0"],
    )

    max_static_force_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force",
        units="kilonewton",
        description="Maximum static force of the force transducer.",
        mandatory=True,
        section="Force Transducer Specifications",
        prev_versions=["MAX_STATIC_FORCE:v0"],
    )

    max_dynamic_force_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force",
        units="kilonewton",
        description="Maximum dynamic force of the force transducer.",
        mandatory=True,
        section="Force Transducer Specifications",
        prev_versions=["MAX_DYNAMIC_FORCE:v0"],
    )

    max_excitation_voltage_volt = PropertyTypeAssignment(
        code="MAX_EXCITATION_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum excitation voltage",
        units="volt",
        description="Maximum excitation voltage.",
        mandatory=True,
        section="Force Transducer Specifications",
        prev_versions=["MAX_EXCITATION_VOLTAGE:v0"],
    )


class RTD(Sensor):
    defs = ObjectTypeDef(
        code="RTD",
        description="An RTD (resistance temperature detector) is a sensor that measures temperature through "
        "the change of the electrical resistance of a metal element, e.g. a Pt100.",
        generated_code_prefix="RTD",
        prev_versions=["INSTRUMENT.RTD:v0"],
    )

    rtd_type = PropertyTypeAssignment(
        code="RTD_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RTD_TYPE",
        property_label="RTD type",
        description="Type of the RTD (e.g., Pt100).",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_TYPE:v0"],
    )

    min_operating_temperature_celsius = PropertyTypeAssignment(
        code="MIN_OPERATING_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Minimum operating temperature",
        units="celsius",
        description="Lowest temperature at which the sensor can be used.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_MIN_TEMP:v0"],
    )

    max_operating_temperature_celsius = PropertyTypeAssignment(
        code="MAX_OPERATING_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Maximum operating temperature",
        units="celsius",
        description="Highest temperature at which the sensor can be used.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_MAX_TEMP:v0"],
    )

    rtd_accuracy_class = PropertyTypeAssignment(
        code="RTD_ACCURACY_CLASS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RTD_ACCURACY_CLASS",
        property_label="Accuracy class",
        description="Accuracy class of the RTD (e.g., Class A).",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_ACCURACY_CLASS:v0"],
    )

    insulation_material = PropertyTypeAssignment(
        code="INSULATION_MATERIAL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="INSULATION_MATERIAL",
        property_label="Insulation material",
        description="Insulation material of the sensor cable.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_INSULATION_MATERIAL:v0"],
    )

    cover_tube_diameter_millimeter = PropertyTypeAssignment(
        code="COVER_TUBE_DIAMETER_MILLIMETER",
        data_type="REAL",
        property_label="Cover tube diameter",
        units="millimeter",
        description="Diameter of the cover tube.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_COVER_TUBE_DIAMETER:v0"],
    )

    cover_tube_length_millimeter = PropertyTypeAssignment(
        code="COVER_TUBE_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Cover tube length",
        units="millimeter",
        description="Length of the cover tube.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_COVER_TUBE_LENGTH:v0"],
    )

    cable_length_millimeter = PropertyTypeAssignment(
        code="CABLE_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Cable length",
        units="millimeter",
        description="Length of the sensor cable.",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_CABLE_LENGTH:v0"],
    )

    rtd_connection_type = PropertyTypeAssignment(
        code="RTD_CONNECTION_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RTD_CONNECTION_TYPE",
        property_label="Connection",
        description="Wire connection type of the RTD (e.g., 4-wire).",
        mandatory=False,
        section="RTD Specifications",
        prev_versions=["RTD_CONNECTION:v0"],
    )


class Thermocouple(Sensor):
    defs = ObjectTypeDef(
        code="THERMOCOUPLE",
        description="A Thermocouple is a sensor that measures temperature through the voltage generated at "
        "the junction of two different metals.",
        generated_code_prefix="THERMOC",
        prev_versions=["INSTRUMENT.THERMOCOUPLE:v0"],
    )

    thermocouple_type = PropertyTypeAssignment(
        code="THERMOCOUPLE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="THERMOCOUPLE_TYPE",
        property_label="Thermocouple type",
        description="Type of the thermocouple (e.g., Type K).",
        mandatory=True,
        section="Thermocouple Specifications",
        prev_versions=["TC_TYPE:v0"],
    )

    min_operating_temperature_celsius = PropertyTypeAssignment(
        code="MIN_OPERATING_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Minimum operating temperature",
        units="celsius",
        description="Lowest temperature at which the sensor can be used.",
        mandatory=False,
        section="Thermocouple Specifications",
        prev_versions=["TC_MIN_TEMP:v0"],
    )

    max_operating_temperature_celsius = PropertyTypeAssignment(
        code="MAX_OPERATING_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Maximum operating temperature",
        units="celsius",
        description="Highest temperature at which the sensor can be used.",
        mandatory=False,
        section="Thermocouple Specifications",
        prev_versions=["TC_MAX_TEMP:v0"],
    )

    diameter_millimeter = PropertyTypeAssignment(
        code="DIAMETER_MILLIMETER",
        data_type="REAL",
        property_label="Diameter",
        units="millimeter",
        description="Diameter of the thermocouple.",
        mandatory=False,
        section="Thermocouple Specifications",
        prev_versions=["TC_DIAMETER:v0"],
    )

    cable_length_millimeter = PropertyTypeAssignment(
        code="CABLE_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Cable length",
        units="millimeter",
        description="Length of the sensor cable.",
        mandatory=False,
        section="Thermocouple Specifications",
        prev_versions=["TC_CABLE_LENGTH:v0"],
    )

    has_connector = PropertyTypeAssignment(
        code="HAS_CONNECTOR",
        data_type="BOOLEAN",
        property_label="Connector",
        description="Whether the thermocouple has a connector.",
        mandatory=False,
        section="Thermocouple Specifications",
        prev_versions=["TC_CONNECTOR:v0"],
    )
