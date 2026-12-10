# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Instrument*
# ├── Camera
# ├── Centrifuge
# ├── Ellipsometer
# ├── ChromatographySystem
# │   ├── LCSystem
# │   └── GCSystem
# ├── MassSpectrometer
# ├── Laser
# ├── LaserLineScanner
# ├── Nanovoltmeter
# ├── MechanicalTestingInstrument
# ├── LoadFrame
# └── SpectrometerOptical
#
# END AUTO-GENERATED CLASS HIERARCHY


from bam_masterdata.datamodel.v1.entities import Instrument
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment

# v0 fields not redefined here:
# - Fields inherited from Entity/Device/Instrument (e.g. alias, firmware version, last system
#   check, calibration details, control interface, inventory and organization fields, safety
#   inspection and compatible components) are linked to their v0 codes in base_objects.py and
#   entities.py.
# - BAM_HOUSE, BAM_FLOOR, BAM_ROOM, BAM_LOCATION, BAM_LOCATION_COMPLETE map to LOCATION.
# - NOTES, $XMLCOMMENTS and $ANNOTATIONS_STATE are not migrated to v1 (OPEN, as for
#   the other v1 types).
# - HPC (v0 HPC) is defined as HPC(Device) in PR #435, not here.
#
# Naming rules (PR #494 review): no instrument prefixes when the meaning is generic, MIN_/MAX_
# at the start, N_ instead of NUMBER_OF_, and the unit written out in full as a code suffix
# matching units=.


class Camera(Instrument):
    defs = ObjectTypeDef(
        code="CAMERA",
        description="A Camera is an instrument that records still images or video.",
        generated_code_prefix="CAM",
        prev_versions=["INSTRUMENT.CAMERA:v0"],
    )

    # Image sensor properties stay on Camera for now; an ImageSensor(Sensor) type may be
    # introduced later if needed (see review discussion in PR #494).

    image_sensor_name = PropertyTypeAssignment(
        code="IMAGE_SENSOR_NAME",
        data_type="VARCHAR",
        property_label="Image sensor",
        description="Name of the image sensor model",
        mandatory=False,
        section="Camera Specifications",
        prev_versions=["IMAGE_SENSOR_NAME:v0"],
    )

    # TODO: clarify what this property means in the main instance and v0
    image_sensor_size = PropertyTypeAssignment(
        code="IMAGE_SENSOR_SIZE",
        data_type="VARCHAR",
        property_label="Sensor size",
        description="Size of the image sensor",
        mandatory=False,
        section="Camera Specifications",
        prev_versions=["IMAGE_SENSOR_SIZE:v0"],
    )

    image_sensor_resolution_horizontal_pixels = PropertyTypeAssignment(
        code="IMAGE_SENSOR_RESOLUTION_HORIZONTAL_PIXELS",
        data_type="INTEGER",
        property_label="Horizontal sensor resolution",
        units="pixels",
        description="Horizontal camera resolution in pixel",
        mandatory=True,
        section="Camera Specifications",
        prev_versions=["IMAGE_SENSOR_RESOLUTION_HORIZONTAL:v0"],
    )

    image_sensor_resolution_vertical_pixels = PropertyTypeAssignment(
        code="IMAGE_SENSOR_RESOLUTION_VERTICAL_PIXELS",
        data_type="INTEGER",
        property_label="Vertical sensor resolution",
        units="pixels",
        description="Vertical resolution of the image sensor.",
        mandatory=True,
        section="Camera Specifications",
        prev_versions=["IMAGE_SENSOR_RESOLUTION_VERTICAL:v0"],
    )

    image_sensor_frame_rate = PropertyTypeAssignment(
        code="IMAGE_SENSOR_FRAME_RATE",
        data_type="REAL",
        property_label="Frame rate (at maximum resolution)",
        description="Maximum frame rate of the image sensor at maximum resolution, in frames per second.",
        mandatory=False,
        section="Camera Specifications",
        prev_versions=["IMAGE_SENSOR_FRAMERATE:v0"],
    )

    lens_mount_type = PropertyTypeAssignment(
        code="LENS_MOUNT_TYPE",
        data_type="VARCHAR",
        property_label="Lens mount",
        description="The lens mount of a camera or lens",
        mandatory=False,
        section="Camera Specifications",
        prev_versions=["LENS_MOUNT_TYPE:v0"],
    )


class Centrifuge(Instrument):
    defs = ObjectTypeDef(
        code="CENTRIFUGE",
        description="A Centrifuge is an instrument that separates components of a sample by spinning it at high speed.",
        generated_code_prefix="CENTRIF",
        prev_versions=["INSTRUMENT.CENTRIFUGE:v0"],
    )

    max_rotational_speed_revolutions_per_minute = PropertyTypeAssignment(
        code="MAX_ROTATIONAL_SPEED_REVOLUTIONS_PER_MINUTE",
        data_type="INTEGER",
        property_label="Maximum rotational speed (depending on rotor)",
        units="revolutions_per_minute",
        description="Maximum rotational speed of the centrifuge, depending on the rotor.",
        mandatory=False,
        section="Centrifuge Specifications",
        prev_versions=["CENTRIFUGE.MAXIMUM_SPEED_RPM:v0"],
    )

    max_relative_centrifugal_force_standard_gravity = PropertyTypeAssignment(
        code="MAX_RELATIVE_CENTRIFUGAL_FORCE_STANDARD_GRAVITY",
        data_type="INTEGER",
        property_label="Maximum relative centrifugal force (depending on rotor)",
        units="standard_gravity",
        description="Maximum relative centrifugal force (RCF) as a multiple of standard gravity (g), depending on the rotor.",
        mandatory=False,
        section="Centrifuge Specifications",
        prev_versions=["CENTRIFUGE.MAXIMUM_SPEED_RCF:v0"],
    )

    is_temperature_controlled = PropertyTypeAssignment(
        code="IS_TEMPERATURE_CONTROLLED",
        data_type="BOOLEAN",
        property_label="Temperature can be set",
        description="Whether the temperature of the centrifuge can be set.",
        mandatory=False,
        section="Centrifuge Specifications",
        prev_versions=["CENTRIFUGE.IS_TEMPERATURE_CONTROLLED:v0"],
    )

    min_temperature_celsius = PropertyTypeAssignment(
        code="MIN_TEMPERATURE_CELSIUS",
        data_type="INTEGER",
        property_label="Minimum temperature",
        units="celsius",
        description="Minimum temperature that can be set.",
        mandatory=False,
        section="Centrifuge Specifications",
        prev_versions=["CENTRIFUGE.MINIMUM_TEMPERATURE:v0"],
    )

    max_temperature_celsius = PropertyTypeAssignment(
        code="MAX_TEMPERATURE_CELSIUS",
        data_type="INTEGER",
        property_label="Maximum temperature",
        units="celsius",
        description="Maximum temperature that can be set.",
        mandatory=False,
        section="Centrifuge Specifications",
        prev_versions=["CENTRIFUGE.MAXIMUM_TEMPERATURE:v0"],
    )


class Ellipsometer(Instrument):
    defs = ObjectTypeDef(
        code="ELLIPSOMETER",
        description="An Ellipsometer is an instrument that measures the change in polarization of light reflected from or transmitted through a sample.",
        generated_code_prefix="ELLIPS",
        prev_versions=["INSTRUMENT.ELLIPSOMETER:v0"],
    )

    ellipsometric_configuration = PropertyTypeAssignment(
        code="ELLIPSOMETRIC_CONFIGURATION",
        data_type="VARCHAR",
        property_label="Available ellipsometric configuration",
        description="Ellipsometric configuration supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLIPSOMETRIC_CONFIGURATION:v0"],
    )

    ellipsometric_arrangement = PropertyTypeAssignment(
        code="ELLIPSOMETRIC_ARRANGEMENT",
        data_type="VARCHAR",
        property_label="Available ellipsometric arrangement",
        description="Ellipsometric arrangement supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLIPSOMETRIC_ARRANGEMENT:v0"],
    )

    # The unit of the spectral range is stored in SPECTRAL_RANGE_UNITS, so these codes have no unit suffix.
    min_spectral_range = PropertyTypeAssignment(
        code="MIN_SPECTRAL_RANGE",
        data_type="REAL",
        property_label="Minimum spectral range",
        description="Lowest spectral value supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_SPECTRAL_RANGE_LOWER:v0"],
    )

    max_spectral_range = PropertyTypeAssignment(
        code="MAX_SPECTRAL_RANGE",
        data_type="REAL",
        property_label="Maximum spectral range",
        description="Highest spectral value supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_SPECTRAL_RANGE_UPPER:v0"],
    )

    spectral_range_units = PropertyTypeAssignment(
        code="SPECTRAL_RANGE_UNITS",
        data_type="VARCHAR",
        property_label="Spectral range units",
        description="Spectral range units (eV, nm, cm-1, meV...)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_SPECTRAL_RANGE_UNITS:v0"],
    )

    min_angle_of_incidence_degrees = PropertyTypeAssignment(
        code="MIN_ANGLE_OF_INCIDENCE_DEGREES",
        data_type="REAL",
        property_label="Minimum angle of incidence",
        units="degree",
        description="Lowest angle of incidence (AOI) supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_AOI_RANGE_LOWER:v0"],
    )

    max_angle_of_incidence_degrees = PropertyTypeAssignment(
        code="MAX_ANGLE_OF_INCIDENCE_DEGREES",
        data_type="REAL",
        property_label="Maximum angle of incidence",
        units="degree",
        description="Highest angle of incidence (AOI) supported by the instrument",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_AOI_RANGE_UPPER:v0"],
    )

    auto_alignment_option = PropertyTypeAssignment(
        code="AUTO_ALIGNMENT_OPTION",
        data_type="BOOLEAN",
        property_label="Auto alignment option",
        description="Automatic sample align option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_AUTO_ALIGN_OPTION:v0"],
    )

    azimuth_angle_option = PropertyTypeAssignment(
        code="AZIMUTH_ANGLE_OPTION",
        data_type="BOOLEAN",
        property_label="Variable azimuth angle",
        description="Azimuth angle variable?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_AZIMUTH_ANGLE_OPTION:v0"],
    )

    light_sources = PropertyTypeAssignment(
        code="LIGHT_SOURCES",
        data_type="VARCHAR",
        property_label="Light sources",
        description="Light sources",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_LIGHT_SOURCES:v0"],
    )

    focusing_option = PropertyTypeAssignment(
        code="FOCUSING_OPTION",
        data_type="BOOLEAN",
        property_label="Focusing option",
        description="Focusing option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_FOCUSING_OPTION:v0"],
    )

    temperature_control_option = PropertyTypeAssignment(
        code="TEMPERATURE_CONTROL_OPTION",
        data_type="BOOLEAN",
        property_label="Temperature control option",
        description="Temperature control option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_TEMPERATURE_CONTROL_OPTION:v0"],
    )

    liquid_cell_option = PropertyTypeAssignment(
        code="LIQUID_CELL_OPTION",
        data_type="BOOLEAN",
        property_label="Liquid cell option",
        description="Liquid cell option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_LIQUID_CELL_OPTION:v0"],
    )

    other_accessories = PropertyTypeAssignment(
        code="OTHER_ACCESSORIES",
        data_type="MULTILINE_VARCHAR",
        property_label="Other accessories",
        description="List of other accessory devices (e.g., gas cell, electrochemistry, adsorption, etc.)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_OTHER_ACCESSORY:v0"],
    )

    mapping_option = PropertyTypeAssignment(
        code="MAPPING_OPTION",
        data_type="BOOLEAN",
        property_label="Mapping option",
        description="Mapping option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_MAPPING_OPTION:v0"],
    )

    mapping_range = PropertyTypeAssignment(
        code="MAPPING_RANGE",
        data_type="VARCHAR",
        property_label="Mapping range (X x Y, in cm)",
        description="Mapping range (e.g., 20 cm x 20 cm)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_MAPPING_RANGE:v0"],
    )

    imaging_option = PropertyTypeAssignment(
        code="IMAGING_OPTION",
        data_type="BOOLEAN",
        property_label="Imaging option",
        description="Imaging option present?",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_IMAGING_OPTION:v0"],
    )

    imaging_lenses = PropertyTypeAssignment(
        code="IMAGING_LENSES",
        data_type="MULTILINE_VARCHAR",
        property_label="Imaging focusing lenses",
        description="Imaging ellipsometer lenses (Nikon 2.5x, Nikon 5x, Nikon 10x, Nikon 20x, Nikon 50x, etc.)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_IMAGING_ELLI_LENSES:v0"],
    )

    imaging_cameras = PropertyTypeAssignment(
        code="IMAGING_CAMERAS",
        data_type="MULTILINE_VARCHAR",
        property_label="Imaging cameras",
        description="Cameras installed or available on the imaging ellipsometer, e.g. VIS, NIR, UV",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_IMAGING_CAMERAS:v0"],
    )

    imaging_camera_resolution_x_pixels = PropertyTypeAssignment(
        code="IMAGING_CAMERA_RESOLUTION_X_PIXELS",
        data_type="INTEGER",
        property_label="Imaging camera resolution X",
        units="pixels",
        description="Native or available camera resolution in X direction (e.g., 1024)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_IMAGING_CAMERA_X:v0"],
    )

    imaging_camera_resolution_y_pixels = PropertyTypeAssignment(
        code="IMAGING_CAMERA_RESOLUTION_Y_PIXELS",
        data_type="INTEGER",
        property_label="Imaging camera resolution Y",
        units="pixels",
        description="Native or available camera resolution in Y direction (e.g., 1024)",
        mandatory=False,
        section="Ellipsometer Specifications",
        prev_versions=["ELLI_IMAGING_CAMERA_Y:v0"],
    )


class ChromatographySystem(Instrument):
    defs = ObjectTypeDef(
        code="CHROMATOGRAPHY_SYSTEM",
        description="A ChromatographySystem is an instrument that separates the components of a mixture by chromatography and detects them.",
        generated_code_prefix="CHROM_SYS",
    )

    detector_type = PropertyTypeAssignment(
        code="DETECTOR_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DETECTOR_TYPE",
        property_label="Detector",
        description="Detector Type",
        mandatory=False,
        section="Chromatography Specifications",
        prev_versions=["DETECTOR_TYPE:v0"],
    )

    detector_type_secondary = PropertyTypeAssignment(
        code="DETECTOR_TYPE_SECONDARY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DETECTOR_TYPE",
        property_label="Secondary detector",
        description="Secondary detector of the system.",
        mandatory=False,
        section="Chromatography Specifications",
        prev_versions=["DETECTOR_TYPE_SECONDARY:v0"],
    )


class LCSystem(ChromatographySystem):
    defs = ObjectTypeDef(
        code="LC_SYSTEM",
        description="An LCSystem is a chromatography system that uses a liquid mobile phase (liquid chromatography).",
        generated_code_prefix="LC_SYS",
        prev_versions=["INSTRUMENT.LC_SYSTEM:v0"],
    )


class GCSystem(ChromatographySystem):
    defs = ObjectTypeDef(
        code="GC_SYSTEM",
        description="A GCSystem is a chromatography system that uses a gaseous mobile phase (gas chromatography).",
        generated_code_prefix="GC_SYS",
        prev_versions=["INSTRUMENT.GC_SYSTEM:v0"],
    )


class MassSpectrometer(Instrument):
    defs = ObjectTypeDef(
        code="MASS_SPECTROMETER",
        description="A MassSpectrometer is an instrument that measures the mass-to-charge ratio of ions.",
        generated_code_prefix="MASS_SPEC",
        prev_versions=["INSTRUMENT.MASS_SPEC:v0"],
    )

    mass_spectrometer_type = PropertyTypeAssignment(
        code="MASS_SPECTROMETER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MASS_SPEC_TYPE",
        property_label="Mass spectrometer type",
        description="Mass Spectrometer Type",
        mandatory=False,
        section="Mass Spectrometer Specifications",
        prev_versions=["MASS_SPEC_TYPE:v0"],
    )

    ionization_type = PropertyTypeAssignment(
        code="IONIZATION_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="IONIZATION_TYPE",
        property_label="Ion source",
        description="Ionization Type",
        mandatory=False,
        section="Mass Spectrometer Specifications",
        prev_versions=["IONIZATION_TYPE:v0"],
    )

    chromatography_type = PropertyTypeAssignment(
        code="CHROMATOGRAPHY_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CHROMATOGRAPHY_TYPE",
        property_label="Chromatography",
        description="Separator Type",
        mandatory=False,
        section="Mass Spectrometer Specifications",
        prev_versions=["CHROMATOGRAPHY_TYPE:v0"],
    )

    detector_type = PropertyTypeAssignment(
        code="DETECTOR_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DETECTOR_TYPE",
        property_label="Detector",
        description="Detector Type",
        mandatory=False,
        section="Mass Spectrometer Specifications",
        prev_versions=["DETECTOR_TYPE:v0"],
    )


class Laser(Instrument):
    defs = ObjectTypeDef(
        code="LASER",
        description="A Laser is an instrument that emits coherent light for processing, measurement, or excitation.",
        generated_code_prefix="LASER",
        prev_versions=["INSTRUMENT.LASER_GENERAL:v0"],
    )

    nominal_pulse_energy_millijoule = PropertyTypeAssignment(
        code="NOMINAL_PULSE_ENERGY_MILLIJOULE",
        data_type="REAL",
        property_label="Nominal pulse energy",
        units="millijoule",
        description="Nominal pulse energy of the laser.",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_PULSE_ENERGY_NORMAL_IN_MJ:v0"],
    )

    beam_diameter_millimeter = PropertyTypeAssignment(
        code="BEAM_DIAMETER_MILLIMETER",
        data_type="REAL",
        property_label="Beam diameter",
        units="millimeter",
        description="Output laser beam diameter in mm",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_BEAM_DIAMETER_IN_MM:v0"],
    )

    # XML list, so no units= is possible; the values are in nanometers.
    operating_wavelengths_nanometer = PropertyTypeAssignment(
        code="OPERATING_WAVELENGTHS_NANOMETER",
        data_type="XML",
        property_label="Operating wavelength(s)",
        description="Operating wavelength(s) of the laser, in nm.",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_WAVELENGTH_IN_NM:v0"],
    )

    repetition_rate_hertz = PropertyTypeAssignment(
        code="REPETITION_RATE_HERTZ",
        data_type="REAL",
        property_label="Repetition rate",
        units="hertz",
        description="Maximum repetition rate (-1 for CW) in Hz",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_REPETITION_RATE_IN_HZ:v0"],
    )

    beam_quality_factor_m2 = PropertyTypeAssignment(
        code="BEAM_QUALITY_FACTOR_M2",
        data_type="REAL",
        property_label="Beam quality factor (M²)",
        description="M² (parameter which relates the beam divergence of a laser beam to the minimum focussed spot size that can be achieved)",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_M2:v0"],
    )

    laser_type = PropertyTypeAssignment(
        code="LASER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LASER_TYPE",
        property_label="Laser type",
        description="Type of the laser",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_TYPE:v0"],
    )


class LaserLineScanner(Instrument):
    defs = ObjectTypeDef(
        code="LASER_LINE_SCANNER",
        description="A LaserLineScanner is an instrument that measures 2D profiles along a projected laser line.",
        generated_code_prefix="LASER_LS",
        prev_versions=["INSTRUMENT.LASER_LINE_SCANNER:v0"],
    )

    min_distance_z_millimeter = PropertyTypeAssignment(
        code="MIN_DISTANCE_Z_MILLIMETER",
        data_type="REAL",
        property_label="Minimum z distance",
        units="millimeter",
        description="Minimal measuring distance in z-Direction",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["INSTRUMENT.LASER_SCANNER.Z_MIN:v0"],
    )

    max_distance_z_millimeter = PropertyTypeAssignment(
        code="MAX_DISTANCE_Z_MILLIMETER",
        data_type="REAL",
        property_label="Maximum z distance",
        units="millimeter",
        description="Maximum measuring distance in z-Direction",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["INSTRUMENT.LASER_SCANNER.Z_MAX:v0"],
    )

    min_measuring_range_x_millimeter = PropertyTypeAssignment(
        code="MIN_MEASURING_RANGE_X_MILLIMETER",
        data_type="REAL",
        property_label="Minimum x measuring range",
        units="millimeter",
        description="Minimal measuring distance in z-Direction",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["INSTRUMENT.LASER_SCANNER.X_MIN:v0"],
    )

    max_measuring_range_x_millimeter = PropertyTypeAssignment(
        code="MAX_MEASURING_RANGE_X_MILLIMETER",
        data_type="REAL",
        property_label="Maximum x measuring range",
        units="millimeter",
        description="Maximum measuring distance in z-Direction",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["INSTRUMENT.LASER_SCANNER.X_MAX:v0"],
    )

    max_line_resolution_pixels = PropertyTypeAssignment(
        code="MAX_LINE_RESOLUTION_PIXELS",
        data_type="INTEGER",
        property_label="Maximum line resolution",
        units="pixels",
        description="Maximum resolution per laser line",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["INSTRUMENT.LASER_SCANNER.LINE_RESOLUTION:v0"],
    )

    # TODO: clarify relation with operating_wavelengths_nanometer (Laser)
    laser_wavelength = PropertyTypeAssignment(
        code="LASER_WAVELENGTH",
        data_type="VARCHAR",
        property_label="Laser wavelength (nm)",
        description="Wavelength of emitted laser light",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["LASER_WAVELENGTH:v0"],
    )

    laser_class = PropertyTypeAssignment(
        code="LASER_CLASS",
        data_type="VARCHAR",
        property_label="Laser class",
        description="Laser class rating according to DIN EN 60825-1",
        mandatory=False,
        section="Laser Line Scanner Specifications",
        prev_versions=["LASER_CLASS:v0"],
    )


class Nanovoltmeter(Instrument):
    defs = ObjectTypeDef(
        code="NANOVOLTMETER",
        description="A Nanovoltmeter is an instrument that measures very small voltages with nanovolt resolution.",
        generated_code_prefix="NANOVOLT",
        prev_versions=["INSTRUMENT.NANOVOLTMETER:v0"],
    )

    n_channels = PropertyTypeAssignment(
        code="N_CHANNELS",
        data_type="INTEGER",
        property_label="Number of channels",
        description="Number of Channels",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["NUMBER_OF_CHANNELS:v0"],
    )

    min_range_volt = PropertyTypeAssignment(
        code="MIN_RANGE_VOLT",
        data_type="REAL",
        property_label="Minimum range",
        units="volt",
        description="Minimum Range",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["MINRANGE:v0"],
    )

    min_range_resolution_nanovolt = PropertyTypeAssignment(
        code="MIN_RANGE_RESOLUTION_NANOVOLT",
        data_type="REAL",
        property_label="Resolution at minimum range",
        units="nanovolt",
        description="Resolution at minimum Range",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["MINRANGE_RESOLUTION:v0"],
    )

    max_range_volt = PropertyTypeAssignment(
        code="MAX_RANGE_VOLT",
        data_type="REAL",
        property_label="Maximum range",
        units="volt",
        description="Maximum Range",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["MAXRANGE:v0"],
    )

    max_range_resolution_nanovolt = PropertyTypeAssignment(
        code="MAX_RANGE_RESOLUTION_NANOVOLT",
        data_type="REAL",
        property_label="Resolution at maximum range",
        units="nanovolt",
        description="Resolution at maximum Range",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["MAXRANGE_RESOLUTION:v0"],
    )

    n_analog_outputs = PropertyTypeAssignment(
        code="N_ANALOG_OUTPUTS",
        data_type="INTEGER",
        property_label="Number of analog outputs",
        description="Number of Analog Outputs",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["NUMBER_OF_ANALOG_OUTPUTS:v0"],
    )

    min_analog_output_voltage_volt = PropertyTypeAssignment(
        code="MIN_ANALOG_OUTPUT_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Minimum analog output voltage",
        units="volt",
        description="Analog Output Minimum Voltage",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MIN:v0"],
    )

    max_analog_output_voltage_volt = PropertyTypeAssignment(
        code="MAX_ANALOG_OUTPUT_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Maximum analog output voltage",
        units="volt",
        description="Analog Output Maximum Voltage",
        mandatory=False,
        section="Nanovoltmeter Specifications",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MAX:v0"],
    )


class MechanicalTestingInstrument(Instrument):
    defs = ObjectTypeDef(
        code="MECHANICAL_TESTING_INSTRUMENT",
        description="A MechanicalTestingInstrument is an instrument that performs mechanical tests on specimens or components.",
        generated_code_prefix="MECH_TEST_INST",
        prev_versions=["TESTING_MACHINE:v0"],
    )

    drive_type = PropertyTypeAssignment(
        code="DRIVE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TESTING_MACHINE_DRIVE_TYPE",
        property_label="Drive type",
        description="Drive Type",
        mandatory=True,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["TESTING_MACHINE_DRIVE_TYPE:v0"],
    )

    load_type = PropertyTypeAssignment(
        code="LOAD_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TESTING_MACHINE_LOAD_TYPE",
        property_label="Load type",
        description="Load type",
        mandatory=True,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["TESTING_MACHINE_LOAD_TYPE:v0"],
    )

    # MAX_LOAD_STATIC_PRIMARY:v0 was one field in kN or kN*m depending on LOAD_TYPE. It is split into a force and a torque
    # field; migration fills the one matching LOAD_TYPE.
    max_static_force_primary_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_PRIMARY_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force (primary)",
        units="kilonewton",
        description="Maximum static force of the primary axis (tension/compression machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_STATIC_PRIMARY:v0"],
    )

    max_static_torque_primary_kilonewton_meter = PropertyTypeAssignment(
        code="MAX_STATIC_TORQUE_PRIMARY_KILONEWTON_METER",
        data_type="REAL",
        property_label="Maximum static torque (primary)",
        units="kilonewton*meter",
        description="Maximum static torque of the primary axis (torsion machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_STATIC_PRIMARY:v0"],
    )

    # MAX_LOAD_STATIC_SECONDARY:v0 was one field in kN or kN*m depending on LOAD_TYPE. It is split into a force and a torque
    # field; migration fills the one matching LOAD_TYPE.
    max_static_force_secondary_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_SECONDARY_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force (secondary)",
        units="kilonewton",
        description="Maximum static force of the secondary axis (tension/compression machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_STATIC_SECONDARY:v0"],
    )

    max_static_torque_secondary_kilonewton_meter = PropertyTypeAssignment(
        code="MAX_STATIC_TORQUE_SECONDARY_KILONEWTON_METER",
        data_type="REAL",
        property_label="Maximum static torque (secondary)",
        units="kilonewton*meter",
        description="Maximum static torque of the secondary axis (torsion machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_STATIC_SECONDARY:v0"],
    )

    # MAX_LOAD_DYNAMIC_PRIMARY:v0 was one field in kN or kN*m depending on LOAD_TYPE. It is split into a force and a torque
    # field; migration fills the one matching LOAD_TYPE.
    max_dynamic_force_primary_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_PRIMARY_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force (primary)",
        units="kilonewton",
        description="Maximum dynamic force of the primary axis (tension/compression machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_DYNAMIC_PRIMARY:v0"],
    )

    max_dynamic_torque_primary_kilonewton_meter = PropertyTypeAssignment(
        code="MAX_DYNAMIC_TORQUE_PRIMARY_KILONEWTON_METER",
        data_type="REAL",
        property_label="Maximum dynamic torque (primary)",
        units="kilonewton*meter",
        description="Maximum dynamic torque of the primary axis (torsion machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_DYNAMIC_PRIMARY:v0"],
    )

    # MAX_LOAD_DYNAMIC_SECONDARY:v0 was one field in kN or kN*m depending on LOAD_TYPE. It is split into a force and a torque
    # field; migration fills the one matching LOAD_TYPE.
    max_dynamic_force_secondary_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_SECONDARY_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force (secondary)",
        units="kilonewton",
        description="Maximum dynamic force of the secondary axis (tension/compression machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_DYNAMIC_SECONDARY:v0"],
    )

    max_dynamic_torque_secondary_kilonewton_meter = PropertyTypeAssignment(
        code="MAX_DYNAMIC_TORQUE_SECONDARY_KILONEWTON_METER",
        data_type="REAL",
        property_label="Maximum dynamic torque (secondary)",
        units="kilonewton*meter",
        description="Maximum dynamic torque of the secondary axis (torsion machines).",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_LOAD_DYNAMIC_SECONDARY:v0"],
    )

    max_stroke_millimeter = PropertyTypeAssignment(
        code="MAX_STROKE_MILLIMETER",
        data_type="REAL",
        property_label="Maximum stroke",
        units="millimeter",
        description="Maximum Stroke",
        mandatory=False,
        section="Mechanical Testing Instrument Specifications",
        prev_versions=["MAX_STROKE:v0"],
    )


class LoadFrame(Instrument):
    defs = ObjectTypeDef(
        code="LOAD_FRAME",
        description="A LoadFrame is an instrument that forms the load-bearing frame of a testing machine.",
        generated_code_prefix="LOAD_FRAME",
        prev_versions=["INSTRUMENT.LOAD_FRAME:v0"],
    )

    load_frame_type = PropertyTypeAssignment(
        code="LOAD_FRAME_TYPE",
        data_type="VARCHAR",
        property_label="Load frame type code (as specified by manufacturer)",
        description="Load Frame Type Code as specified by Manufacturer",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["LOAD_FRAME_TYPE:v0"],
    )

    max_static_force_kilonewton = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum static force",
        units="kilonewton",
        description="Maximum Static Force in kN",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["MAX_STATIC_FORCE:v0"],
    )

    max_dynamic_force_kilonewton = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE_KILONEWTON",
        data_type="REAL",
        property_label="Maximum dynamic force",
        units="kilonewton",
        description="Maximum Dynamic Force in kN",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["MAX_DYNAMIC_FORCE:v0"],
    )

    load_frame_orientation = PropertyTypeAssignment(
        code="LOAD_FRAME_ORIENTATION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LOAD_FRAME_ORIENTATION",
        property_label="Load frame orientation",
        description="Load Frame Orientation",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["LOAD_FRAME_ORIENTATION:v0"],
    )

    max_space_vertical_millimeter = PropertyTypeAssignment(
        code="MAX_SPACE_VERTICAL_MILLIMETER",
        data_type="REAL",
        property_label="Maximum vertical space for specimens and grips",
        units="millimeter",
        description="Maximum vertical space for Specimens and Grips",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["MAX_SPACE_VERT:v0"],
    )

    max_space_horizontal_millimeter = PropertyTypeAssignment(
        code="MAX_SPACE_HORIZONTAL_MILLIMETER",
        data_type="REAL",
        property_label="Maximum horizontal space between columns",
        units="millimeter",
        description="Maximum horizontal space between Columns",
        mandatory=False,
        section="Load Frame Specifications",
        prev_versions=["MAX_SPACE_HOR:v0"],
    )


class SpectrometerOptical(Instrument):
    defs = ObjectTypeDef(
        code="SPECTROMETER_OPTICAL",
        description="A SpectrometerOptical is an instrument that measures the spectrum of light.",
        generated_code_prefix="SPEC_OPT",
        prev_versions=["INSTRUMENT.SPECTROMETER_OPTICAL:v0"],
    )

    min_detection_range_nanometer = PropertyTypeAssignment(
        code="MIN_DETECTION_RANGE_NANOMETER",
        data_type="REAL",
        property_label="Minimum detection range",
        units="nanometer",
        description="Minimal detectable wavelength",
        mandatory=False,
        section="Optical Spectrometer Specifications",
        prev_versions=["DETECTION_RANGE_MIN_IN_NM:v0"],
    )

    max_detection_range_nanometer = PropertyTypeAssignment(
        code="MAX_DETECTION_RANGE_NANOMETER",
        data_type="REAL",
        property_label="Maximum detection range",
        units="nanometer",
        description="Maximal detectable wavelength",
        mandatory=False,
        section="Optical Spectrometer Specifications",
        prev_versions=["DETECTION_RANGE_MAX_IN_NM:v0"],
    )

    spectrometer_type = PropertyTypeAssignment(
        code="SPECTROMETER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OPTICAL_SPECTROMETER_TYPE",
        property_label="Spectrometer type",
        description="Type of spectrometer",
        mandatory=False,
        section="Optical Spectrometer Specifications",
        prev_versions=["SPECTROMETER_TYPE:v0"],
    )
