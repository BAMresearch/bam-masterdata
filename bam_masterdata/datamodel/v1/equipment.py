# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Equipment*
# ├── SampleHolder
# ├── AlignmentFixture
# ├── GasBottle
# ├── Lens
# ├── CentrifugeRotor
# ├── Freezer
# ├── FlashLamp
# ├── HydraulicCylinder
# ├── PowerSupply
# ├── Scale
# ├── Servovalve
# ├── MeasuringAmplifier
# └── ObjectiveSpacer
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.entities import Equipment
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class SampleHolder(Equipment):
    defs = ObjectTypeDef(
        code="SAMPLE_HOLDER",
        description="A SampleHolder is a piece of equipment that holds or encloses a sample or test piece "
        "during a measurement or test.",
        generated_code_prefix="SAMP_HOLD",
        prev_versions=[
            "SAMPLE_HOLDER:v0",
            "INSTRUMENT_ACCESSORY.CREEP_TEST_TEST_PIECE_HOLDER_SYSTEM:v0",
        ],
    )

    # ! Mandatory in SAMPLE_HOLDER:v0, optional here: the creep-test holders migrated to this type have no value.
    sample_holder_material = PropertyTypeAssignment(
        code="SAMPLE_HOLDER_MATERIAL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SAMPLE_HOLDER_MATERIAL",
        property_label="Holder material",
        description="Material of the sample holder.",
        mandatory=False,
        section="Sample Holder Specifications",
        prev_versions=["SAMPLE_HOLDER_MATERIAL:v0"],
    )

    # ! Mandatory in SAMPLE_HOLDER:v0, optional here: the creep-test holders migrated to this type have no value.
    wall_thickness_millimeter = PropertyTypeAssignment(
        code="WALL_THICKNESS_MILLIMETER",
        data_type="REAL",
        property_label="Effective wall thickness",
        units="millimeter",
        description="Effective wall thickness of the sample container.",
        mandatory=False,
        section="Sample Holder Specifications",
        prev_versions=["SAMPLE_HOLDER_THICKNESS_IN_MM:v0"],
    )

    effective_size_millimeter = PropertyTypeAssignment(
        code="EFFECTIVE_SIZE_MILLIMETER",
        data_type="REAL",
        property_label="Effective size",
        units="millimeter",
        description="Instrument-specific relevant size of the holder.",
        mandatory=False,
        section="Sample Holder Specifications",
        prev_versions=["SIZE_EFFECTIVE_MM:v0"],
    )

    fixing_technique = PropertyTypeAssignment(
        code="FIXING_TECHNIQUE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FIXING_TECHNIQUE",
        property_label="Fixing technique",
        description="Technique used to fix the test piece in the holder.",
        mandatory=False,
        section="Sample Holder Specifications",
        prev_versions=["CREEP_TEST_FIXING_TECHNIQUE:v0"],
    )


class AlignmentFixture(Equipment):
    defs = ObjectTypeDef(
        code="ALIGNMENT_FIXTURE",
        description="An AlignmentFixture is a piece of equipment used to align the load train of a testing "
        "machine.",
        generated_code_prefix="ALIGN_FIX",
        prev_versions=["INSTRUMENT.ALIGNMENT_FIXTURE:v0"],
    )

    max_static_force_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force",
        units="kilonewton",
        description="Maximum static force the alignment fixture can carry.",
        mandatory=False,
        section="Alignment Fixture Specifications",
        prev_versions=["MAX_STATIC_FORCE:v0"],
    )

    max_dynamic_force_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force",
        units="kilonewton",
        description="Maximum dynamic force the alignment fixture can carry.",
        mandatory=False,
        section="Alignment Fixture Specifications",
        prev_versions=["MAX_DYNAMIC_FORCE:v0"],
    )


class GasBottle(Equipment):
    defs = ObjectTypeDef(
        code="GAS_BOTTLE",
        description="A GasBottle is a pressurized container holding a specific gas or gas mixture.",
        generated_code_prefix="GAS_BOT",
        prev_versions=["GAS_BOTTLE:v0"],
    )

    # ! The six v0 fields VOLUME_PERCENT_<GAS> (in vol-%) become one entry each, e.g.
    # ! VOLUME_PERCENT_ARGON = 82 -> "Ar 82 %".
    gas_composition = PropertyTypeAssignment(
        code="GAS_COMPOSITION",
        data_type="VARCHAR",
        property_label="Gas composition",
        description="Gas and its volume fraction in the mixture, one entry per gas (e.g., 'Ar 82 %').",
        mandatory=False,
        multivalued=True,
        section="Gas Bottle Specifications",
        prev_versions=[
            "VOLUME_PERCENT_ARGON:v0",
            "VOLUME_PERCENT_CARBON_DIOXIDE:v0",
            "VOLUME_PERCENT_OXYGEN:v0",
            "VOLUME_PERCENT_HELIUM:v0",
            "VOLUME_PERCENT_HYDROGEN:v0",
            "VOLUME_PERCENT_NITROGEN:v0",
        ],
    )

    gas_volume_liter = PropertyTypeAssignment(
        code="GAS_VOLUME_LITER",
        data_type="REAL",
        property_label="Gas volume",
        units="liter",
        description="Volume of gas in the bottle.",
        mandatory=True,
        section="Gas Bottle Specifications",
        prev_versions=["GAS_VOLUME:v0"],
    )

    gas_pressure_bar = PropertyTypeAssignment(
        code="GAS_PRESSURE_BAR",
        data_type="REAL",
        property_label="Gas pressure",
        units="bar",
        description="Pressure of the gas in the bottle.",
        mandatory=True,
        section="Gas Bottle Specifications",
        prev_versions=["GAS_PRESSURE_BAR:v0"],
    )


class Lens(Equipment):
    defs = ObjectTypeDef(
        code="LENS",
        description="A Lens is an optical component used together with a camera to form an image.",
        generated_code_prefix="LENS",
        prev_versions=["INSTRUMENT.CAMERA.LENS:v0"],
    )

    # Not migrated: the image sensor fields that INSTRUMENT.CAMERA.LENS:v0 inherited from
    # INSTRUMENT.CAMERA:v0, as they describe the camera, not the lens.

    focal_length_millimeter = PropertyTypeAssignment(
        code="FOCAL_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Focal length",
        units="millimeter",
        description="Focal length of the lens.",
        mandatory=True,
        section="Lens Specifications",
        prev_versions=["LENS_FOCALLENGTH:v0"],
    )

    max_aperture = PropertyTypeAssignment(
        code="MAX_APERTURE",
        data_type="REAL",
        property_label="Maximum aperture (f-number)",
        description="Maximum aperture of the lens, given as f-number (e.g., 1.8 for f/1.8).",
        mandatory=False,
        section="Lens Specifications",
        prev_versions=["LENS_APERTURE_MAX:v0"],
    )

    min_aperture = PropertyTypeAssignment(
        code="MIN_APERTURE",
        data_type="REAL",
        property_label="Minimum aperture (f-number)",
        description="Minimum aperture of the lens, given as f-number (e.g., 22 for f/22).",
        mandatory=False,
        section="Lens Specifications",
        prev_versions=["LENS_APERTURE_MIN:v0"],
    )

    is_confocal = PropertyTypeAssignment(
        code="IS_CONFOCAL",
        data_type="BOOLEAN",
        property_label="Confocal optics",
        description="Whether the lens has confocal optics.",
        mandatory=False,
        section="Lens Specifications",
        prev_versions=["LENS_CONFOCAL:v0"],
    )

    lens_mount_type = PropertyTypeAssignment(
        code="LENS_MOUNT_TYPE",
        data_type="VARCHAR",
        property_label="Lens mount",
        description="The lens mount of a camera or lens",
        mandatory=False,
        section="Lens Specifications",
        prev_versions=["LENS_MOUNT_TYPE:v0"],
    )


class CentrifugeRotor(Equipment):
    defs = ObjectTypeDef(
        code="CENTRIFUGE_ROTOR",
        description="A CentrifugeRotor is the exchangeable part of a centrifuge that holds the sample vials "
        "or tubes.",
        generated_code_prefix="CENTRIF_ROT",
        prev_versions=["INSTRUMENT.CENTRIFUGE_ROTOR:v0"],
    )

    max_rotational_speed_rpm = PropertyTypeAssignment(
        code="MAX_ROTATIONAL_SPEED_RPM",
        data_type="REAL",
        property_label="Maximum rotational speed",
        units="rpm",
        description="Maximum rotational speed of the rotor.",
        mandatory=False,
        section="Centrifuge Rotor Specifications",
        prev_versions=["CENTRIFUGE_ROTOR.MAXIMUM_SPEED_RPM:v0"],
    )

    max_relative_centrifugal_force_standard_gravity = PropertyTypeAssignment(
        code="MAX_RELATIVE_CENTRIFUGAL_FORCE_STANDARD_GRAVITY",
        data_type="REAL",
        property_label="Maximum relative centrifugal force",
        units="standard_gravity",
        description="Maximum relative centrifugal force (RCF) of the rotor as a multiple of standard "
        "gravity (g).",
        mandatory=False,
        section="Centrifuge Rotor Specifications",
        prev_versions=["CENTRIFUGE_ROTOR.MAXIMUM_SPEED_RCF:v0"],
    )

    max_n_vials = PropertyTypeAssignment(
        code="MAX_N_VIALS",
        data_type="INTEGER",
        property_label="Maximum number of vials",
        description="Maximum number of vials the rotor can hold.",
        mandatory=False,
        section="Centrifuge Rotor Specifications",
        prev_versions=["CENTRIFUGE_ROTOR.MAXIMUM_CAPACITY_VIALS:v0"],
    )

    max_capacity_volume_milliliter = PropertyTypeAssignment(
        code="MAX_CAPACITY_VOLUME_MILLILITER",
        data_type="REAL",
        property_label="Maximum capacity (volume)",
        units="milliliter",
        description="Maximum total volume the rotor can hold.",
        mandatory=False,
        section="Centrifuge Rotor Specifications",
        prev_versions=["CENTRIFUGE_ROTOR.MAXIMUM_CAPACITY_VOLUME:v0"],
    )

    compatible_vials = PropertyTypeAssignment(
        code="COMPATIBLE_VIALS",
        data_type="VARCHAR",
        property_label="Compatible vials",
        description="Vials that fit the rotor, possibly with adapters.",
        mandatory=False,
        section="Centrifuge Rotor Specifications",
        prev_versions=["CENTRIFUGE_ROTOR.COMPATIBLE_VIALS:v0"],
    )


class Freezer(Equipment):
    defs = ObjectTypeDef(
        code="FREEZER",
        description="A Freezer is a piece of equipment that stores samples or materials at low temperature.",
        generated_code_prefix="FREEZ",
        prev_versions=["INSTRUMENT.FREEZER:v0"],
    )

    min_temperature_celsius = PropertyTypeAssignment(
        code="MIN_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Minimum temperature",
        units="celsius",
        description="Minimum temperature that can be set.",
        mandatory=True,
        section="Freezer Specifications",
        prev_versions=["TEMP_MIN_CELSIUS:v0"],
    )

    max_temperature_celsius = PropertyTypeAssignment(
        code="MAX_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Maximum temperature",
        units="celsius",
        description="Maximum temperature that can be set.",
        mandatory=True,
        section="Freezer Specifications",
        prev_versions=["TEMP_MAX_CELSIUS:v0"],
    )


class FlashLamp(Equipment):
    defs = ObjectTypeDef(
        code="FLASH_LAMP",
        description="A FlashLamp is a lamp that emits short, intense pulses of light, e.g. for heating in "
        "thermography.",
        generated_code_prefix="FLASH_LAMP",
        prev_versions=["INSTRUMENT.FLASH_LAMP:v0"],
    )

    max_pulse_energy_joule = PropertyTypeAssignment(
        code="MAX_PULSE_ENERGY_JOULE",
        data_type="REAL",
        property_label="Maximum pulse energy",
        units="joule",
        description="Maximum energy of one light pulse.",
        mandatory=True,
        section="Flash Lamp Specifications",
        prev_versions=["MAX_PULSE_ENERGY_IN_JOULE:v0"],
    )

    lamp_shape = PropertyTypeAssignment(
        code="LAMP_SHAPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FLASH_LAMP_SHAPE",
        property_label="Lamp shape",
        description="Shape of the flash lamp.",
        mandatory=True,
        section="Flash Lamp Specifications",
        prev_versions=["FLASH_LAMP_SHAPE:v0"],
    )


class HydraulicCylinder(Equipment):
    defs = ObjectTypeDef(
        code="HYDRAULIC_CYLINDER",
        description="A HydraulicCylinder is a hydraulic actuator that applies the load in a servohydraulic "
        "testing machine.",
        generated_code_prefix="HYD_CYL",
        prev_versions=["INSTRUMENT.HYDRAULIC_CYLINDER:v0"],
    )

    type_code = PropertyTypeAssignment(
        code="TYPE_CODE",
        data_type="VARCHAR",
        property_label="Type code",
        description="Type code as specified by the manufacturer.",
        mandatory=False,
        section="Hydraulic Cylinder Specifications",
        prev_versions=["CYLINDER_TYPE:v0"],
    )

    max_static_force_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force",
        units="kilonewton",
        description="Maximum static force of the cylinder.",
        mandatory=True,
        section="Hydraulic Cylinder Specifications",
        prev_versions=["MAX_STATIC_FORCE:v0"],
    )

    max_dynamic_force_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force",
        units="kilonewton",
        description="Maximum dynamic force of the cylinder.",
        mandatory=True,
        section="Hydraulic Cylinder Specifications",
        prev_versions=["MAX_DYNAMIC_FORCE:v0"],
    )

    max_excitation_voltage_volt = PropertyTypeAssignment(
        code="MAX_EXCITATION_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum excitation voltage",
        units="volt",
        description="Maximum excitation voltage.",
        mandatory=True,
        section="Hydraulic Cylinder Specifications",
        prev_versions=["MAX_EXCITATION_VOLTAGE:v0"],
    )


class PowerSupply(Equipment):
    defs = ObjectTypeDef(
        code="POWER_SUPPLY",
        description="A PowerSupply is a piece of equipment that supplies electrical power to other devices.",
        generated_code_prefix="POW_SUP",
        prev_versions=["INSTRUMENT.POWER_SUPPLY:v0"],
    )

    n_outputs = PropertyTypeAssignment(
        code="N_OUTPUTS",
        data_type="INTEGER",
        property_label="Number of outputs",
        description="Number of outputs of the power supply.",
        mandatory=False,
        section="Power Supply Specifications",
        prev_versions=["NUMBER_OF_OUTPUTS:v0"],
    )

    max_output_voltage_volt = PropertyTypeAssignment(
        code="MAX_OUTPUT_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum output voltage",
        units="volt",
        description="Maximum output voltage of the power supply.",
        mandatory=False,
        section="Power Supply Specifications",
        prev_versions=["MAX_OUTPUT_VOLTAGE:v0"],
    )

    max_output_current_ampere = PropertyTypeAssignment(
        code="MAX_OUTPUT_CURRENT_AMPERE",
        data_type="REAL",
        property_label="Maximum output current",
        units="ampere",
        description="Maximum output current of the power supply.",
        mandatory=False,
        section="Power Supply Specifications",
        prev_versions=["MAX_OUTPUT_CURRENT:v0"],
    )


class Scale(Equipment):
    defs = ObjectTypeDef(
        code="SCALE",
        description="A Scale is a piece of equipment used to determine the mass of an object.",
        generated_code_prefix="SCALE",
        prev_versions=["INSTRUMENT.SCALE:v0"],
    )

    # ! v0 stored the next three values in the unit given by UNIT_MASS:v0 (e.g. kg, mg); migration
    # ! converts them to gram.
    min_weight_gram = PropertyTypeAssignment(
        code="MIN_WEIGHT_GRAM",
        data_type="REAL",
        property_label="Minimum weight",
        units="gram",
        description="Minimum weight the scale can measure.",
        mandatory=True,
        section="Scale Specifications",
        prev_versions=["WEIGHT_MIN:v0"],
    )

    max_weight_gram = PropertyTypeAssignment(
        code="MAX_WEIGHT_GRAM",
        data_type="REAL",
        property_label="Maximum weight",
        units="gram",
        description="Maximum weight the scale can measure.",
        mandatory=True,
        section="Scale Specifications",
        prev_versions=["WEIGHT_MAX:v0"],
    )

    precision_gram = PropertyTypeAssignment(
        code="PRECISION_GRAM",
        data_type="REAL",
        property_label="Precision",
        units="gram",
        description="Measurement precision of the scale.",
        mandatory=False,
        section="Scale Specifications",
        prev_versions=["PRECISION_MASS:v0"],
    )


class Servovalve(Equipment):
    defs = ObjectTypeDef(
        code="SERVOVALVE",
        description="A Servovalve is a valve that controls the oil flow in a servohydraulic testing machine.",
        generated_code_prefix="SERVOV",
        prev_versions=["INSTRUMENT.SERVOVALVE:v0"],
    )

    # ! VALVE_MODEL_ID:v0 is migrated to DEVICE_MODEL_NAME (Device).
    type_code = PropertyTypeAssignment(
        code="TYPE_CODE",
        data_type="VARCHAR",
        property_label="Type code",
        description="Type code as specified by the manufacturer.",
        mandatory=False,
        section="Servovalve Specifications",
        prev_versions=["VALVE_TYPE_ID:v0"],
    )

    rated_flow_liter_per_minute = PropertyTypeAssignment(
        code="RATED_FLOW_LITER_PER_MINUTE",
        data_type="REAL",
        property_label="Rated flow",
        units="liter/minute",
        description="Rated oil flow of the valve.",
        mandatory=True,
        section="Servovalve Specifications",
        prev_versions=["RATED_FLOW:v0"],
    )

    max_pressure_bar = PropertyTypeAssignment(
        code="MAX_PRESSURE_BAR",
        data_type="REAL",
        property_label="Maximum operating pressure",
        units="bar",
        description="Maximum operating pressure of the valve.",
        mandatory=True,
        section="Servovalve Specifications",
        prev_versions=["MAX_PRESSURE:v0"],
    )

    rated_power_kilowatt = PropertyTypeAssignment(
        code="RATED_POWER_KILOWATT",
        data_type="REAL",
        property_label="Rated power",
        units="kilowatt",
        description="Rated power of the valve.",
        mandatory=True,
        section="Servovalve Specifications",
        prev_versions=["RATED_POWER:v0"],
    )


class MeasuringAmplifier(Equipment):
    defs = ObjectTypeDef(
        code="MEASURING_AMPLIFIER",
        description="A MeasuringAmplifier is a piece of equipment that conditions and amplifies the signals "
        "of sensors, e.g. strain gauges or force transducers.",
        generated_code_prefix="MEAS_AMP",
        prev_versions=["INSTRUMENT.MEASURING_AMPLIFIER:v0"],
    )

    bandwidth_hertz = PropertyTypeAssignment(
        code="BANDWIDTH_HERTZ",
        data_type="REAL",
        property_label="Bandwidth",
        units="hertz",
        description="Bandwidth of the amplifier.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["BANDWIDTH:v0"],
    )

    accuracy_class_vde0410 = PropertyTypeAssignment(
        code="ACCURACY_CLASS_VDE0410",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ACCURACY_CLASS_VDE0410",
        property_label="Accuracy class (VDE 0410)",
        description="Accuracy class according to VDE 0410.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["ACCURACY_CLASS_VDE0410:v0"],
    )

    n_inputs = PropertyTypeAssignment(
        code="N_INPUTS",
        data_type="INTEGER",
        property_label="Number of inputs",
        description="Number of inputs of the amplifier.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["NUMBER_OF_INPUTS:v0"],
    )

    min_excitation_voltage_volt = PropertyTypeAssignment(
        code="MIN_EXCITATION_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Minimum excitation voltage",
        units="volt",
        description="Minimum excitation voltage.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["MIN_EXCITATION_VOLTAGE:v0"],
    )

    max_excitation_voltage_volt = PropertyTypeAssignment(
        code="MAX_EXCITATION_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum excitation voltage",
        units="volt",
        description="Maximum excitation voltage.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["MAX_EXCITATION_VOLTAGE:v0"],
    )

    max_common_mode_voltage_volt = PropertyTypeAssignment(
        code="MAX_COMMON_MODE_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum common mode voltage",
        units="volt",
        description="Maximum common mode voltage at the inputs.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["MAX_COMMON_MODE_VOLTAGE:v0"],
    )

    n_analog_outputs = PropertyTypeAssignment(
        code="N_ANALOG_OUTPUTS",
        data_type="INTEGER",
        property_label="Number of analog outputs",
        description="Number of analog outputs of the amplifier.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["NUMBER_OF_ANALOG_OUTPUTS:v0"],
    )

    min_analog_output_voltage_volt = PropertyTypeAssignment(
        code="MIN_ANALOG_OUTPUT_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Minimum analog output voltage",
        units="volt",
        description="Minimum voltage of the analog outputs.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MIN:v0"],
    )

    max_analog_output_voltage_volt = PropertyTypeAssignment(
        code="MAX_ANALOG_OUTPUT_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum analog output voltage",
        units="volt",
        description="Maximum voltage of the analog outputs.",
        mandatory=False,
        section="Measuring Amplifier Specifications",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MAX:v0"],
    )


class ObjectiveSpacer(Equipment):
    defs = ObjectTypeDef(
        code="OBJECTIVE_SPACER",
        description="An ObjectiveSpacer is a spacer ring mounted between a camera and its objective (lens).",
        generated_code_prefix="OBJ_SPACER",
        prev_versions=["INSTRUMENT.OBJECTIVE_SPACER:v0"],
    )

    thickness_millimeter = PropertyTypeAssignment(
        code="THICKNESS_MILLIMETER",
        data_type="REAL",
        property_label="Thickness",
        units="millimeter",
        description="Thickness of the spacer.",
        mandatory=True,
        section="Objective Spacer Specifications",
        prev_versions=["THICKNESS_IN_MILLIMETER:v0"],
    )
