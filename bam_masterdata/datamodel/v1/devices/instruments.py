# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Instrument*
# ├── Camera
# ├── Centrifuge
# ├── Laser
# ├── LaserLineScanner
# ├── Ellipsometer
# ├── ChromatographySystem
# │   ├── LCSystem
# │   └── GCSystem
# ├── MassSpectrometer
# ├── HPC
# ├── Nanovoltmeter
# ├── TestingMachine
# ├── LoadFrame
# └── SpectrometerOptical
#
# END AUTO-GENERATED CLASS HIERARCHY


from bam_masterdata.datamodel.v1.entities import Instrument
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment

# v0 fields not redefined here:
# - Fields inherited from Device/Instrument (e.g. firmware version, last system check,
#   calibration details, command interfaces, inventory and BAM fields) are linked to their
#   v0 codes in entities.py.
# - BAM_HOUSE, BAM_FLOOR, BAM_ROOM, BAM_LOCATION, BAM_LOCATION_COMPLETE map to LOCATION.
# - NOTES, $XMLCOMMENTS and $ANNOTATIONS_STATE are not migrated to v1 (OPEN, as for
#   the other v1 types).


class Camera(Instrument):
    defs = ObjectTypeDef(
        code="CAMERA",
        description="A Camera is an instrument that records still images or video.",
        generated_code_prefix="CAM",
        prev_versions=["INSTRUMENT.CAMERA:v0"],
    )

    image_sensor_name = PropertyTypeAssignment(
        code="IMAGE_SENSOR_NAME",
        data_type="VARCHAR",
        property_label="Sensor",
        description="Name of the image sensor model",
        mandatory=False,
        section="Camera Information",
        prev_versions=["IMAGE_SENSOR_NAME:v0"],
    )

    image_sensor_size = PropertyTypeAssignment(
        code="IMAGE_SENSOR_SIZE",
        data_type="VARCHAR",
        property_label="Sensor size",
        description="Size of the image sensor",
        mandatory=False,
        section="Camera Information",
        prev_versions=["IMAGE_SENSOR_SIZE:v0"],
    )

    image_sensor_resolution_horizontal = PropertyTypeAssignment(
        code="IMAGE_SENSOR_RESOLUTION_HORIZONTAL",
        data_type="INTEGER",
        property_label="Horizontal sensor resolution",
        units="pixels",
        description="Horizontal camera resolution in pixel",
        mandatory=True,
        section="Camera Information",
        prev_versions=["IMAGE_SENSOR_RESOLUTION_HORIZONTAL:v0"],
    )

    image_sensor_resolution_vertical = PropertyTypeAssignment(
        code="IMAGE_SENSOR_RESOLUTION_VERTICAL",
        data_type="INTEGER",
        property_label="Vertical camera resolution",
        units="pixels",
        description="Vertical camera resolution in pixel",
        mandatory=True,
        section="Camera Information",
        prev_versions=["IMAGE_SENSOR_RESOLUTION_VERTICAL:v0"],
    )

    image_sensor_framerate = PropertyTypeAssignment(
        code="IMAGE_SENSOR_FRAMERATE",
        data_type="REAL",
        property_label="Framerate (at max. resolution)",
        description="Highest framerate at indicated maximum resolution",
        mandatory=False,
        section="Camera Information",
        prev_versions=["IMAGE_SENSOR_FRAMERATE:v0"],
    )

    lens_mount_type = PropertyTypeAssignment(
        code="LENS_MOUNT_TYPE",
        data_type="VARCHAR",
        property_label="Lens mount",
        description="The lens mount of a camera or lens",
        mandatory=False,
        section="Camera Information",
        prev_versions=["LENS_MOUNT_TYPE:v0"],
    )


class Centrifuge(Instrument):
    defs = ObjectTypeDef(
        code="CENTRIFUGE",
        description="A Centrifuge is an instrument that separates components of a sample by spinning it at high speed.",
        generated_code_prefix="CENTRIF",
        prev_versions=["INSTRUMENT.CENTRIFUGE:v0"],
    )

    centrifuge_maximum_speed_rpm = PropertyTypeAssignment(
        code="CENTRIFUGE_MAXIMUM_SPEED_RPM",
        data_type="INTEGER",
        property_label="Maximum centrifugation speed (depending on rotor)",
        units="rpm",
        description="Maximum Centrifugation Speed (depending on rotor) [rpm]",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.MAXIMUM_SPEED_RPM:v0"],
    )

    centrifuge_maximum_speed_rcf = PropertyTypeAssignment(
        code="CENTRIFUGE_MAXIMUM_SPEED_RCF",
        data_type="INTEGER",
        property_label="Maximum centrifugation speed in rcf (depending on rotor)",
        description="Maximum Centrifugation Speed (depending on rotor) [rcf]",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.MAXIMUM_SPEED_RCF:v0"],
    )

    centrifuge_is_temperature_controlled = PropertyTypeAssignment(
        code="CENTRIFUGE_IS_TEMPERATURE_CONTROLLED",
        data_type="BOOLEAN",
        property_label="Temperature can be set",
        description="Centrifuge Temperature can be set",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.IS_TEMPERATURE_CONTROLLED:v0"],
    )

    centrifuge_minimum_temperature = PropertyTypeAssignment(
        code="CENTRIFUGE_MINIMUM_TEMPERATURE",
        data_type="INTEGER",
        property_label="Minimum Temperature",
        units="celsius",
        description="Minimum Centrifuge Temperature [°C]",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.MINIMUM_TEMPERATURE:v0"],
    )

    centrifuge_maximum_temperature = PropertyTypeAssignment(
        code="CENTRIFUGE_MAXIMUM_TEMPERATURE",
        data_type="INTEGER",
        property_label="Maximum Temperature",
        units="celsius",
        description="Maximum Centrifuge Temperature [°C]",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.MAXIMUM_TEMPERATURE:v0"],
    )

    centrifuge_compatible_rotors = PropertyTypeAssignment(
        code="CENTRIFUGE_COMPATIBLE_ROTORS",
        data_type="VARCHAR",
        property_label="Compatible Rotors",
        description="Compatible Rotors with this Centrifuge",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.COMPATIBLE_ROTORS:v0"],
    )

    centrifuge_requires_dguv_checking = PropertyTypeAssignment(
        code="CENTRIFUGE_REQUIRES_DGUV_CHECKING",
        data_type="BOOLEAN",
        property_label="Requires DGUV check",
        description="Requires checks according to DGUV Paragraph 3 Rule 100-500",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.REQUIRES_DGUV_CHECKING:v0"],
    )

    centrifuge_date_last_dguv_checking = PropertyTypeAssignment(
        code="CENTRIFUGE_DATE_LAST_DGUV_CHECKING",
        data_type="DATE",
        property_label="Date of last DGUV check",
        description="Date of last checks according to DGUV Paragraph 3 Rule 100-500",
        mandatory=False,
        section="Instrument Specification",
        prev_versions=["CENTRIFUGE.DATE_LAST_DGUV_CHECKING:v0"],
    )


class Laser(Instrument):
    defs = ObjectTypeDef(
        code="LASER",
        description="A Laser is an instrument that emits coherent light for processing, measurement, or excitation.",
        generated_code_prefix="LASER",
        prev_versions=["INSTRUMENT.LASER_GENERAL:v0"],
    )

    laser_pulse_energy_normal = PropertyTypeAssignment(
        code="LASER_PULSE_ENERGY_NORMAL",
        data_type="REAL",
        property_label="Nominal Pulse Energy",
        units="mJ",
        description="Nominal pulse energy in mJ",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_PULSE_ENERGY_NORMAL_IN_MJ:v0"],
    )

    laser_beam_diameter = PropertyTypeAssignment(
        code="LASER_BEAM_DIAMETER",
        data_type="REAL",
        property_label="Beam Diameter",
        units="mm",
        description="Output laser beam diameter in mm",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_BEAM_DIAMETER_IN_MM:v0"],
    )

    laser_operating_wavelengths = PropertyTypeAssignment(
        code="LASER_OPERATING_WAVELENGTHS",
        data_type="XML",
        property_label="Operating Wavelength(s) (nm)",
        description="List all allowed wavelengths following the XML schema given",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_WAVELENGTH_IN_NM:v0"],
    )

    laser_repetition_rate = PropertyTypeAssignment(
        code="LASER_REPETITION_RATE",
        data_type="REAL",
        property_label="Repetition Rate",
        units="Hz",
        description="Maximum repetition rate (-1 for CW) in Hz",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_REPETITION_RATE_IN_HZ:v0"],
    )

    laser_m2 = PropertyTypeAssignment(
        code="LASER_M2",
        data_type="REAL",
        property_label="M²",
        description="M² (parameter which relates the beam divergence of a laser beam to the minimum focussed spot size that can be achieved)",
        mandatory=False,
        section="Laser Specifications",
        prev_versions=["LASER_M2:v0"],
    )

    laser_type = PropertyTypeAssignment(
        code="LASER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LASER_TYPE",
        property_label="Laser Type",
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

    laser_scanner_z_min = PropertyTypeAssignment(
        code="LASER_SCANNER_Z_MIN",
        data_type="REAL",
        property_label="Minimum z distance",
        units="mm",
        description="Minimal measuring distance in z-Direction",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["INSTRUMENT.LASER_SCANNER.Z_MIN:v0"],
    )

    laser_scanner_z_max = PropertyTypeAssignment(
        code="LASER_SCANNER_Z_MAX",
        data_type="REAL",
        property_label="Maximum z distance",
        units="mm",
        description="Maximum measuring distance in z-Direction",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["INSTRUMENT.LASER_SCANNER.Z_MAX:v0"],
    )

    laser_scanner_x_min = PropertyTypeAssignment(
        code="LASER_SCANNER_X_MIN",
        data_type="REAL",
        property_label="Minimum x measuring range",
        units="mm",
        description="Minimal measuring distance in z-Direction",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["INSTRUMENT.LASER_SCANNER.X_MIN:v0"],
    )

    laser_scanner_x_max = PropertyTypeAssignment(
        code="LASER_SCANNER_X_MAX",
        data_type="REAL",
        property_label="Maximum x measuring range",
        units="mm",
        description="Maximum measuring distance in z-Direction",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["INSTRUMENT.LASER_SCANNER.X_MAX:v0"],
    )

    laser_scanner_line_resolution = PropertyTypeAssignment(
        code="LASER_SCANNER_LINE_RESOLUTION",
        data_type="INTEGER",
        property_label="Maximum line resolution",
        units="pixels",
        description="Maximum resolution per laser line",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["INSTRUMENT.LASER_SCANNER.LINE_RESOLUTION:v0"],
    )

    laser_wavelength = PropertyTypeAssignment(
        code="LASER_WAVELENGTH",
        data_type="VARCHAR",
        property_label="Laser wavelength (nm)",
        description="Wavelength of emitted laser light",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["LASER_WAVELENGTH:v0"],
    )

    laser_class = PropertyTypeAssignment(
        code="LASER_CLASS",
        data_type="VARCHAR",
        property_label="Laser class",
        description="Laser class rating according to DIN EN 60825-1",
        mandatory=False,
        section="Laser Sensor Information",
        prev_versions=["LASER_CLASS:v0"],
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
        section="Ellipsometer Information",
        prev_versions=["ELLIPSOMETRIC_CONFIGURATION:v0"],
    )

    ellipsometric_arrangement = PropertyTypeAssignment(
        code="ELLIPSOMETRIC_ARRANGEMENT",
        data_type="VARCHAR",
        property_label="Available ellipsometric arrangement",
        description="Ellipsometric arrangement supported by the instrument",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLIPSOMETRIC_ARRANGEMENT:v0"],
    )

    elli_spectral_range_lower = PropertyTypeAssignment(
        code="ELLI_SPECTRAL_RANGE_LOWER",
        data_type="REAL",
        property_label="Lowest supported spectral range value",
        description="Lowest spectral value supported by the instrument",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_SPECTRAL_RANGE_LOWER:v0"],
    )

    elli_spectral_range_upper = PropertyTypeAssignment(
        code="ELLI_SPECTRAL_RANGE_UPPER",
        data_type="REAL",
        property_label="Highest supported spectral range value",
        description="Highest spectral value supported by the instrument",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_SPECTRAL_RANGE_UPPER:v0"],
    )

    elli_spectral_range_units = PropertyTypeAssignment(
        code="ELLI_SPECTRAL_RANGE_UNITS",
        data_type="VARCHAR",
        property_label="Spectral range units",
        description="Spectral range units (eV, nm, cm-1, meV...)",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_SPECTRAL_RANGE_UNITS:v0"],
    )

    elli_aoi_range_lower = PropertyTypeAssignment(
        code="ELLI_AOI_RANGE_LOWER",
        data_type="REAL",
        property_label="Lowest supported angle of incidence (AOI)",
        units="degree",
        description="Lowest angle of incidence (AOI) supported by the instrument",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_AOI_RANGE_LOWER:v0"],
    )

    elli_aoi_range_upper = PropertyTypeAssignment(
        code="ELLI_AOI_RANGE_UPPER",
        data_type="REAL",
        property_label="Highest supported angle of incidence (AOI)",
        units="degree",
        description="Highest angle of incidence (AOI) supported by the instrument",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_AOI_RANGE_UPPER:v0"],
    )

    elli_auto_align_option = PropertyTypeAssignment(
        code="ELLI_AUTO_ALIGN_OPTION",
        data_type="BOOLEAN",
        property_label="Is auto alignment option present?",
        description="Automatic sample align option present?",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_AUTO_ALIGN_OPTION:v0"],
    )

    elli_azimuth_angle_option = PropertyTypeAssignment(
        code="ELLI_AZIMUTH_ANGLE_OPTION",
        data_type="BOOLEAN",
        property_label="Is azimuth angle variable?",
        description="Azimuth angle variable?",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_AZIMUTH_ANGLE_OPTION:v0"],
    )

    elli_light_sources = PropertyTypeAssignment(
        code="ELLI_LIGHT_SOURCES",
        data_type="VARCHAR",
        property_label="Light sources",
        description="Light sources",
        mandatory=False,
        section="Ellipsometer Information",
        prev_versions=["ELLI_LIGHT_SOURCES:v0"],
    )

    elli_focusing_option = PropertyTypeAssignment(
        code="ELLI_FOCUSING_OPTION",
        data_type="BOOLEAN",
        property_label="Is focusing option present?",
        description="Focusing option present?",
        mandatory=False,
        section="Ellipsometer Information Accessory",
        prev_versions=["ELLI_FOCUSING_OPTION:v0"],
    )

    elli_temperature_control_option = PropertyTypeAssignment(
        code="ELLI_TEMPERATURE_CONTROL_OPTION",
        data_type="BOOLEAN",
        property_label="Is temperature control option present?",
        description="Temperature control option present?",
        mandatory=False,
        section="Ellipsometer Information Accessory",
        prev_versions=["ELLI_TEMPERATURE_CONTROL_OPTION:v0"],
    )

    elli_liquid_cell_option = PropertyTypeAssignment(
        code="ELLI_LIQUID_CELL_OPTION",
        data_type="BOOLEAN",
        property_label="Is liquid cell option present?",
        description="Liquid cell option present?",
        mandatory=False,
        section="Ellipsometer Information Accessory",
        prev_versions=["ELLI_LIQUID_CELL_OPTION:v0"],
    )

    elli_other_accessory = PropertyTypeAssignment(
        code="ELLI_OTHER_ACCESSORY",
        data_type="MULTILINE_VARCHAR",
        property_label="List of other accessory devices",
        description="List of other accessory devices (e.g., gas cell, electrochemistry, adsorption, etc.)",
        mandatory=False,
        section="Ellipsometer Information Accessory",
        prev_versions=["ELLI_OTHER_ACCESSORY:v0"],
    )

    elli_mapping_option = PropertyTypeAssignment(
        code="ELLI_MAPPING_OPTION",
        data_type="BOOLEAN",
        property_label="Is mapping option present?",
        description="Mapping option present?",
        mandatory=False,
        section="Ellipsometer Information Mapping",
        prev_versions=["ELLI_MAPPING_OPTION:v0"],
    )

    elli_mapping_range = PropertyTypeAssignment(
        code="ELLI_MAPPING_RANGE",
        data_type="VARCHAR",
        property_label="Mapping range in X x Y format (cm x cm)",
        description="Mapping range (e.g., 20 cm x 20 cm)",
        mandatory=False,
        section="Ellipsometer Information Mapping",
        prev_versions=["ELLI_MAPPING_RANGE:v0"],
    )

    elli_imaging_option = PropertyTypeAssignment(
        code="ELLI_IMAGING_OPTION",
        data_type="BOOLEAN",
        property_label="Is imaging option present?",
        description="Imaging option present?",
        mandatory=False,
        section="Ellipsometer Information Imaging",
        prev_versions=["ELLI_IMAGING_OPTION:v0"],
    )

    elli_imaging_elli_lenses = PropertyTypeAssignment(
        code="ELLI_IMAGING_ELLI_LENSES",
        data_type="MULTILINE_VARCHAR",
        property_label="Imaging ellipsometer list of focusing lenses",
        description="Imaging ellipsometer lenses (Nikon 2.5x, Nikon 5x, Nikon 10x, Nikon 20x, Nikon 50x, etc.)",
        mandatory=False,
        section="Ellipsometer Information Imaging",
        prev_versions=["ELLI_IMAGING_ELLI_LENSES:v0"],
    )

    elli_imaging_cameras = PropertyTypeAssignment(
        code="ELLI_IMAGING_CAMERAS",
        data_type="MULTILINE_VARCHAR",
        property_label="Available imaging cameras",
        description="Cameras installed or available on the imaging ellipsometer, e.g. VIS, NIR, UV",
        mandatory=False,
        section="Ellipsometer Information Imaging",
        prev_versions=["ELLI_IMAGING_CAMERAS:v0"],
    )

    elli_imaging_camera_x = PropertyTypeAssignment(
        code="ELLI_IMAGING_CAMERA_X",
        data_type="INTEGER",
        property_label="Camera resolution in X direction",
        units="pixels",
        description="Native or available camera resolution in X direction (e.g., 1024)",
        mandatory=False,
        section="Ellipsometer Information Imaging",
        prev_versions=["ELLI_IMAGING_CAMERA_X:v0"],
    )

    elli_imaging_camera_y = PropertyTypeAssignment(
        code="ELLI_IMAGING_CAMERA_Y",
        data_type="INTEGER",
        property_label="Camera resolution in Y direction",
        units="pixels",
        description="Native or available camera resolution in Y direction (e.g., 1024)",
        mandatory=False,
        section="Ellipsometer Information Imaging",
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
        section="Technical Details",
        prev_versions=["DETECTOR_TYPE:v0"],
    )

    detector_type_secondary = PropertyTypeAssignment(
        code="DETECTOR_TYPE_SECONDARY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DETECTOR_TYPE",
        property_label="Detector",
        description="Detector Type",
        mandatory=False,
        section="Technical Details",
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

    mass_spec_type = PropertyTypeAssignment(
        code="MASS_SPEC_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MASS_SPEC_TYPE",
        property_label="MS Type",
        description="Mass Spectrometer Type",
        mandatory=False,
        section="Technical Details",
        prev_versions=["MASS_SPEC_TYPE:v0"],
    )

    ionization_type = PropertyTypeAssignment(
        code="IONIZATION_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="IONIZATION_TYPE",
        property_label="Ion source",
        description="Ionization Type",
        mandatory=False,
        section="Technical Details",
        prev_versions=["IONIZATION_TYPE:v0"],
    )

    chromatography_type = PropertyTypeAssignment(
        code="CHROMATOGRAPHY_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CHROMATOGRAPHY_TYPE",
        property_label="Chromatography",
        description="Separator Type",
        mandatory=False,
        section="Technical Details",
        prev_versions=["CHROMATOGRAPHY_TYPE:v0"],
    )

    detector_type = PropertyTypeAssignment(
        code="DETECTOR_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DETECTOR_TYPE",
        property_label="Detector",
        description="Detector Type",
        mandatory=False,
        section="Technical Details",
        prev_versions=["DETECTOR_TYPE:v0"],
    )


class HPC(Instrument):
    defs = ObjectTypeDef(
        code="HPC",
        description="An HPC is an instrument that provides high-performance computing resources, such as a compute cluster.",
        generated_code_prefix="HPC",
        prev_versions=["HPC:v0"],
    )

    hpc_ext_phys_address = PropertyTypeAssignment(
        code="HPC_EXT_PHYS_ADDRESS",
        data_type="VARCHAR",
        property_label="Physical Address of External HPC",
        description="Physical address of external HPC",
        mandatory=False,
        section="General Information",
        prev_versions=["HPC_EXT_PHYS_ADDRESS:v0"],
    )

    hpc_ext_email_address = PropertyTypeAssignment(
        code="HPC_EXT_EMAIL_ADDRESS",
        data_type="VARCHAR",
        property_label="Email Address/Contact for External HPC",
        description="Email address/point of contact for the external HPC",
        mandatory=False,
        section="General Information",
        prev_versions=["HPC_EXT_EMAIL_ADDRESS:v0"],
    )

    operating_system = PropertyTypeAssignment(
        code="OPERATING_SYSTEM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OPERATING_SYSTEM",
        property_label="Operating System",
        description="Operating System (OS)",
        mandatory=False,
        section="Technical Information",
        prev_versions=["OPERATING_SYSTEM:v0"],
    )

    queuing_system = PropertyTypeAssignment(
        code="QUEUING_SYSTEM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="QUEUING_SYSTEM",
        property_label="Queuing System",
        description="Queuing System used by HPC",
        mandatory=False,
        section="Technical Information",
        prev_versions=["QUEUING_SYSTEM:v0"],
    )

    cpu_nodes_config = PropertyTypeAssignment(
        code="CPU_NODES_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="CPU Node Configuration",
        description="CPU node configuration",
        mandatory=False,
        section="Technical Information",
        prev_versions=["CPU_NODES_CONFIG:v0"],
    )

    gpu_nodes_config = PropertyTypeAssignment(
        code="GPU_NODES_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="GPU Node Configuration",
        description="GPU node configuration",
        mandatory=False,
        section="Technical Information",
        prev_versions=["GPU_NODES_CONFIG:v0"],
    )

    file_system_config = PropertyTypeAssignment(
        code="FILE_SYSTEM_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="File System Configuration",
        description="File system configuration",
        mandatory=False,
        section="Technical Information",
        prev_versions=["FILE_SYSTEM_CONFIG:v0"],
    )

    reference = PropertyTypeAssignment(
        code="REFERENCE",
        data_type="MULTILINE_VARCHAR",
        property_label="References",
        description="Useful refences",
        mandatory=False,
        section="External Documentation",
        prev_versions=["REFERENCE:v0"],
    )


class Nanovoltmeter(Instrument):
    defs = ObjectTypeDef(
        code="NANOVOLTMETER",
        description="A Nanovoltmeter is an instrument that measures very small voltages with nanovolt resolution.",
        generated_code_prefix="NANOVOLT",
        prev_versions=["INSTRUMENT.NANOVOLTMETER:v0"],
    )

    number_of_channels = PropertyTypeAssignment(
        code="NUMBER_OF_CHANNELS",
        data_type="INTEGER",
        property_label="Number of Channels",
        description="Number of Channels",
        mandatory=False,
        section="Inputs",
        prev_versions=["NUMBER_OF_CHANNELS:v0"],
    )

    minrange = PropertyTypeAssignment(
        code="MINRANGE",
        data_type="REAL",
        property_label="Minimum Range",
        units="V",
        description="Minimum Range [V]",
        mandatory=False,
        section="Inputs",
        prev_versions=["MINRANGE:v0"],
    )

    minrange_resolution = PropertyTypeAssignment(
        code="MINRANGE_RESOLUTION",
        data_type="REAL",
        property_label="Resolution at minimum Range",
        units="nV",
        description="Resolution at minimum Range [nV]",
        mandatory=False,
        section="Inputs",
        prev_versions=["MINRANGE_RESOLUTION:v0"],
    )

    maxrange = PropertyTypeAssignment(
        code="MAXRANGE",
        data_type="REAL",
        property_label="Maximum Range",
        units="V",
        description="Maximum Range [V]",
        mandatory=False,
        section="Inputs",
        prev_versions=["MAXRANGE:v0"],
    )

    maxrange_resolution = PropertyTypeAssignment(
        code="MAXRANGE_RESOLUTION",
        data_type="REAL",
        property_label="Resolution at maximum Range",
        units="nV",
        description="Resolution at maximum Range [nV]",
        mandatory=False,
        section="Inputs",
        prev_versions=["MAXRANGE_RESOLUTION:v0"],
    )

    number_of_analog_outputs = PropertyTypeAssignment(
        code="NUMBER_OF_ANALOG_OUTPUTS",
        data_type="INTEGER",
        property_label="Number of Analog Outputs",
        description="Number of Analog Outputs",
        mandatory=False,
        section="Outputs",
        prev_versions=["NUMBER_OF_ANALOG_OUTPUTS:v0"],
    )

    analog_output_voltage_min = PropertyTypeAssignment(
        code="ANALOG_OUTPUT_VOLTAGE_MIN",
        data_type="REAL",
        property_label="Analog Output Minimum Voltage",
        units="V",
        description="Analog Output Minimum Voltage [V]",
        mandatory=False,
        section="Outputs",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MIN:v0"],
    )

    analog_output_voltage_max = PropertyTypeAssignment(
        code="ANALOG_OUTPUT_VOLTAGE_MAX",
        data_type="REAL",
        property_label="Analog Output Maximum Voltage",
        units="V",
        description="Analog Output Maximum Voltage [V]",
        mandatory=False,
        section="Outputs",
        prev_versions=["ANALOG_OUTPUT_VOLTAGE_MAX:v0"],
    )


class TestingMachine(Instrument):
    defs = ObjectTypeDef(
        code="TESTING_MACHINE",
        description="A TestingMachine is an instrument that performs mechanical tests on specimens or components.",
        generated_code_prefix="TEST_MACH",
        prev_versions=["TESTING_MACHINE:v0"],
    )

    testing_machine_drive_type = PropertyTypeAssignment(
        code="TESTING_MACHINE_DRIVE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TESTING_MACHINE_DRIVE_TYPE",
        property_label="Drive Type",
        description="Drive Type",
        mandatory=True,
        section="Machine Details",
        prev_versions=["TESTING_MACHINE_DRIVE_TYPE:v0"],
    )

    testing_machine_load_type = PropertyTypeAssignment(
        code="TESTING_MACHINE_LOAD_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="TESTING_MACHINE_LOAD_TYPE",
        property_label="Load Type",
        description="Load type",
        mandatory=True,
        section="Machine Details",
        prev_versions=["TESTING_MACHINE_LOAD_TYPE:v0"],
    )

    max_load_static_primary = PropertyTypeAssignment(
        code="MAX_LOAD_STATIC_PRIMARY",
        data_type="REAL",
        property_label="Maximum Static Load (Primary) (kN/kNm)",
        description="Maximum static load of primary load type",
        mandatory=True,
        section="Machine Details",
        prev_versions=["MAX_LOAD_STATIC_PRIMARY:v0"],
    )

    max_load_dynamic_primary = PropertyTypeAssignment(
        code="MAX_LOAD_DYNAMIC_PRIMARY",
        data_type="REAL",
        property_label="Maximum Dynamic Load (Primary) (kN/kNm)",
        description="Maximum dynamic load of primary load type",
        mandatory=True,
        section="Machine Details",
        prev_versions=["MAX_LOAD_DYNAMIC_PRIMARY:v0"],
    )

    max_load_static_secondary = PropertyTypeAssignment(
        code="MAX_LOAD_STATIC_SECONDARY",
        data_type="REAL",
        property_label="Maximum Static Load (Secondary) (kN/kNm)",
        description="Maximum static load of secondary load type (in case of combined load-type)",
        mandatory=False,
        section="Machine Details",
        prev_versions=["MAX_LOAD_STATIC_SECONDARY:v0"],
    )

    max_load_dynamic_secondary = PropertyTypeAssignment(
        code="MAX_LOAD_DYNAMIC_SECONDARY",
        data_type="REAL",
        property_label="Maximum Dynamic Load (Secondary) (kN/kNm)",
        description="Maximum dynamic load of secondary load type",
        mandatory=False,
        section="Machine Details",
        prev_versions=["MAX_LOAD_DYNAMIC_SECONDARY:v0"],
    )

    max_stroke = PropertyTypeAssignment(
        code="MAX_STROKE",
        data_type="REAL",
        property_label="Maximum Stroke",
        units="mm",
        description="Maximum Stroke",
        mandatory=False,
        section="Machine Details",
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
        property_label="Load Frame Type Code as specified by Manufacturer",
        description="Load Frame Type Code as specified by Manufacturer",
        mandatory=False,
        section="Technical Details",
        prev_versions=["LOAD_FRAME_TYPE:v0"],
    )

    max_static_force = PropertyTypeAssignment(
        code="MAX_STATIC_FORCE",
        data_type="REAL",
        property_label="Maximum Static Force",
        units="kN",
        description="Maximum Static Force in kN",
        mandatory=False,
        section="Technical Details",
        prev_versions=["MAX_STATIC_FORCE:v0"],
    )

    max_dynamic_force = PropertyTypeAssignment(
        code="MAX_DYNAMIC_FORCE",
        data_type="REAL",
        property_label="Maximum Dynamic Force",
        units="kN",
        description="Maximum Dynamic Force in kN",
        mandatory=False,
        section="Technical Details",
        prev_versions=["MAX_DYNAMIC_FORCE:v0"],
    )

    load_frame_orientation = PropertyTypeAssignment(
        code="LOAD_FRAME_ORIENTATION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LOAD_FRAME_ORIENTATION",
        property_label="Load Frame Orientation",
        description="Load Frame Orientation",
        mandatory=False,
        section="Technical Details",
        prev_versions=["LOAD_FRAME_ORIENTATION:v0"],
    )

    max_space_vert = PropertyTypeAssignment(
        code="MAX_SPACE_VERT",
        data_type="REAL",
        property_label="Maximum vertical space for Specimens and Grips",
        units="mm",
        description="Maximum vertical space for Specimens and Grips [mm]",
        mandatory=False,
        section="Technical Details",
        prev_versions=["MAX_SPACE_VERT:v0"],
    )

    max_space_hor = PropertyTypeAssignment(
        code="MAX_SPACE_HOR",
        data_type="REAL",
        property_label="Maximum horizontal space between Columns",
        units="mm",
        description="Maximum horizontal space between Columns [mm]",
        mandatory=False,
        section="Technical Details",
        prev_versions=["MAX_SPACE_HOR:v0"],
    )


class SpectrometerOptical(Instrument):
    defs = ObjectTypeDef(
        code="SPECTROMETER_OPTICAL",
        description="A SpectrometerOptical is an instrument that measures the spectrum of light.",
        generated_code_prefix="SPEC_OPT",
        prev_versions=["INSTRUMENT.SPECTROMETER_OPTICAL:v0"],
    )

    detection_range_min = PropertyTypeAssignment(
        code="DETECTION_RANGE_MIN",
        data_type="REAL",
        property_label="Detection Range Min",
        units="nm",
        description="Minimal detectable wavelength [nm]",
        mandatory=False,
        section="Specifications",
        prev_versions=["DETECTION_RANGE_MIN_IN_NM:v0"],
    )

    detection_range_max = PropertyTypeAssignment(
        code="DETECTION_RANGE_MAX",
        data_type="REAL",
        property_label="Detection Range Max",
        units="nm",
        description="Maximal detectable wavelength [nm]",
        mandatory=False,
        section="Specifications",
        prev_versions=["DETECTION_RANGE_MAX_IN_NM:v0"],
    )

    spectrometer_type = PropertyTypeAssignment(
        code="SPECTROMETER_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OPTICAL_SPECTROMETER_TYPE",
        property_label="Spectrometer Type",
        description="Type of spectrometer",
        mandatory=False,
        section="Specifications",
        prev_versions=["SPECTROMETER_TYPE:v0"],
    )
