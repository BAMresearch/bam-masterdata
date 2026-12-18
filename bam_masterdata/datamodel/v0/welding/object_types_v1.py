"""Object types for representing the v1 welding workflow in the v0 datamodel."""

from bam_masterdata.datamodel.v0.instruments import LaserGeneral
from bam_masterdata.datamodel.v0.object_types import (
    ExperimentalStep,
    GasBottle,
    Instrument,
    MaterialV1,
    Named,
    ParameterSet,
    RawMaterialCode,
    Sample,
)
from bam_masterdata.datamodel.v0.welding.object_types import LaserMagnet
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class CuttingProcess(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.CUTTING_PROCESS",
        description="A reusable definition of a cutting method.",
        generated_code_prefix="CUT_PROC",
    )

    process_number = PropertyTypeAssignment(
        code="PROCESS_NUMBER",
        data_type="VARCHAR",
        property_label="Process number",
        description="ISO 4063 number identifying the process.",
        section="Process Identification",
        mandatory=False,
    )

    standard_edition = PropertyTypeAssignment(
        code="STANDARD_EDITION",
        data_type="VARCHAR",
        property_label="Standard edition",
        description="Edition of ISO 4063 used to identify the process.",
        section="Process Identification",
        mandatory=False,
    )


class Cutting(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.CUTTING",
        description="A cutting operation that produces workpieces from stock material.",
        generated_code_prefix="CUT",
    )


class WeldingProcess(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.WELDING_PROCESS",
        description="A reusable definition of a welding method.",
        generated_code_prefix="WELD_PROC",
    )

    process_number = PropertyTypeAssignment(
        code="PROCESS_NUMBER",
        data_type="VARCHAR",
        property_label="Process number",
        description="ISO 4063 number identifying the process.",
        section="Process Identification",
        mandatory=False,
    )

    standard_edition = PropertyTypeAssignment(
        code="STANDARD_EDITION",
        data_type="VARCHAR",
        property_label="Standard edition",
        description="Edition of ISO 4063 used to identify the process.",
        section="Process Identification",
        mandatory=False,
    )


class WeldingJoint(Sample):
    defs = ObjectTypeDef(
        code="SAMPLE.WELDING_JOINT",
        description="The arrangement and preparation of workpieces at the location to be welded.",
        generated_code_prefix="WELD_JOINT",
    )

    joint_status = PropertyTypeAssignment(
        code="JOINT_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.JOINT_STATES",
        property_label="Joint status",
        description="Current state of the welding joint.",
        section="Joint Details",
        mandatory=False,
    )

    joint_type = PropertyTypeAssignment(
        code="JOINT_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.JOINT_TYPES",
        property_label="Joint type",
        description="Arrangement of the workpieces in the welding joint.",
        section="Joint Details",
        mandatory=False,
    )

    groove_type = PropertyTypeAssignment(
        code="GROOVE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.GROOVE_TYPES",
        property_label="Groove type",
        description="Groove preparation identified by its unique code number and type name.",
        section="Groove Preparation",
        mandatory=False,
    )

    workpiece_thickness = LaserMagnet.workpiece_thickness.model_copy(
        update={"section": "Groove Preparation"}
    )

    workpiece_thickness2 = PropertyTypeAssignment(
        code="WORKPIECE_THICKNESS_2",
        data_type="REAL",
        property_label="Workpiece thickness 2",
        description="Thickness of the second workpiece.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    root_gap = PropertyTypeAssignment(
        code="ROOT_GAP",
        data_type="REAL",
        property_label="Root gap",
        description="Gap between the workpieces at the joint root.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    root_face = PropertyTypeAssignment(
        code="ROOT_FACE",
        data_type="REAL",
        property_label="Root face",
        description="Dimension of the root face of the joint preparation.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    root_face2 = PropertyTypeAssignment(
        code="ROOT_FACE_2",
        data_type="REAL",
        property_label="Root face 2",
        description="Dimension of the second root face of the joint preparation.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    root_face3 = PropertyTypeAssignment(
        code="ROOT_FACE_3",
        data_type="REAL",
        property_label="Root face 3",
        description="Dimension of the third root face of the joint preparation.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    bevel_radius = PropertyTypeAssignment(
        code="BEVEL_RADIUS",
        data_type="REAL",
        property_label="Bevel radius",
        description="Radius of the bevel in the joint preparation.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    bevel_radius2 = PropertyTypeAssignment(
        code="BEVEL_RADIUS_2",
        data_type="REAL",
        property_label="Bevel radius 2",
        description="Radius of the second bevel in the joint preparation.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )

    bevel_angle = PropertyTypeAssignment(
        code="BEVEL_ANGLE",
        data_type="REAL",
        property_label="Bevel angle",
        description="Angle of the bevel in the joint preparation.",
        units="deg",
        section="Groove Preparation",
        mandatory=False,
    )

    bevel_angle2 = PropertyTypeAssignment(
        code="BEVEL_ANGLE_2",
        data_type="REAL",
        property_label="Bevel angle 2",
        description="Angle of the second bevel in the joint preparation.",
        units="deg",
        section="Groove Preparation",
        mandatory=False,
    )

    groove_angle = PropertyTypeAssignment(
        code="GROOVE_ANGLE",
        data_type="REAL",
        property_label="Groove angle",
        description="Angle of the groove in the joint preparation.",
        units="deg",
        section="Groove Preparation",
        mandatory=False,
    )

    groove_angle2 = PropertyTypeAssignment(
        code="GROOVE_ANGLE_2",
        data_type="REAL",
        property_label="Groove angle 2",
        description="Angle of the second groove in the joint preparation.",
        units="deg",
        section="Groove Preparation",
        mandatory=False,
    )

    special_depth = PropertyTypeAssignment(
        code="SPECIAL_DEPTH",
        data_type="REAL",
        property_label="Special depth",
        description="Special depth used for the 4.1.2 Frontal-Face-Groove type.",
        units="mm",
        section="Groove Preparation",
        mandatory=False,
    )


class WeldingWireAlloy(MaterialV1):
    defs = ObjectTypeDef(
        code="MATERIAL_V1.WELDING_WIRE_ALLOY",
        description="A reusable alloy specification for welding wire.",
        generated_code_prefix="WIRE_ALLOY",
    )

    alias = RawMaterialCode.alias

    material_group = RawMaterialCode.material_group

    characteristics = RawMaterialCode.characteristics

    alloy_standard = PropertyTypeAssignment(
        code="ALLOY_STANDARD",
        data_type="VARCHAR",
        property_label="Alloy standard",
        description="Standard and edition used to classify the welding wire alloy.",
        section="Alloy Identification",
        mandatory=False,
    )

    alloy_designation = PropertyTypeAssignment(
        code="ALLOY_DESIGNATION",
        data_type="VARCHAR",
        property_label="Alloy designation",
        description="Designation of the welding wire alloy according to the specified standard.",
        section="Alloy Identification",
        mandatory=False,
    )


class GasMixture(MaterialV1):
    defs = ObjectTypeDef(
        code="MATERIAL_V1.GAS_MIXTURE",
        description="A reusable gas composition for welding.",
        generated_code_prefix="GAS_MIX",
    )

    volume_percent_argon = GasBottle.volume_percent_argon

    volume_percent_helium = GasBottle.volume_percent_helium

    volume_percent_carbon_dioxide = GasBottle.volume_percent_carbon_dioxide

    volume_percent_oxygen = GasBottle.volume_percent_oxygen

    volume_percent_nitrogen = GasBottle.volume_percent_nitrogen

    volume_percent_hydrogen = GasBottle.volume_percent_hydrogen

    mixture_standard = PropertyTypeAssignment(
        code="MIXTURE_STANDARD",
        data_type="VARCHAR",
        property_label="Mixture standard",
        description="Standard and edition used to classify the mixture.",
        section="Mixture Identification",
        mandatory=False,
    )

    mixture_designation = PropertyTypeAssignment(
        code="MIXTURE_DESIGNATION",
        data_type="VARCHAR",
        property_label="Mixture designation",
        description="Designation of the mixture according to the specified standard.",
        section="Mixture Identification",
        mandatory=False,
    )


class Weld(Sample):
    defs = ObjectTypeDef(
        code="SAMPLE.WELD",
        description="The physical result of a welding operation.",
        generated_code_prefix="WELD",
    )


class Weldment(Sample):
    defs = ObjectTypeDef(
        code="SAMPLE.WELDMENT",
        description="An assembly incorporating one or more welded joints.",
        generated_code_prefix="WELDMENT",
    )


class Component(Sample):
    defs = ObjectTypeDef(
        code="SAMPLE.COMPONENT",
        description="An assembly that can contain multiple weldments.",
        generated_code_prefix="COMPONENT",
    )


class RobotExecution(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.ROBOT_EXECUTION",
        description="One execution of a robot program or subprogram.",
        generated_code_prefix="ROBOT_EXEC",
    )


class WeldingTorchNeck(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.WELDING_TORCH_NECK",
        description="The neck component of an arc welding torch.",
        generated_code_prefix="TORCH_NECK",
    )


class WeldingGasNozzel(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.WELDING_GAS_NOZZEL",
        description="The gas nozzle component of an arc welding torch.",
        generated_code_prefix="GAS_NOZZLE",
    )


class WeldingContactTip(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.WELDING_CONTACT_TIP",
        description="The contact tip component of an arc welding torch.",
        generated_code_prefix="CONTACT_TIP",
    )


class CameraCalibration(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.CAMERA_CALIBRATION",
        description="A camera calibration run that estimates camera and lens parameters.",
        generated_code_prefix="CAM_CAL",
    )


class CameraCalibrationParameters(ParameterSet):
    defs = ObjectTypeDef(
        code="PARAMETER_SET.CAMERA_CALIBRATION_PARAMETERS",
        description="Parameters obtained from a camera calibration run.",
        generated_code_prefix="CAM_CAL_PARAMS",
    )

    focal_length_fx = PropertyTypeAssignment(
        code="FOCAL_LENGTH_FX",
        data_type="REAL",
        property_label="Focal length fx",
        description="Horizontal focal length in image coordinates.",
        units="pixel",
        section="Camera Intrinsics",
        mandatory=False,
    )

    focal_length_fy = PropertyTypeAssignment(
        code="FOCAL_LENGTH_FY",
        data_type="REAL",
        property_label="Focal length fy",
        description="Vertical focal length in image coordinates.",
        units="pixel",
        section="Camera Intrinsics",
        mandatory=False,
    )

    principal_point_cx = PropertyTypeAssignment(
        code="PRINCIPAL_POINT_CX",
        data_type="REAL",
        property_label="Principal point cx",
        description="Horizontal coordinate of the principal point.",
        units="pixel",
        section="Camera Intrinsics",
        mandatory=False,
    )

    principal_point_cy = PropertyTypeAssignment(
        code="PRINCIPAL_POINT_CY",
        data_type="REAL",
        property_label="Principal point cy",
        description="Vertical coordinate of the principal point.",
        units="pixel",
        section="Camera Intrinsics",
        mandatory=False,
    )

    skew = PropertyTypeAssignment(
        code="CAMERA_SKEW",
        data_type="REAL",
        property_label="Skew",
        description="Skew term in the camera intrinsic matrix.",
        units="pixel",
        section="Camera Intrinsics",
        mandatory=False,
    )

    radial_distortion_k1 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K1",
        data_type="REAL",
        property_label="Radial distortion k1",
        description="First radial distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    radial_distortion_k2 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K2",
        data_type="REAL",
        property_label="Radial distortion k2",
        description="Second radial distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    radial_distortion_k3 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K3",
        data_type="REAL",
        property_label="Radial distortion k3",
        description="Third radial distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    radial_distortion_k4 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K4",
        data_type="REAL",
        property_label="Radial distortion k4",
        description="Fourth radial distortion coefficient, used by the rational model.",
        section="Lens Distortion",
        mandatory=False,
    )

    radial_distortion_k5 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K5",
        data_type="REAL",
        property_label="Radial distortion k5",
        description="Fifth radial distortion coefficient, used by the rational model.",
        section="Lens Distortion",
        mandatory=False,
    )

    radial_distortion_k6 = PropertyTypeAssignment(
        code="RADIAL_DISTORTION_K6",
        data_type="REAL",
        property_label="Radial distortion k6",
        description="Sixth radial distortion coefficient, used by the rational model.",
        section="Lens Distortion",
        mandatory=False,
    )

    tangential_distortion_p1 = PropertyTypeAssignment(
        code="TANGENTIAL_DISTORTION_P1",
        data_type="REAL",
        property_label="Tangential distortion p1",
        description="First tangential distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    tangential_distortion_p2 = PropertyTypeAssignment(
        code="TANGENTIAL_DISTORTION_P2",
        data_type="REAL",
        property_label="Tangential distortion p2",
        description="Second tangential distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    thin_prism_distortion_s1 = PropertyTypeAssignment(
        code="THIN_PRISM_DISTORTION_S1",
        data_type="REAL",
        property_label="Thin-prism distortion s1",
        description="First thin-prism distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    thin_prism_distortion_s2 = PropertyTypeAssignment(
        code="THIN_PRISM_DISTORTION_S2",
        data_type="REAL",
        property_label="Thin-prism distortion s2",
        description="Second thin-prism distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    thin_prism_distortion_s3 = PropertyTypeAssignment(
        code="THIN_PRISM_DISTORTION_S3",
        data_type="REAL",
        property_label="Thin-prism distortion s3",
        description="Third thin-prism distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    thin_prism_distortion_s4 = PropertyTypeAssignment(
        code="THIN_PRISM_DISTORTION_S4",
        data_type="REAL",
        property_label="Thin-prism distortion s4",
        description="Fourth thin-prism distortion coefficient.",
        section="Lens Distortion",
        mandatory=False,
    )

    sensor_tilt_tau_x = PropertyTypeAssignment(
        code="SENSOR_TILT_TAU_X",
        data_type="REAL",
        property_label="Sensor tilt tau x",
        description="Sensor tilt parameter about the x-axis.",
        units="rad",
        section="Lens Distortion",
        mandatory=False,
    )

    sensor_tilt_tau_y = PropertyTypeAssignment(
        code="SENSOR_TILT_TAU_Y",
        data_type="REAL",
        property_label="Sensor tilt tau y",
        description="Sensor tilt parameter about the y-axis.",
        units="rad",
        section="Lens Distortion",
        mandatory=False,
    )

    image_width = PropertyTypeAssignment(
        code="CALIBRATION_IMAGE_WIDTH",
        data_type="INTEGER",
        property_label="Image width",
        description="Width of the images used for calibration.",
        units="pixel",
        section="Calibration Details",
        mandatory=False,
    )

    image_height = PropertyTypeAssignment(
        code="CALIBRATION_IMAGE_HEIGHT",
        data_type="INTEGER",
        property_label="Image height",
        description="Height of the images used for calibration.",
        units="pixel",
        section="Calibration Details",
        mandatory=False,
    )

    rms_reprojection_error = PropertyTypeAssignment(
        code="RMS_REPROJECTION_ERROR",
        data_type="REAL",
        property_label="RMS reprojection error",
        description="Overall root-mean-square reprojection error.",
        units="pixel",
        section="Calibration Details",
        mandatory=False,
    )


class LaserCTW(ExperimentalStep):
    defs = ObjectTypeDef(
        code="EXPERIMENTAL_STEP.LASER_CTW",
        description="Laser welding with an externally applied strain.",
        generated_code_prefix="EXP.LASER_CTW",
    )

    weld_travel_speed = PropertyTypeAssignment(
        code="WELD_TRAVEL_SPEED",
        data_type="REAL",
        property_label="Welding travel speed",
        description="Travel speed along the weld.",
        units="cm/min",
        section="Welding Parameters",
        mandatory=False,
    )

    shielding_gas_flow = PropertyTypeAssignment(
        code="SHIELDING_GAS_FLOW",
        data_type="REAL",
        property_label="Shielding gas flow rate",
        description="Shielding gas flow rate.",
        units="L/min",
        section="Shielding Gas",
        mandatory=False,
    )

    shielding_gas_angle = PropertyTypeAssignment(
        code="SHIELDING_GAS_ANGLE",
        data_type="REAL",
        property_label="Shielding gas angle",
        description="Nozzle angle relative to the horizontal.",
        units="deg",
        section="Shielding Gas",
        mandatory=False,
    )

    backing_gas = PropertyTypeAssignment(
        code="BACKING_GAS",
        data_type="BOOLEAN",
        property_label="Backing gas used",
        description="Whether backing gas is used.",
        section="Shielding Gas",
        mandatory=False,
    )

    laser_power = LaserMagnet.laser_power.model_copy(
        update={"section": "Laser Parameters"},
    )

    laser_focus = PropertyTypeAssignment(
        code="LASER_FOCUS",
        data_type="REAL",
        property_label="Laser focus position",
        description="Laser focus position.",
        units="mm",
        section="Laser Parameters",
        mandatory=False,
    )

    laser_ramp_up = PropertyTypeAssignment(
        code="LASER_RAMP_UP",
        data_type="BOOLEAN",
        property_label="Laser ramp-up used",
        description="Whether a power ramp is used when turning on the laser.",
        section="Laser Parameters",
        mandatory=False,
    )

    laser_illumination_power = PropertyTypeAssignment(
        code="LASER_ILLUMINATION_POWER",
        data_type="REAL",
        property_label="Illumination laser power",
        description="Power of the illumination laser.",
        units="W",
        section="Illumination Parameters",
        mandatory=False,
    )

    laser_illumination_spot_size = PropertyTypeAssignment(
        code="LASER_ILLUMINATION_SPOT_SIZE",
        data_type="REAL",
        property_label="Illumination spot diameter",
        description="Diameter of the illuminated spot.",
        units="mm",
        section="Illumination Parameters",
        mandatory=False,
    )

    laser_illumination_spot_angle = PropertyTypeAssignment(
        code="LASER_ILLUMINATION_SPOT_ANGLE",
        data_type="REAL",
        property_label="Illumination angle",
        description="Illumination optics angle relative to the horizontal.",
        units="deg",
        section="Illumination Parameters",
        mandatory=False,
    )

    laser_illumination_filter = PropertyTypeAssignment(
        code="LASER_ILLUMINATION_FILTER",
        data_type="VARCHAR",
        property_label="Optical filters",
        description="Optical filters used in front of the camera.",
        section="Illumination Parameters",
        mandatory=False,
    )

    strain_rate = PropertyTypeAssignment(
        code="STRAIN_RATE",
        data_type="REAL",
        property_label="Strain rate",
        description="Strain rate applied to the specimen.",
        units="percent/s",
        section="Strain Settings",
        mandatory=False,
    )

    strain_max = PropertyTypeAssignment(
        code="STRAIN_MAX",
        data_type="REAL",
        property_label="Maximum strain",
        description="Maximum strain applied to the specimen.",
        units="percent",
        section="Strain Settings",
        mandatory=False,
    )

    strain_direction = PropertyTypeAssignment(
        code="STRAIN_DIRECTION",
        data_type="REAL",
        property_label="Strain direction",
        description="Strain direction relative to the welding direction.",
        units="deg",
        section="Strain Settings",
        mandatory=False,
    )

    strain_starting_point = PropertyTypeAssignment(
        code="STRAIN_STARTING_POINT",
        data_type="REAL",
        property_label="Strain starting point",
        description="Starting point of strain application along the weld.",
        units="mm",
        section="Strain Settings",
        mandatory=False,
    )

    strain_preload = PropertyTypeAssignment(
        code="STRAIN_PRELOAD",
        data_type="REAL",
        property_label="Preload strain",
        description="Strain applied before the main loading.",
        units="percent",
        section="Strain Settings",
        mandatory=False,
    )

    robot_program = PropertyTypeAssignment(
        code="ROBOT_PROGRAM",
        data_type="VARCHAR",
        property_label="Robot program",
        description="Robot control program.",
        section="Control Programs",
        mandatory=False,
    )

    laser_program = PropertyTypeAssignment(
        code="LASER_PROGRAM",
        data_type="VARCHAR",
        property_label="Laser program",
        description="Laser control program.",
        section="Control Programs",
        mandatory=False,
    )


class LaserSource(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.LASER_SOURCE",
        description="Laser beam generator.",
        generated_code_prefix="INS.LASER_SRC",
    )

    laser_type = LaserGeneral.laser_type.model_copy(
        update={"section": "Laser Specifications", "mandatory": False},
    )

    laser_gain_medium = LaserGeneral.laser_gain_medium.model_copy(
        update={"section": "Laser Specifications", "mandatory": False},
    )

    wavelength = PropertyTypeAssignment(
        code="WAVELENGTH",
        data_type="REAL",
        property_label="Wavelength",
        description="Emission wavelength of the laser.",
        units="nm",
        section="Laser Specifications",
        mandatory=False,
    )

    output_power_max = PropertyTypeAssignment(
        code="OUTPUT_POWER_MAX",
        data_type="REAL",
        property_label="Maximum output power",
        description="Maximum continuous-wave optical output power.",
        units="kW",
        section="Laser Specifications",
        mandatory=False,
    )

    output_power_min = PropertyTypeAssignment(
        code="OUTPUT_POWER_MIN",
        data_type="REAL",
        property_label="Minimum output power",
        description="Minimum continuous-wave optical output power.",
        units="kW",
        section="Laser Specifications",
        mandatory=False,
    )

    bpp = PropertyTypeAssignment(
        code="BPP",
        data_type="REAL",
        property_label="Beam parameter product",
        description="Measure of the quality and focusability of the laser beam.",
        units="mm*mrad",
        section="Laser Specifications",
        mandatory=False,
    )


class Pyrometer(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.PYROMETER",
        description="A pyrometer.",
        generated_code_prefix="INS.PYRO",
    )

    pyrometer_type = PropertyTypeAssignment(
        code="PYROMETER_TYPE",
        data_type="VARCHAR",
        property_label="Pyrometer type",
        description="Measuring principle, such as single-color or two-color.",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    temperature_min = PropertyTypeAssignment(
        code="TEMPERATURE_MIN",
        data_type="REAL",
        property_label="Minimum temperature",
        description="Lower limit of the measurable temperature range.",
        units="degC",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    temperature_max = PropertyTypeAssignment(
        code="TEMPERATURE_MAX",
        data_type="REAL",
        property_label="Maximum temperature",
        description="Upper limit of the measurable temperature range.",
        units="degC",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    spectral_range_min = PropertyTypeAssignment(
        code="SPECTRAL_RANGE_MIN",
        data_type="REAL",
        property_label="Minimum spectral range",
        description="Lower wavelength limit used for measurement.",
        units="µm",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    spectral_range_max = PropertyTypeAssignment(
        code="SPECTRAL_RANGE_MAX",
        data_type="REAL",
        property_label="Maximum spectral range",
        description="Upper wavelength limit used for measurement.",
        units="µm",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    response_time = PropertyTypeAssignment(
        code="RESPONSE_TIME",
        data_type="REAL",
        property_label="Response time",
        description="Time required to respond to a temperature change.",
        units="ms",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    emissivity_range_min = PropertyTypeAssignment(
        code="EMISSIVITY_RANGE_MIN",
        data_type="REAL",
        property_label="Minimum emissivity",
        description="Lower limit of the adjustable emissivity range.",
        units="percent",
        section="Pyrometer Specifications",
        mandatory=False,
    )

    emissivity_range_max = PropertyTypeAssignment(
        code="EMISSIVITY_RANGE_MAX",
        data_type="REAL",
        property_label="Maximum emissivity",
        description="Upper limit of the adjustable emissivity range.",
        units="percent",
        section="Pyrometer Specifications",
        mandatory=False,
    )


class LoadCell(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.LOAD_CELL",
        description="An instrument for measuring force.",
        generated_code_prefix="INS.LOAD_CELL",
    )

    sensor_principle = PropertyTypeAssignment(
        code="SENSOR_PRINCIPLE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.SENSOR_PRINCIPLES",
        property_label="Measurement principle",
        description="Physical principle used to measure force.",
        section="Load Cell Specifications",
        mandatory=False,
    )

    nominal_force = PropertyTypeAssignment(
        code="NOMINAL_FORCE",
        data_type="REAL",
        property_label="Nominal force",
        description="Rated force the load cell is designed to measure.",
        units="kN",
        section="Load Cell Specifications",
        mandatory=False,
    )

    force_direction = PropertyTypeAssignment(
        code="FORCE_DIRECTION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.FORCE_DIRECTIONS",
        property_label="Force direction",
        description="Permissible force measurement direction.",
        section="Load Cell Specifications",
        mandatory=False,
    )


class LaserWeldOptic(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.LASER_WELD_OPTIC",
        description="Welding head optic used for laser welding or cutting.",
        generated_code_prefix="INS.LASER_OPTIC",
    )

    collimation_focal_length = PropertyTypeAssignment(
        code="COLLIMATION_FOCAL_LENGTH",
        data_type="REAL",
        property_label="Collimation focal length",
        description="Focal length of the lens that collimates the beam from the fiber.",
        units="mm",
        section="Optical Specifications",
        mandatory=False,
    )

    focus_focal_length = PropertyTypeAssignment(
        code="FOCUS_FOCAL_LENGTH",
        data_type="REAL",
        property_label="Focusing focal length",
        description="Focal length of the lens that focuses the beam onto the workpiece.",
        units="mm",
        section="Optical Specifications",
        mandatory=False,
    )

    magnification_ratio = PropertyTypeAssignment(
        code="MAGNIFICATION_RATIO",
        data_type="REAL",
        property_label="Magnification ratio",
        description="Ratio of focusing to collimation focal length.",
        section="Optical Specifications",
        mandatory=False,
    )

    power_max = PropertyTypeAssignment(
        code="POWER_MAX",
        data_type="REAL",
        property_label="Maximum laser power",
        description="Maximum continuous optical power permitted for the optic.",
        units="kW",
        section="Optical Specifications",
        mandatory=False,
    )

    wavelength_range_min = PropertyTypeAssignment(
        code="WAVELENGTH_RANGE_MIN",
        data_type="REAL",
        property_label="Minimum wavelength",
        description="Lower limit of the wavelength range for which the optic is optimized.",
        units="nm",
        section="Optical Specifications",
        mandatory=False,
    )

    wavelength_range_max = PropertyTypeAssignment(
        code="WAVELENGTH_RANGE_MAX",
        data_type="REAL",
        property_label="Maximum wavelength",
        description="Upper limit of the wavelength range for which the optic is optimized.",
        units="nm",
        section="Optical Specifications",
        mandatory=False,
    )

    protective_window = PropertyTypeAssignment(
        code="PROTECTIVE_WINDOW",
        data_type="BOOLEAN",
        property_label="Protective window",
        description="Whether a protective window is installed.",
        section="Components and Connections",
        mandatory=False,
    )

    protective_window_monitoring = PropertyTypeAssignment(
        code="PROTECTIVE_WINDOW_MONITORING",
        data_type="BOOLEAN",
        property_label="Protective window monitoring",
        description="Whether protective window monitoring is available.",
        section="Components and Connections",
        mandatory=False,
    )

    crossjet = PropertyTypeAssignment(
        code="CROSSJET",
        data_type="BOOLEAN",
        property_label="Crossjet",
        description="Whether a pneumatic crossjet is installed.",
        section="Components and Connections",
        mandatory=False,
    )

    camera_mount = PropertyTypeAssignment(
        code="CAMERA_MOUNT",
        data_type="VARCHAR",
        property_label="Camera mount",
        description="Type of camera connection, such as C-mount.",
        section="Components and Connections",
        mandatory=False,
    )

    fiber_connector_type = PropertyTypeAssignment(
        code="FIBER_CONNECTOR_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.FIBER_CONNECTOR_TYPES",
        property_label="Fiber connector type",
        description="Type of laser fiber connector.",
        section="Components and Connections",
        mandatory=False,
    )


class LaserFiber(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.LASER_FIBER",
        description="Fiber for transporting a laser beam.",
        generated_code_prefix="INS.LASER_FIBER",
    )

    fiber_diameter = PropertyTypeAssignment(
        code="FIBER_DIAMETER",
        data_type="REAL",
        property_label="Fiber diameter",
        description="Core diameter of the laser fiber.",
        units="µm",
        section="Fiber Specifications",
        mandatory=False,
    )

    fiber_type = PropertyTypeAssignment(
        code="FIBER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.FIBER_TYPES",
        property_label="Fiber type",
        description="Type of laser fiber.",
        section="Fiber Specifications",
        mandatory=False,
    )

    connector_1 = PropertyTypeAssignment(
        code="CONNECTOR_1",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.FIBER_CONNECTOR_TYPES",
        property_label="Input connector",
        description="Type of the input connector.",
        section="Connections",
        mandatory=False,
    )

    connector_2 = PropertyTypeAssignment(
        code="CONNECTOR_2",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="WELDING.FIBER_CONNECTOR_TYPES",
        property_label="Output connector",
        description="Type of the output connector.",
        section="Connections",
        mandatory=False,
    )

    numerical_aperture = PropertyTypeAssignment(
        code="NUMERICAL_APERTURE",
        data_type="REAL",
        property_label="Numerical aperture",
        description="Measure of the fiber's acceptance angle.",
        section="Fiber Specifications",
        mandatory=False,
    )

    attenuation = PropertyTypeAssignment(
        code="ATTENUATION",
        data_type="REAL",
        property_label="Attenuation",
        description="Optical power loss per unit length, in dB/km.",
        section="Fiber Specifications",
        mandatory=False,
    )

    material = Named.material.model_copy(
        update={"section": "Fiber Specifications", "mandatory": False},
    )

    length = PropertyTypeAssignment(
        code="LENGTH",
        data_type="REAL",
        property_label="Fiber length",
        description="Length of the laser fiber.",
        units="m",
        section="Fiber Specifications",
        mandatory=False,
    )


class HydraulicTable(Instrument):
    defs = ObjectTypeDef(
        code="INSTRUMENT.HYDRAULIC_TABLE",
        description="Sample holder with hydraulic setup for strain application.",
        generated_code_prefix="INS.HYDR_TBL",
    )
