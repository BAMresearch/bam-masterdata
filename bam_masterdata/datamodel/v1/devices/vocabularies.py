from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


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


class OperatingSystem(VocabularyType):
    defs = VocabularyTypeDef(
        code="OPERATING_SYSTEM",
        description="Operating System (OS)",
        prev_versions=["OPERATING_SYSTEM:v0"],
    )

    debian_11_bullseye = VocabularyTerm(
        code="DEBIAN_11_BULLSEYE",
        label="Debian GNU/Linux 11 (bullseye)",
        description="Debian website",
    )

    debian_12_bookworm = VocabularyTerm(
        code="DEBIAN_12_BOOKWORM",
        label="Debian GNU/Linux 12 (bookworm)",
        description="Debian website",
    )

    rhel_8_10_ootpa = VocabularyTerm(
        code="RHEL_8_10_OOTPA",
        label="Red Hat Enterprise Linux 8.10 (Ootpa)",
        description="RHEL website",
    )

    rhel_9_3_plow = VocabularyTerm(
        code="RHEL_9_3_PLOW",
        label="Red Hat Enterprise Linux 9.3 (Plow)",
        description="RHEL website",
    )

    suse_sles_15_sp5 = VocabularyTerm(
        code="SUSE_SLES_15_SP5",
        label="SUSE Linux Enterprise Server 15 SP5",
        description="SLES website",
    )

    ubuntu_22_04_4 = VocabularyTerm(
        code="UBUNTU_22_04_4",
        label="Ubuntu 22.04.4 LTS",
        description="Ubuntu website",
    )

    windows_11_ent = VocabularyTerm(
        code="WINDOWS_11_ENT",
        label="Windows 11 Enterprise",
        description="Windows website",
    )


class QueuingSystem(VocabularyType):
    defs = VocabularyTypeDef(
        code="QUEUING_SYSTEM",
        description="Queuing System used by HPC",
        prev_versions=["QUEUING_SYSTEM:v0"],
    )

    open_pbs = VocabularyTerm(
        code="OPEN_PBS",
        label="openPBS",
        description="openPBS documentation",
    )

    oracle_ge = VocabularyTerm(
        code="ORACLE_GE",
        label="Oracle Grid Engine",
        description="Oracle Grid Engine documentation",
    )

    pbs_pro = VocabularyTerm(
        code="PBS_PRO",
        label="PBS Pro",
        description="PBS Pro documentation",
    )

    slurm = VocabularyTerm(
        code="SLURM",
        label="SLURM",
        description="SLURM documentation",
    )

    torque = VocabularyTerm(
        code="TORQUE",
        label="TORQUE",
        description="TORQUE documentation",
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
