from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


class ActivityStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="ACTIVITY_STATUS",
        description="Current stage of an activity in its lifecycle",
    )

    planned = VocabularyTerm(
        code="PLANNED",
        label="Planned",
        description="The activity is defined but has not started yet",
    )

    in_progress = VocabularyTerm(
        code="IN_PROGRESS",
        label="In progress",
        description="The activity is currently being carried out",
    )

    on_hold = VocabularyTerm(
        code="ON_HOLD",
        label="On hold",
        description="The activity has started but is temporarily paused",
    )

    completed = VocabularyTerm(
        code="COMPLETED",
        label="Completed",
        description="The activity finished as intended",
    )

    failed = VocabularyTerm(
        code="FAILED",
        label="Failed",
        description="The activity ended before completion because of an error or problem",
    )

    cancelled = VocabularyTerm(
        code="CANCELLED",
        label="Cancelled",
        description="The activity was deliberately stopped before completion",
    )


class DocumentType(VocabularyType):
    defs = VocabularyTypeDef(
        code="DOCUMENT_TYPE",
        description="""Document Types""",
    )

    acceptance_certificate = VocabularyTerm(
        code="ACCEPTANCE_CERTIFICATE",
        label="Acceptance Certificate",
        description="""Acceptance Certificate""",
    )

    calibration_certificate = VocabularyTerm(
        code="CALIBRATION_CERTIFICATE",
        label="Calibration Certificate",
        description="""Calibration Certificate""",
    )

    catalog = VocabularyTerm(
        code="CATALOG",
        label="Catalog",
        description="""Catalog""",
    )

    datasheet = VocabularyTerm(
        code="DATASHEET",
        label="Datasheet",
        description="""Datasheet""",
    )

    datasheet_msds = VocabularyTerm(
        code="DATASHEET_MSDS",
        label="Material Safety Datasheet (MSDS)",
        description="""Material Safety Datasheet (MSDS)""",
    )

    datasheet_technical = VocabularyTerm(
        code="DATASHEET_TECHNICAL",
        label="Technical Datasheet",
        description="""Technical Datasheet""",
    )

    delivery_note = VocabularyTerm(
        code="DELIVERY_NOTE",
        label="Delivery Note",
        description="""Delivery Note""",
    )

    diagram = VocabularyTerm(
        code="DIAGRAM",
        label="Diagram",
        description="""Diagram""",
    )

    fabrication_order = VocabularyTerm(
        code="FABRICATION_ORDER",
        label="Fabrication Order",
        description="""Fabrication Order""",
    )

    inspection_certificate = VocabularyTerm(
        code="INSPECTION_CERTIFICATE",
        label="Inspection Certificate",
        description="""Inspection Certificate""",
    )

    installation_manual = VocabularyTerm(
        code="INSTALLATION_MANUAL",
        label="Installation Manual",
        description="""Installation Manual""",
    )

    invoice = VocabularyTerm(
        code="INVOICE",
        label="Invoice",
        description="""Invoice""",
    )

    maintenance_manual = VocabularyTerm(
        code="MAINTENANCE_MANUAL",
        label="Maintenance Manual",
        description="""Maintenance Manual""",
    )

    operating_instruction = VocabularyTerm(
        code="OPERATING_INSTRUCTION",
        label="Operating Instruction",
        description="""Operating Instruction""",
    )

    order = VocabularyTerm(
        code="ORDER",
        label="Order",
        description="""Order""",
    )

    photograph = VocabularyTerm(
        code="PHOTOGRAPH",
        label="Photograph",
        description="""Photograph""",
    )

    repair_manual = VocabularyTerm(
        code="REPAIR_MANUAL",
        label="Repair Manual",
        description="""Repair Manual""",
    )

    software_manual = VocabularyTerm(
        code="SOFTWARE_MANUAL",
        label="Software Manual",
        description="""Software Manual""",
    )

    specification = VocabularyTerm(
        code="SPECIFICATION",
        label="Technical Specification",
        description="""Technical Specification""",
    )

    technical_drawing = VocabularyTerm(
        code="TECHNICAL_DRAWING",
        label="Technical Drawing",
        description="""Technical Drawing""",
    )

    test_certificate = VocabularyTerm(
        code="TEST_CERTIFICATE",
        label="Test Certificate",
        description="""Test Certificate""",
    )

    training_document = VocabularyTerm(
        code="TRAINING_DOCUMENT",
        label="Training Document",
        description="""Training Document""",
    )

    user_manual = VocabularyTerm(
        code="USER_MANUAL",
        label="User Manual",
        description="""User Manual""",
    )

    technical_document = VocabularyTerm(
        code="TECHNICAL_DOCUMENT",
        label="Technical Document",
        description="Technical Document",
    )

    video = VocabularyTerm(
        code="VIDEO",
        label="Video",
        description="Video",
    )

    proposal = VocabularyTerm(
        code="PROPOSAL",
        label="Proposal",
        description="Proposal",
    )

    idea = VocabularyTerm(
        code="IDEA",
        label="Idea",
        description="Idea",
    )

    report = VocabularyTerm(
        code="REPORT",
        label="Report",
        description="Report",
    )

    publication = VocabularyTerm(
        code="PUBLICATION",
        label="Publication",
        description="Publication",
    )


class BAMDataStoreStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="BAM_DATA_STORE_STATUS",
        description="Status of a BAM data store",
    )

    active = VocabularyTerm(
        code="ACTIVE",
        label="Active",
        description="The data store is active and can be used for storing and retrieving data.",
    )

    inactive = VocabularyTerm(
        code="INACTIVE",
        label="Inactive",
        description="The data store is inactive and cannot be used for storing or retrieving data.",
    )


class DeviceStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="DEVICE_STATUS",
        description="""Device Status""",
    )

    in_repair = VocabularyTerm(
        code="IN_REPAIR",
        label="In repair",
        description="""Device is currently in repair""",
    )

    in_storage = VocabularyTerm(
        code="IN_STORAGE",
        label="In storage",
        description="""Device is currently in storage""",
    )

    in_use = VocabularyTerm(
        code="IN_USE",
        label="In use",
        description="""Device is currently in use""",
    )

    is_defect = VocabularyTerm(
        code="IS_DEFECT",
        label="Is defect",
        description="""Device is currently defect""",
    )

    is_discarded = VocabularyTerm(
        code="IS_DISCARDED",
        label="Is discarded",
        description="""Device is discarded""",
    )


class CalibrationStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="CALIBRATION_STATUS",
        description="Current calibration status of a device.",
    )

    valid = VocabularyTerm(
        code="VALID",
        label="Valid",
        description="The device has a valid calibration.",
    )

    expired = VocabularyTerm(
        code="EXPIRED",
        label="Expired",
        description="The device calibration has expired.",
    )

    pending = VocabularyTerm(
        code="PENDING",
        label="Pending",
        description="The device is awaiting calibration.",
    )

    not_required = VocabularyTerm(
        code="NOT_REQUIRED",
        label="Not required",
        description="The device does not require calibration.",
    )

    not_calibrated = VocabularyTerm(
        code="NOT_CALIBRATED",
        label="Not calibrated",
        description="The device has not been calibrated.",
    )

    unknown = VocabularyTerm(
        code="UNKNOWN",
        label="Unknown",
        description="The calibration status of the device is unknown.",
    )


class ControlInterface(VocabularyType):
    defs = VocabularyTypeDef(
        code="CONTROL_INTERFACE",
        description="Interface through which an instrument can be controlled.",
    )

    gpib = VocabularyTerm(
        code="GPIB",
        label="GPIB",
        description="General Purpose Interface Bus (IEEE 488).",
    )

    rs232 = VocabularyTerm(
        code="RS232",
        label="RS232",
        description="RS232 serial interface.",
    )

    ethernet = VocabularyTerm(
        code="ETHERNET",
        label="Ethernet",
        description="Ethernet network interface.",
    )

    usb = VocabularyTerm(
        code="USB",
        label="USB",
        description="Universal Serial Bus interface.",
    )


class WindDirection(VocabularyType):
    defs = VocabularyTypeDef(
        code="WIND_DIRECTION",
        description="""Wind direction""",
    )

    east = VocabularyTerm(
        code="EAST",
        label="East",
        description="""East""",
    )

    north = VocabularyTerm(
        code="NORTH",
        label="North",
        description="""North""",
    )

    north_east = VocabularyTerm(
        code="NORTH_EAST",
        label="North East",
        description="""North East""",
    )

    north_west = VocabularyTerm(
        code="NORTH_WEST",
        label="North West",
        description="""North West""",
    )

    south = VocabularyTerm(
        code="SOUTH",
        label="South",
        description="""South""",
    )

    south_east = VocabularyTerm(
        code="SOUTH_EAST",
        label="South East",
        description="""South East""",
    )

    south_west = VocabularyTerm(
        code="SOUTH_WEST",
        label="South West",
        description="""South West""",
    )

    west = VocabularyTerm(
        code="WEST",
        label="West",
        description="""West""",
    )


class WeatherCondition(VocabularyType):
    defs = VocabularyTypeDef(
        code="WEATHER_CONDITION",
        description="""Weather condition""",
    )

    clear = VocabularyTerm(
        code="CLEAR",
        label="Clear",
        description="""clear""",
    )

    cloudy = VocabularyTerm(
        code="CLOUDY",
        label="Cloudy",
        description="""cloudy""",
    )

    foggy = VocabularyTerm(
        code="FOGGY",
        label="Foggy",
        description="""foggy""",
    )

    partially_cloudy = VocabularyTerm(
        code="PARTIALLY_CLOUDY",
        label="Partially Cloudy",
        description="""partially cloudy""",
    )

    rainy = VocabularyTerm(
        code="RAINY",
        label="Rainy",
        description="""rainy""",
    )

    snowy = VocabularyTerm(
        code="SNOWY",
        label="Snowy",
        description="""snowy""",
    )


class SampleGeometry(VocabularyType):
    defs = VocabularyTypeDef(
        code="SAMPLE_GEOMETRY",
        description="""Sample geometry""",
    )

    cube = VocabularyTerm(
        code="CUBE",
        label="Cube",
        description="""Cube""",
    )

    prism = VocabularyTerm(
        code="PRISM",
        label="Prism",
        description="""Prism""",
    )

    cylinder = VocabularyTerm(
        code="CYLINDER",
        label="Cylinder",
        description="""Cylinder""",
    )

    drill_core = VocabularyTerm(
        code="DRILL_CORE",
        label="Drill core",
        description="""Drill core""",
    )


class SampleOrigin(VocabularyType):
    defs = VocabularyTypeDef(
        code="SAMPLE_ORIGIN",
        description="""Sample origin""",
    )

    bam_lab = VocabularyTerm(
        code="BAM_LAB",
        label="BAM Laboratory//BAM-Labor",
        description="""BAM Laboratory""",
    )

    structure = VocabularyTerm(
        code="STRUCTURE",
        label="Structure//Bauwerk",
        description="""Structure""",
    )


class EquipmentPurpose(VocabularyType):
    defs = VocabularyTypeDef(
        code="EQUIPMENT_PURPOSE",
        description="""Tool Purpose//Verwendungszweck des Werkzeugs""",
        prev_versions=["TOOL_PURPOSE:v0"],
    )

    cut = VocabularyTerm(
        code="CUT",
        label="Schneiden",
        description="""Cutting//Schneiden""",
    )

    drill = VocabularyTerm(
        code="DRILL",
        label="Bohren",
        description="""Drilling//Bohren""",
    )

    scan = VocabularyTerm(
        code="SCAN",
        label="Scannen",
        description="""Scanning//Scannen""",
    )


class DataPackageKind(VocabularyType):
    defs = VocabularyTypeDef(
        code="DATA_PACKAGE_KIND",
        description="Data package kind",
        prev_versions=["DATA_PACKAGE_KIND:v0"],
    )

    raw = VocabularyTerm(
        code="RAW",
        label="Raw Data",
        description="Raw data",
    )

    processed = VocabularyTerm(
        code="PROCESSED",
        label="Processed Data",
        description="Processed Data",
    )


class SampleStatus(VocabularyType):
    defs = VocabularyTypeDef(
        code="SAMPLE_STATUS",
        description="""Sample status""",
        prev_versions=["TEST_OBJECT_STATUS:v0"],
    )

    available = VocabularyTerm(
        code="AVAILABLE",
        label="Available",
        description="""Sample available""",
    )

    disposed = VocabularyTerm(
        code="DISPOSED",
        label="Disposed",
        description="""Sample disposed""",
    )


class GentechSafetyLevel(VocabularyType):
    defs = VocabularyTypeDef(
        code="GENTECH_SAFETY_LEVEL",
        description="""Safety Levels according to the Genetic Engineering Act (GenTG).""",
        prev_versions=["GENTECH_SAFETY_LEVEL:v0"],
    )

    s1 = VocabularyTerm(
        code="S1",
        label="Safety Level 1",
        description="""Safety level 1 includes genetic engineering work that, based on the current state of science, is not expected to pose a risk to human health or the environment""",
    )

    s2 = VocabularyTerm(
        code="S2",
        label="Safety Level 2",
        description="""Safety level 2 includes genetic engineering work that, according to the current state of science, poses a low risk to human health or the environment""",
    )

    s3 = VocabularyTerm(
        code="S3",
        label="Safety Level 3",
        description="""Safety level 3 includes genetic engineering work that, according to the current state of science, poses a moderate risk to human health or the environment""",
    )

    s4 = VocabularyTerm(
        code="S4",
        label="Safety Level 4",
        description="""Safety level 4 includes genetic engineering work in which, according to the current state of science, there is a high risk or there is a reasonable suspicion of such a risk to human health or the environment""",
    )


class MicroscopyFcgCracklengthType(VocabularyType):
    defs = VocabularyTypeDef(
        code="MICROSCOPY_FCG_CRACKLENGTH_TYPE",
        description="Describes which Cracklength has been measured",
        prev_versions=["MICROSCOPY_FCG_CRACKLENGTH_TYPE:v0"],
    )

    beachmark = VocabularyTerm(
        code="BEACHMARK",
        label="Cracklength corresponding with a beachmark",
        description="Cracklength corresponding with a beachmark",
    )

    final = VocabularyTerm(
        code="FINAL",
        label="Final crack length",
        description="Final crack length",
    )

    notch = VocabularyTerm(
        code="NOTCH",
        label="Notch depth",
        description="Notch depth",
    )


class CameraShutterMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="CAMERA_SHUTTER_MODE",
        description="Shutter modes of digital cameras",
        prev_versions=["CAMERA_SHUTTER_MODE:v0"],
    )

    camera_shutter_global = VocabularyTerm(
        code="CAMERA_SHUTTER_GLOBAL",
        label="global shutter",
        description="Global shutter",
    )

    camera_shutter_rolling = VocabularyTerm(
        code="CAMERA_SHUTTER_ROLLING",
        label="rolling shutter",
        description="Rolling shutter",
    )


class ScatteringModelPSDLD(VocabularyType):
    defs = VocabularyTypeDef(
        code="SCATTERING_MODEL_PSD_LD",
        description="Light scattering model for analyzing laser diffraction data",
        prev_versions=["SCATTERING_MODEL_PSD_LD:v0"],
    )

    mie = VocabularyTerm(
        code="MIE",
        label="Mie scattering",
        description="The Mie model describes the scattering and refraction of light by spherical particles whose size is comparable to the wavelength of light. For particles < 50 µm",
    )

    fraunhofer = VocabularyTerm(
        code="FRAUNHOFER",
        label="Fraunhofer diffraction for particles",
        description="In the context of the laser light scattering method for particle size determination, Fraunhofer scattering refers to a simplified mathematical description of light scattering that is used for relatively large particles (significantly larger than the wavelength of light). For particles > 50 µm",
    )


class MsAcquisitionMode(VocabularyType):
    defs = VocabularyTypeDef(
        code="MS_ACQUISITION_MODE",
        description="Acquisition mode",
        prev_versions=["MS_ACQUISITION_MODE:v0"],
    )

    fullscan = VocabularyTerm(
        code="FULL_SCAN",
        label="Full Scan",
        description="Full Scan",
    )

    ida = VocabularyTerm(
        code="IDA",
        label="IDA",
        description="Information dependent acquisition",
    )

    swath = VocabularyTerm(
        code="SWATH",
        label="SWATH",
        description="SWATH",
    )

    mrm = VocabularyTerm(
        code="MRM",
        label="MRM",
        description="Multiple Reaction Monitoring",
    )

    sim = VocabularyTerm(
        code="SIM",
        label="SIM",
        description="Single Ion Monitoring",
    )


class MsIonPolarity(VocabularyType):
    defs = VocabularyTypeDef(
        code="MS_ION_POLARITY",
        description="Ion polarity",
        prev_versions=["MS_ION_POLARITY:v0"],
    )

    positive = VocabularyTerm(
        code="POSITIVE",
        label="Positive",
        description="Positive Ion",
    )

    negative = VocabularyTerm(
        code="NEGATIVE",
        label="Negative",
        description="Negative Ion",
    )

    positive_negative = VocabularyTerm(
        code="POSITIVENEGATIVE",
        label="Positive/Negative",
        description="Positive and Negative Ions",
    )


class FtirAccessories(VocabularyType):
    defs = VocabularyTypeDef(
        code="FTIR_ACCESSORIES",
        description="FTIR-Accessories",
        prev_versions=["FTIR_ACCESSORIES:v0"],
    )

    ftir_accessory_ge_disc = VocabularyTerm(
        code="FTIR_ACCESSORY_GE_DISC",
        label="Germanium Disc (ATR)",
        description="Germanium Disc (ATR)",
    )

    ftir_accessory_golden_gate = VocabularyTerm(
        code="FTIR_ACCESSORY_GOLDEN_GATE",
        label="Golden Gate, Diamond Window (ATR)",
        description="Golden Gate, Diamond Window (ATR)",
    )

    ftir_accessory_none = VocabularyTerm(
        code="FTIR_ACCESSORY_NONE",
        label="None (Transmission)",
        description="None (Transmission)",
    )

    ftir_accessory_other = VocabularyTerm(
        code="FTIR_ACCESSORY_OTHER",
        label="Other Accessory (please specify in comments)",
        description="Other Accessory (please specify in comments)",
    )


class DcpdPotCal(VocabularyType):
    defs = VocabularyTypeDef(
        code="DCPD_POT_CAL",
        description="DCPD Potential Calibration Options",
        prev_versions=["DCPD_POT_CAL:v0"],
    )

    fem_fit = VocabularyTerm(
        code="FEM_FIT",
        label="Finite Element Fit",
        description="Finite Element Fit",
    )

    johnson = VocabularyTerm(
        code="JOHNSON",
        label="Johnson Formula",
        description="Johnson Formula",
    )


class SIMSPrimaryIon(VocabularyType):
    defs = VocabularyTypeDef(
        code="SIMS_PRIMARY_ION",
        description="Type of Primary Ion",
        prev_versions=["SIMS_PRIMARY_ION:v0"],
    )

    Bi1 = VocabularyTerm(
        code="BI1",
        label="Bi+",
        description="Bi+",
    )

    Bi2 = VocabularyTerm(
        code="BI2",
        label="Bi2+",
        description="Bi2+",
    )

    Bi3 = VocabularyTerm(
        code="BI3",
        label="Bi3+",
        description="Bi3+",
    )

    Bi4 = VocabularyTerm(
        code="BI4",
        label="Bi4+",
        description="Bi4+",
    )

    Bi5 = VocabularyTerm(
        code="BI5",
        label="Bi5+",
        description="Bi5+",
    )

    Bi6 = VocabularyTerm(
        code="BI6",
        label="Bi6+",
        description="Bi6+",
    )

    Bi7 = VocabularyTerm(
        code="BI7",
        label="Bi7+",
        description="Bi7+",
    )

    Bi1pp = VocabularyTerm(
        code="BI1PP",
        label="Bi1++",
        description="Bi1++",
    )

    Bi3pp = VocabularyTerm(
        code="BI3PP",
        label="Bi3++",
        description="Bi3++",
    )

    Bi5pp = VocabularyTerm(
        code="BI5PP",
        label="Bi5++",
        description="Bi5++",
    )

    Bi7pp = VocabularyTerm(
        code="BI7PP",
        label="Bi7++",
        description="Bi7++",
    )


class NmrNuclei(VocabularyType):
    defs = VocabularyTypeDef(
        code="NMR_NUCLEI",
        description="NMR Nuclei",
        prev_versions=["NMR_NUCLEI:v0"],
    )

    nmr_nuc_1h = VocabularyTerm(
        code="NMR_NUC_1H",
        label="1H",
        description="1H",
    )

    nmr_nuc_11b = VocabularyTerm(
        code="NMR_NUC_11B",
        label="11B",
        description="11B",
    )

    nmr_nuc_13c = VocabularyTerm(
        code="NMR_NUC_13C",
        label="13C",
        description="13C",
    )

    nmr_nuc_14n = VocabularyTerm(
        code="NMR_NUC_14N",
        label="14N",
        description="14N",
    )

    nmr_nuc_15n = VocabularyTerm(
        code="NMR_NUC_15N",
        label="15N",
        description="15N",
    )

    nmr_nuc_17o = VocabularyTerm(
        code="NMR_NUC_17O",
        label="17O",
        description="17O",
    )

    nmr_nuc_19f = VocabularyTerm(
        code="NMR_NUC_19F",
        label="19F",
        description="19F",
    )

    nmr_nuc_27al = VocabularyTerm(
        code="NMR_NUC_27AL",
        label="27Al",
        description="27Al",
    )

    nmr_nuc_29si = VocabularyTerm(
        code="NMR_NUC_29SI",
        label="29Si",
        description="29Si",
    )

    nmr_nuc_31p = VocabularyTerm(
        code="NMR_NUC_31P",
        label="31P",
        description="31P",
    )

    nmr_nuc_33s = VocabularyTerm(
        code="NMR_NUC_33S",
        label="33S",
        description="33S",
    )

    nmr_nuc_35cl = VocabularyTerm(
        code="NMR_NUC_35CL",
        label="35Cl",
        description="35Cl",
    )

    nmr_nuc_37cl = VocabularyTerm(
        code="NMR_NUC_37CL",
        label="37Cl",
        description="37Cl",
    )

    nmr_nuc_119sn = VocabularyTerm(
        code="NMR_NUC_119SN",
        label="119Sn",
        description="119Sn",
    )

    nmr_nuc_195pt = VocabularyTerm(
        code="NMR_NUC_195PT",
        label="195Pt",
        description="195Pt",
    )

    nmr_nuc_other = VocabularyTerm(
        code="NMR_NUC_OTHER",
        label="Other Nucleus  (please specify in comments)",
        description="Other Nucleus  (please specify in comments)",
    )


class NmrSolvents(VocabularyType):
    defs = VocabularyTypeDef(
        code="NMR_SOLVENTS",
        description="NMR Solvents",
        prev_versions=["NMR_SOLVENTS:v0"],
    )

    nmr_sol_acetone_d6 = VocabularyTerm(
        code="NMR_SOL_ACETONE_D6",
        label="Acetone-d6",
        description="Deuterated Acetone",
    )

    nmr_sol_c6d5cl = VocabularyTerm(
        code="NMR_SOL_C6D5CL",
        label="C6D6Cl",
        description="Deuterated Chlorobenzene",
    )

    nmr_sol_c6d6 = VocabularyTerm(
        code="NMR_SOL_C6D6",
        label="C6D6",
        description="Deuterated Benzene",
    )

    nmr_sol_cd2cl2 = VocabularyTerm(
        code="NMR_SOL_CD2CL2",
        label="CD2Cl2",
        description="Deuterated Dichloromethane",
    )

    nmr_sol_cd3cn = VocabularyTerm(
        code="NMR_SOL_CD3CN",
        label="CD3CN",
        description="Deuterated Acetonitrile",
    )

    nmr_sol_cd3od = VocabularyTerm(
        code="NMR_SOL_CD3OD",
        label="CD3OD",
        description="Deuterated Methanol",
    )

    nmr_sol_cdcl3 = VocabularyTerm(
        code="NMR_SOL_CDCL3",
        label="CDCl3",
        description="Deuterated Chloroform",
    )

    nmr_sol_d2o = VocabularyTerm(
        code="NMR_SOL_D2O",
        label="D2O",
        description="Deuterium Oxide",
    )

    nmr_sol_dmso_d6 = VocabularyTerm(
        code="NMR_SOL_DMSO_D6",
        label="DMSO-d6",
        description="Deuterated Dimethylsulfoxide",
    )

    nmr_sol_other = VocabularyTerm(
        code="NMR_SOL_OTHER",
        label="Other Solvent (please specify in comments)",
        description="Other Solvent (please specify in comments)",
    )

    nmr_sol_tfe_d3 = VocabularyTerm(
        code="NMR_SOL_TFE_D3",
        label="Trifluoroethanol-d3",
        description="Deuterated Trifluoroethanol",
    )

    nmr_sol_thf_d8 = VocabularyTerm(
        code="NMR_SOL_THF-D8",
        label="THF-d8",
        description="Deuterated Tetrahydrofuran",
    )

    nmr_sol_toluene_d8 = VocabularyTerm(
        code="NMR_SOL_TOLUENE_D8",
        label="Toluene-d8",
        description="Deuterated Toluene",
    )


class NmrExperimentTypes(VocabularyType):
    defs = VocabularyTypeDef(
        code="NMR_EXPERIMENT_TYPES",
        description="NMR Experiments",
        prev_versions=["NMR_EXPERIMENT_TYPES:v0"],
    )

    nmr_exp_cosy = VocabularyTerm(
        code="NMR_EXP_COSY",
        label="COSY (2D)",
        description="COSY (2D)",
    )

    nmr_exp_cp_mas = VocabularyTerm(
        code="NMR_EXP_CP_MAS",
        label="CP/MAS (1D, solid state)",
        description="CP/MAS (1D, solid state)",
    )

    nmr_exp_dept = VocabularyTerm(
        code="NMR_EXP_DEPT",
        label="DEPT (1D)",
        description="DEPT (1D)",
    )

    nmr_exp_hmbc = VocabularyTerm(
        code="NMR_EXP_HMBC",
        label="HMBC (2D)",
        description="HMBC (2D)",
    )

    nmr_exp_hmqc = VocabularyTerm(
        code="NMR_EXP_HMQC",
        label="HMQC (2D)",
        description="HMQC (2D)",
    )

    nmr_exp_hsqc = VocabularyTerm(
        code="NMR_EXP_HSQC",
        label="HSQC (2D)",
        description="HSQC (2D)",
    )

    nmr_exp_ir = VocabularyTerm(
        code="NMR_EXP_IR",
        label="Inversion Recovery (T1 Relaxation)",
        description="Inversion Recovery (T1 Relaxation)",
    )

    nmr_exp_noesy = VocabularyTerm(
        code="NMR_EXP_NOESY",
        label="NOESY (2D)",
        description="NOESY (2D)",
    )

    nmr_exp_other = VocabularyTerm(
        code="NMR_EXP_OTHER",
        label="Other Experiment (please specify in comments)",
        description="Other Experiment (please specify in comments)",
    )

    nmr_exp_roesy = VocabularyTerm(
        code="NMR_EXP_ROESY",
        label="ROESY (2D)",
        description="ROESY (2D)",
    )

    nmr_exp_spin_echo = VocabularyTerm(
        code="NMR_EXP_SPIN_ECHO",
        label="Spin Echo (T2 Relaxation)",
        description="Spin Echo (T2 Relaxation)",
    )

    nmr_exp_standard = VocabularyTerm(
        code="NMR_EXP_STANDARD",
        label="Standard (1D)",
        description="Standard (1D)",
    )

    nmr_exp_tocsy = VocabularyTerm(
        code="NMR_EXP_TOCSY",
        label="TOCSY (2D)",
        description="TOCSY (2D)",
    )


class FCGLoadingProgram(VocabularyType):
    defs = VocabularyTypeDef(
        code="FCG_LOADING_PROGRAM",
        description="Loading programs for fatigue crack growth tests, specifying the "
        "controlled force or stress intensity parameters and their variation.",
        prev_versions=["FCG_STEP_TYPE:v0"],
    )

    delta_f_const = VocabularyTerm(
        code="DELTA_F_CONST",
        label="Constant force range",
        description="The applied force range is held constant during cyclic loading.",
    )

    delta_k_const = VocabularyTerm(
        code="DELTA_K_CONST",
        label="Constant stress intensity factor range",
        description="The stress intensity factor range is held constant during cyclic loading.",
    )

    delta_k_decr_kmax_const = VocabularyTerm(
        code="DELTA_K_DECR_KMAX_CONST",
        label="Decreasing stress intensity range at constant maximum",
        description="The stress intensity factor range is decreased while the maximum "
        "stress intensity factor is held constant.",
    )

    delta_k_decr_kmean_const = VocabularyTerm(
        code="DELTA_K_DECR_KMEAN_CONST",
        label="Decreasing stress intensity range at constant mean",
        description="The stress intensity factor range is decreased while the mean stress "
        "intensity factor is held constant.",
    )

    delta_k_decr_r_const = VocabularyTerm(
        code="DELTA_K_DECR_R_CONST",
        label="Decreasing stress intensity range at constant R-ratio",
        description="The stress intensity factor range is decreased while the ratio of "
        "minimum to maximum loading is held constant.",
    )

    delta_k_incr_kmax_const = VocabularyTerm(
        code="DELTA_K_INCR_KMAX_CONST",
        label="Increasing stress intensity range at constant maximum",
        description="The stress intensity factor range is increased while the maximum "
        "stress intensity factor is held constant.",
    )

    delta_k_incr_kmean_const = VocabularyTerm(
        code="DELTA_K_INCR_KMEAN_CONST",
        label="Increasing stress intensity range at constant mean",
        description="The stress intensity factor range is increased while the mean stress "
        "intensity factor is held constant.",
    )

    delta_k_incr_r_const = VocabularyTerm(
        code="DELTA_K_INCR_R_CONST",
        label="Increasing stress intensity range at constant R-ratio",
        description="The stress intensity factor range is increased while the ratio of "
        "minimum to maximum loading is held constant.",
    )


class LaserType(VocabularyType):
    defs = VocabularyTypeDef(
        code="LASER_TYPE",
        description="Laser type",
        prev_versions=["LASER_TYPE:v0"],
    )

    diode_mono = VocabularyTerm(
        code="DIODE_MONO",
        label="Monolithic laser diode",
        description="Single laser diode",
    )

    diode_pumped_cw = VocabularyTerm(
        code="DIODE_PUMPED_CW",
        label="DPSS Continuous Wave",
        description="Diode-pumped solid state laser continuous wave mode only",
    )

    diode_pumped_pulsed = VocabularyTerm(
        code="DIODE_PUMPED_PULSED",
        label="DPSS Pulsed",
        description="Diode-pumped solid state laser with pulse mode",
    )

    diode_tunable = VocabularyTerm(
        code="DIODE_TUNABLE",
        label="Tunable Diode",
        description="Tunable laser diode (e.g., TDLAS)",
    )

    dye_cw = VocabularyTerm(
        code="DYE_CW",
        label="Continuous Wave Dye Laser",
        description="Dye laser in continuous wave mode only",
    )

    dye_pulsed = VocabularyTerm(
        code="DYE_PULSED",
        label="Pulsed Dye Laser",
        description="Dye laser with pulse mode",
    )

    flash_pumped = VocabularyTerm(
        code="FLASH_PUMPED",
        label="Flash-Pumped Laser",
        description="Classic flash-pumped laser",
    )

    gas = VocabularyTerm(
        code="GAS",
        label="Gas Laser",
        description="Gas discharge laser (e.g., CO2, Argon ion, TEA nitrogen, etc.)",
    )

    opo = VocabularyTerm(
        code="OPO",
        label="OPO Laser",
        description="Optical parameter oscillator (OPO) laser",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other type",
        description="Other uncommon laser types (please specify in comments)",
    )

    qcl = VocabularyTerm(
        code="QCL",
        label="QCL",
        description="Quantum cascade laser",
    )


class DetectorType(VocabularyType):
    defs = VocabularyTypeDef(
        code="DETECTOR_TYPE",
        description="Detector Type",
        prev_versions=["DETECTOR_TYPE:v0"],
    )

    fid = VocabularyTerm(
        code="FID",
        label="FID",
        description="Flame Ionization Detector",
    )

    ecd = VocabularyTerm(
        code="ECD",
        label="ECD",
        description="Electron Capture Detector",
    )

    ms_ms = VocabularyTerm(
        code="MSMS",
        label="MS/MS",
        description="Tandem Mass Spectrometer",
    )

    dad = VocabularyTerm(
        code="DAD",
        label="DAD",
        description="Diode Array Detector",
    )

    uv = VocabularyTerm(
        code="UV",
        label="UV",
        description="Ultraviolet Absorbance Detector",
    )

    qtof = VocabularyTerm(
        code="QTOF",
        label="Quadrupol-Time Of Flight Alternative",
        description="Quadrupole Time-of-Flight Mass Spectrometer",
    )

    q = VocabularyTerm(
        code="Q",
        label="Quadrupol",
        description="Quadrupol",
    )

    qqq = VocabularyTerm(
        code="QQQ",
        label="Triple Quad",
        description="Triple Quad",
    )

    qtof_alt = VocabularyTerm(
        code="QTOF_ALT",
        label="Quadrupol-Time Of Flight Alternative",
        description="Quadrupol-Time Of Flight Alternative",
    )

    tof = VocabularyTerm(
        code="TOF",
        label="Time Of Flight",
        description="Time Of Flight",
    )

    fld = VocabularyTerm(
        code="FLD",
        label="FLD",
        description="Fluorescence Detector",
    )


class MassSpecType(VocabularyType):
    defs = VocabularyTypeDef(
        code="MASS_SPEC_TYPE",
        description="Mass Spec Type",
        prev_versions=["MASS_SPEC_TYPE:v0"],
    )

    icp = VocabularyTerm(
        code="ICP",
        label="ICP",
        description="ICP",
    )

    maldi = VocabularyTerm(
        code="MALDI",
        label="MALDI",
        description="MALDI",
    )

    q = VocabularyTerm(
        code="Q",
        label="Quadrupol",
        description="Quadrupol",
    )

    qqq = VocabularyTerm(
        code="QQQ",
        label="Triple Quad",
        description="Triple Quad",
    )

    qtof = VocabularyTerm(
        code="QTOF",
        label="Quadrupol-Time Of Flight",
        description="Quadrupol-Time Of Flight",
    )

    tof = VocabularyTerm(
        code="TOF",
        label="Time Of Flight",
        description="Time Of Flight",
    )

    trap = VocabularyTerm(
        code="TRAP",
        label="Orbitrap",
        description="Orbitrap",
    )


class IonizationType(VocabularyType):
    defs = VocabularyTypeDef(
        code="IONIZATION_TYPE",
        description="Ionization Type",
        prev_versions=["IONIZATION_TYPE:v0"],
    )

    esi = VocabularyTerm(
        code="ESI",
        label="ESI",
        description="Electrospray Ionization",
    )

    ei = VocabularyTerm(
        code="EI",
        label="EI",
        description="Electron Impact Ionization",
    )

    ci = VocabularyTerm(
        code="CI",
        label="CI",
        description="Chemical Ionization",
    )

    apci = VocabularyTerm(
        code="APCI",
        label="APCI",
        description="Athmospheric Pressure Chemical Ionization",
    )


class ChromatographyType(VocabularyType):
    defs = VocabularyTypeDef(
        code="CHROMATOGRAPHY_TYPE",
        description="Separator Type",
        prev_versions=["CHROMATOGRAPHY_TYPE:v0"],
    )

    lc = VocabularyTerm(
        code="LC",
        label="LC",
        description="Liquid Chromatography",
    )

    hplc = VocabularyTerm(
        code="HPLC",
        label="HPLC",
        description="High-Performance Liquid Chromatography",
    )

    uplc = VocabularyTerm(
        code="UPLC",
        label="UPLC",
        description="Ultra-High-Performance Liquid Chromatography",
    )

    gc = VocabularyTerm(
        code="GC",
        label="GC",
        description="Gas Chromatography",
    )

    sfc = VocabularyTerm(
        code="SFC",
        label="SFC",
        description="Supercritical Fluid Chromatography",
    )

    ic = VocabularyTerm(
        code="IC",
        label="IC",
        description="Ion Chromatography",
    )

    none = VocabularyTerm(
        code="NONE",
        label="none",
        description="Without Chromatography",
    )


class TestingMachineDriveType(VocabularyType):
    defs = VocabularyTypeDef(
        code="TESTING_MACHINE_DRIVE_TYPE",
        description="Type of testing machine",
        prev_versions=["TESTING_MACHINE_DRIVE_TYPE:v0"],
    )

    electrodynamic = VocabularyTerm(
        code="ELECTRODYNAMIC",
        label="Electrodynamic",
        description="Electrodynamic",
    )

    electrodynamic_resonance = VocabularyTerm(
        code="ELECTRODYNAMIC_RESONANCE",
        label="Electrodynamic (resonance)",
        description="Electrodynamic (resonance)",
    )

    electromechanic = VocabularyTerm(
        code="ELECTROMECHANIC",
        label="Electromechanic",
        description="Electromechanik",
    )

    electromechanic_resonance = VocabularyTerm(
        code="ELECTROMECHANIC_RESONANCE",
        label="Electromechanic (resonance)",
        description="Electromechanic (resonance)",
    )

    servohydraulic = VocabularyTerm(
        code="SERVOHYDRAULIC",
        label="Servohydraulic",
        description="Servohydraulic",
    )

    servohydraulic_resonance = VocabularyTerm(
        code="SERVOHYDRAULIC_RESONANCE",
        label="Servohydraulic (resonance)",
        description="Servohydraulic (resonance)",
    )


class TestingMachineLoadType(VocabularyType):
    defs = VocabularyTypeDef(
        code="TESTING_MACHINE_LOAD_TYPE",
        description="Testing machine load type",
        prev_versions=["TESTING_MACHINE_LOAD_TYPE:v0"],
    )

    axial = VocabularyTerm(
        code="AXIAL",
        label="Axial",
        description="Axial",
    )

    combined_axal_torsion = VocabularyTerm(
        code="COMBINED_AXAL_TORSION",
        label="Combined axial-torsion",
        description="Combined axial-torsion",
    )

    rotating_bending = VocabularyTerm(
        code="ROTATING_BENDING",
        label="Rotating bending",
        description="Rotating bending",
    )

    torsion = VocabularyTerm(
        code="TORSION",
        label="Torsion",
        description="Torsion",
    )


class LoadFrameOrientation(VocabularyType):
    defs = VocabularyTypeDef(
        code="LOAD_FRAME_ORIENTATION",
        description="Load Frame Orientation",
        prev_versions=["LOAD_FRAME_ORIENTATION:v0"],
    )

    hor = VocabularyTerm(
        code="HOR",
        label="Horizontal",
        description="Horizontal",
    )

    vert = VocabularyTerm(
        code="VERT",
        label="Vertical",
        description="Vertical",
    )


class OpticalSpectrometerType(VocabularyType):
    defs = VocabularyTypeDef(
        code="OPTICAL_SPECTROMETER_TYPE",
        description="Optical spectrometer type",
        prev_versions=["OPTICAL_SPECTROMETER_TYPE:v0"],
    )

    czerny_turner = VocabularyTerm(
        code="CZERNY_TURNER",
        label="Czerny-Turner Spectrometer",
        description="Spectrometers with stationary or movable 1D dispersion unit (e.g., prism, grating, etc.)",
    )

    echelle = VocabularyTerm(
        code="ECHELLE",
        label="Echelle Spectrometer",
        description="2D spectrometer with an Echelle or Echelon grating",
    )

    interferometric = VocabularyTerm(
        code="INTERFEROMETRIC",
        label="Interferometric Spectrometer",
        description="Spectrometes based on interferometry in Fourier domain (e.g., FTIR, SHS)",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other Spectrometer Types",
        description="Uncommon spectrometer types (please specify in comments)",
    )


class SampleHolderMaterial(VocabularyType):
    defs = VocabularyTypeDef(
        code="SAMPLE_HOLDER_MATERIAL",
        description="Material of the sample holder",
        prev_versions=["SAMPLE_HOLDER_MATERIAL:v0"],
    )

    sam_hol_mat_glass = VocabularyTerm(
        code="SAM_HOL_MAT_GLASS",
        label="Glass (Borosilicate)",
        description="Borosilicate glass",
    )

    sam_hol_mat_kapton = VocabularyTerm(
        code="SAM_HOL_MAT_KAPTON",
        label="Kapton",
        description="Kapton",
    )

    sam_hol_mat_pc = VocabularyTerm(
        code="SAM_HOL_MAT_PC",
        label="Polycarbonate",
        description="Polycarbonate",
    )

    sam_hol_mat_ptfe = VocabularyTerm(
        code="SAM_HOL_MAT_PTFE",
        label="PTFE",
        description="Polytetrafluoroethylene",
    )

    sam_hol_mat_quartz = VocabularyTerm(
        code="SAM_HOL_MAT_QUARTZ",
        label="Glass (Quartz)",
        description="Quartz glass",
    )

    sam_hol_mat_smt = VocabularyTerm(
        code="SAM_HOL_MAT_SMT",
        label="Scotch Magic Tape",
        description="Scotch Magic Tape",
    )

    sam_hol_mat_none = VocabularyTerm(
        code="SAM_HOL_MAT_NONE",
        label="None",
        description="None",
    )


class FixingTechnique(VocabularyType):
    defs = VocabularyTypeDef(
        code="FIXING_TECHNIQUE",
        description="Technique used to fix a test piece in its holder",
        prev_versions=["CREEP_TEST_FIXING_TECHNIQUE:v0"],
    )

    threaded = VocabularyTerm(
        code="THREADED",
        label="Threaded",
        description="threaded",
    )

    button_head = VocabularyTerm(
        code="BUTTON_HEAD",
        label="Button-head",
        description="Button-head",
    )

    other_specify = VocabularyTerm(
        code="OTHER_SPECIFY",
        label="Other (specify)",
        description="Other (specify)",
    )


class FlashLampShape(VocabularyType):
    defs = VocabularyTypeDef(
        code="FLASH_LAMP_SHAPE",
        description="Shape of a flash lamp",
        prev_versions=["FLASH_LAMP_SHAPE:v0"],
    )

    elongated = VocabularyTerm(
        code="ELONGATED",
        label="Elongated",
        description="Elongated",
    )

    ring = VocabularyTerm(
        code="RING",
        label="Ring",
        description="Ring",
    )

    round = VocabularyTerm(
        code="ROUND",
        label="Round",
        description="Round",
    )


class AccuracyClassVde0410(VocabularyType):
    defs = VocabularyTypeDef(
        code="ACCURACY_CLASS_VDE0410",
        description="Accuracy classes according to VDE 0410",
        prev_versions=["ACCURACY_CLASS_VDE0410:v0"],
    )

    accuracy_0_1 = VocabularyTerm(
        code="ACCURACY_0.1",
        label="Accuracy Class 0,1 (0,1 % Fullscale)",
        description="Accuracy Class 0,1 (0,1 % Fullscale)",
    )

    accuracy_0_2 = VocabularyTerm(
        code="ACCURACY_0.2",
        label="Accuracy Class 0,2 (0,2 % Fullscale)",
        description="Accuracy Class 0,2 (0,2 % Fullscale)",
    )

    accuracy_0_5 = VocabularyTerm(
        code="ACCURACY_0.5",
        label="Accuracy Class 0,5 (0,5 % Fullscale)",
        description="Accuracy Class 0,5 (0,5 % Fullscale)",
    )

    accuracy_1 = VocabularyTerm(
        code="ACCURACY_1",
        label="Accuracy Class 1 (1 % Fullscale)",
        description="Accuracy Class 1 (1 % Fullscale)",
    )

    accuracy_1_5 = VocabularyTerm(
        code="ACCURACY_1.5",
        label="Accuracy Class 1,5 (1,5 % Fullscale)",
        description="Accuracy Class 1,5 (1,5 % Fullscale)",
    )

    accuracy_2_5 = VocabularyTerm(
        code="ACCURACY_2.5",
        label="Accuracy Class 2,5 (2,5 % Fullscale)",
        description="Accuracy Class 2,5 (2,5 % Fullscale)",
    )

    accuracy_5 = VocabularyTerm(
        code="ACCURACY_5",
        label="Accuracy Class 5 (5 % Fullscale)",
        description="Accuracy Class 5 (5 % Fullscale)",
    )


class RtdType(VocabularyType):
    defs = VocabularyTypeDef(
        code="RTD_TYPE",
        description="Types of resistance temperature detectors (RTD)",
        prev_versions=["RTD_TYPE:v0"],
    )

    ni500 = VocabularyTerm(
        code="NI500",
        label="Ni500",
        description="Ni500",
    )

    ni1000 = VocabularyTerm(
        code="NI1000",
        label="Ni1000",
        description="Ni1000",
    )

    ni1000tk5000 = VocabularyTerm(
        code="NI1000TK5000",
        label="Ni1000TK5000",
        description="Ni1000TK5000",
    )

    ntc1_8kohm = VocabularyTerm(
        code="NTC1.8KOHM",
        label="NTC 1.8kOhm",
        description="NTC1.8kOhm",
    )

    ntc1kohm = VocabularyTerm(
        code="NTC1KOHM",
        label="NTC 1kOhm",
        description="NTC 1kOhm",
    )

    ntc5kohm = VocabularyTerm(
        code="NTC5KOHM",
        label="NTC 5kOhm",
        description="NTC 5kOhm",
    )

    ntc10kohm = VocabularyTerm(
        code="NTC10KOHM",
        label="NTC 10kOhm",
        description="NTC 10kOhm",
    )

    ntc20kohm = VocabularyTerm(
        code="NTC20KOHM",
        label="NTC 20kOhm",
        description="NTC 20kOhm",
    )

    ntc50kohm = VocabularyTerm(
        code="NTC50KOHM",
        label="NTC 50kOhm",
        description="NTC 50kOhm",
    )

    pt100 = VocabularyTerm(
        code="PT100",
        label="Pt100",
        description="Pt100",
    )

    pt500 = VocabularyTerm(
        code="PT500",
        label="Pt500",
        description="Pt500",
    )

    pt1000 = VocabularyTerm(
        code="PT1000",
        label="Pt1000",
        description="Pt1000",
    )

    pt2000 = VocabularyTerm(
        code="PT2000",
        label="Pt2000",
        description="Pt2000",
    )


class RtdAccuracyClass(VocabularyType):
    defs = VocabularyTypeDef(
        code="RTD_ACCURACY_CLASS",
        description="Accuracy classes of resistance temperature detectors (RTD)",
        prev_versions=["RTD_ACCURACY_CLASS:v0"],
    )

    _1_3 = VocabularyTerm(
        code="1_3",
        label="Class 1/3 DIN",
        description="Class 1/3 DIN",
    )

    a = VocabularyTerm(
        code="A",
        label="Class A",
        description="Class A",
    )

    aa = VocabularyTerm(
        code="AA",
        label="Class AA",
        description="Class AA",
    )

    b = VocabularyTerm(
        code="B",
        label="Class B",
        description="Class B",
    )

    din_1_10 = VocabularyTerm(
        code="DIN_1_10",
        label="Class 1/10 DIN",
        description="Class 1/10 DIN",
    )


class InsulationMaterial(VocabularyType):
    defs = VocabularyTypeDef(
        code="INSULATION_MATERIAL",
        description="Insulation material of a sensor or its cable",
        prev_versions=["RTD_INSULATION_MATERIAL:v0"],
    )

    glas_silk = VocabularyTerm(
        code="GLAS_SILK",
        label="Glass Silk",
        description="Glass Silk",
    )

    pfa = VocabularyTerm(
        code="PFA",
        label="Perfluoralkoxylalkan",
        description="Perfluoralkoxylalkan",
    )

    ptfe = VocabularyTerm(
        code="PTFE",
        label="Polytetrafluorethylen",
        description="Polytetrafluorethylen",
    )

    silicone = VocabularyTerm(
        code="SILICONE",
        label="Silicone",
        description="Silicone",
    )


class RtdConnectionType(VocabularyType):
    defs = VocabularyTypeDef(
        code="RTD_CONNECTION_TYPE",
        description="Wire connection types of resistance temperature detectors (RTD)",
        prev_versions=["RTD_CONNECTION_TYPE:v0"],
    )

    _2_wire = VocabularyTerm(
        code="2_WIRE",
        label="2-Wire",
        description="2-Wire",
    )

    _3_wire = VocabularyTerm(
        code="3_WIRE",
        label="3-Wire",
        description="3-Wire",
    )

    _4_wire = VocabularyTerm(
        code="4_WIRE",
        label="4-Wire",
        description="4-Wire",
    )


class ThermocoupleType(VocabularyType):
    defs = VocabularyTypeDef(
        code="THERMOCOUPLE_TYPE",
        description="Thermocouple types",
        prev_versions=["THERMOCOUPLE_TYPE:v0"],
    )

    a = VocabularyTerm(
        code="A",
        label="Type A (W5Re-W20Re)",
        description="Type A (W5Re-W20Re)",
    )

    b = VocabularyTerm(
        code="B",
        label="Type B (Pt30Rh-Pt6Rh)",
        description="Type B (Pt30Rh-Pt6Rh)",
    )

    c = VocabularyTerm(
        code="C",
        label="Type C (W5Re-W26Re)",
        description="Type C (W5Re-W26Re)",
    )

    e = VocabularyTerm(
        code="E",
        label="Type E (NiCr-CuNi)",
        description="Type E (NiCr-CuNi)",
    )

    j = VocabularyTerm(
        code="J",
        label="Type J (Fe-CuNi)",
        description="Type J (Fe-CuNi)",
    )

    k = VocabularyTerm(
        code="K",
        label="Type K (NiCr-Ni)",
        description="Type K (NiCr-Ni)",
    )

    n = VocabularyTerm(
        code="N",
        label="Type N (NiCrSi-NiSi)",
        description="Type N (NiCrSi-NiSi)",
    )

    r = VocabularyTerm(
        code="R",
        label="Type R (Pt13Rh-Pt)",
        description="Type R (Pt13Rh-Pt)",
    )

    s = VocabularyTerm(
        code="S",
        label="Type S (Pt10Rh-Pt)",
        description="Type S (Pt10Rh-Pt)",
    )

    t = VocabularyTerm(
        code="T",
        label="Type T (Cu-CuNi)",
        description="Type T (Cu-CuNi)",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="Other (specify)",
        description="Other (specify)",
    )
