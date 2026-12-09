# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Measurement*
# ├── MicroscopyFractureSurface
# ├── ImagingMeasurement
# │   ├── VideoRecording
# │   └── ImageSeries
# ├── ProfileScan
# ├── LaserDiffPSD
# ├── MSBatch
# ├── FTIR
# ├── DLS
# ├── DCPD
# ├── SIMS
# ├── NMR
# ├── ThermographicMeasurement
# ├── ElectronMicroscopy
# │   ├── SEM
# │   └── TEM
# ├── XRD
# │   └── PowderXRD
# ├── UVVis
# ├── SAXSMeasurement
# │   └── MouseMeasurement
# └── ThermalAnalysis
#     ├── DSC
#     └── TGA
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.activities import Measurement
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class MicroscopyFractureSurface(Measurement):
    defs = ObjectTypeDef(
        code="MICROSCOPY_FRACTURE_SURFACE",
        description="A MicroscopyFractureSurface is a measurement that determines a "
        "crack length optically on the fracture surface of a fatigue crack "
        "growth (FCG) specimen.",
        generated_code_prefix="MIC_FRAC_SURF",
        prev_versions=[
            "EXPERIMENTAL_STEP.MICROSCOPY_FCG_FRACTURE_SURFACE_CRACKLENGTH:v0"
        ],
    )

    fcg_fracture_surface_crack_length_type = PropertyTypeAssignment(
        code="FCG_FRACTURE_SURFACE_CRACK_LENGTH_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MICROSCOPY_FCG_CRACKLENGTH_TYPE",
        property_label="Type of crack length measured on fracture surface",
        description="Type of Cracklength measured on Fracture Surface",
        mandatory=False,
        section="Microscopy Fracture Surface Details",
        prev_versions=["MIC_FCG_FRACSURF_CRACKLENGTH_TYPE:v0"],
    )

    fcg_fracture_surface_crack_length_millimeter = PropertyTypeAssignment(
        code="FCG_FRACTURE_SURFACE_CRACK_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Crack length measured on fracture surface",
        units="millimeter",
        description="Value of Cracklength measured on Fracture Surface [mm]",
        mandatory=False,
        section="Microscopy Fracture Surface Details",
        prev_versions=["MIC_FCG_FRACSURF_CRACKLENGTH_VALUE:v0"],
    )

    fcg_fracture_surface_n_cycles = PropertyTypeAssignment(
        code="FCG_FRACTURE_SURFACE_N_CYCLES",
        data_type="INTEGER",
        property_label="Cycle count corresponding to the crack length on fracture surface",
        description="Cycle Count corresponding with Cracklength measured on Fracture "
        "Surface",
        mandatory=False,
        section="Microscopy Fracture Surface Details",
        prev_versions=["MIC_FCG_FRACSURF_CRACKLENGTH_CYCLES:v0"],
    )


class ImagingMeasurement(Measurement):
    defs = ObjectTypeDef(
        code="IMAGING_MEASUREMENT",
        description="An ImagingMeasurement is a measurement that records one or more images, "
        "such as still images or video.",
        generated_code_prefix="IMAGING",
    )

    # Moved up from ImageSeries and VideoRecording (same v0 codes in both).
    image_horizontal_resolution_pixels = PropertyTypeAssignment(
        code="IMAGE_HORIZONTAL_RESOLUTION_PIXELS",
        data_type="INTEGER",
        property_label="Horizontal resolution",
        units="pixels",
        description="Horizontal resolution of the images in pixels.",
        mandatory=False,
        section="Imaging Details",
        prev_versions=["IMAGE_HORIZONTAL_RESOLUTION:v0"],
    )

    image_vertical_resolution_pixels = PropertyTypeAssignment(
        code="IMAGE_VERTICAL_RESOLUTION_PIXELS",
        data_type="INTEGER",
        property_label="Vertical resolution",
        units="pixels",
        description="Vertical resolution of the images in pixels.",
        mandatory=False,
        section="Imaging Details",
        prev_versions=["IMAGE_VERTICAL_RESOLUTION:v0"],
    )


class VideoRecording(ImagingMeasurement):
    defs = ObjectTypeDef(
        code="VIDEO_RECORDING",
        description="A VideoRecording is a measurement that records a sequence of "
        "images as a video.",
        generated_code_prefix="VIDEO_REC",
        prev_versions=["EXPERIMENTAL_STEP.VIDEO_RECORDING:v0"],
    )

    video_frame_rate = PropertyTypeAssignment(
        code="VIDEO_FRAME_RATE",
        data_type="INTEGER",
        property_label="Average video frame rate (frames per second)",
        description="Average video framerate [frames per second]",
        mandatory=False,
        section="Video Recording Details",
        prev_versions=["VIDEO_FRAME_PER_SECONDS:v0"],
    )

    video_codec = PropertyTypeAssignment(
        code="VIDEO_CODEC",
        data_type="VARCHAR",
        property_label="Video codec used during recording",
        description="Video codec used during recording (if applicable)",
        mandatory=False,
        section="Video Recording Details",
        prev_versions=["VIDEO_CODEC:v0"],
    )

    video_dynamic_frame_rate = PropertyTypeAssignment(
        code="VIDEO_DYNAMIC_FRAME_RATE",
        data_type="BOOLEAN",
        property_label="Dynamic video frame rate",
        description="Flag to indicate that the video frame rate varies over time",
        mandatory=False,
        section="Video Recording Details",
        prev_versions=["VIDEO_DYNAMIC_FRAMERATE:v0"],
    )

    camera_shutter_mode = PropertyTypeAssignment(
        code="CAMERA_SHUTTER_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CAMERA_SHUTTER_MODE",
        property_label="Shutter mode",
        description="The shutter mode used for video recording",
        mandatory=False,
        section="Video Recording Details",
        prev_versions=["CAMERA_SHUTTER_MODE:v0"],
    )


class ProfileScan(Measurement):
    defs = ObjectTypeDef(
        code="PROFILE_SCAN",
        description="A ProfileScan is a measurement that records a series of 2D line "
        "sensor readings.",
        generated_code_prefix="PROFILE_SCAN",
        prev_versions=["EXPERIMENTAL_STEP.PROFILE_SCAN:v0"],
    )

    n_scan_lines = PropertyTypeAssignment(
        code="N_SCAN_LINES",
        data_type="INTEGER",
        property_label="Scan line count",
        description="Number of individual scan lines recorded",
        mandatory=False,
        section="Profile Scan Details",
        prev_versions=["SCAN_LINE_COUNT:v0"],
    )

    scan_line_resolution_pixels = PropertyTypeAssignment(
        code="SCAN_LINE_RESOLUTION_PIXELS",
        data_type="INTEGER",
        property_label="Scan line resolution",
        units="pixels",
        description="Number of pixels recorded for each scan line",
        mandatory=False,
        section="Profile Scan Details",
        prev_versions=["SCAN_LINE_RESOLUTION:v0"],
    )


class LaserDiffPSD(Measurement):
    defs = ObjectTypeDef(
        code="LASER_DIFF_PSD",
        description="A LaserDiffPSD is a measurement that determines the particle size "
        "distribution (PSD) of a sample by laser diffraction.",
        generated_code_prefix="LD_PSD",
        prev_versions=["EXPERIMENTAL_STEP.LASER_DIFF_PSD_MEASUREMENT:v0"],
    )

    dispersing_medium = PropertyTypeAssignment(
        code="DISPERSING_MEDIUM",
        data_type="VARCHAR",
        property_label="Dispersing medium",
        description="Medium in which the particles are dispersed for the measurement. "
        "Could be a liquid solvent (water, ethanol) or air. If the solvent "
        "contains additional dispersing agent, the respective type and "
        "concentration can also be stored in this field.",
        mandatory=True,
        section="Laser Diffraction PSD Details",
        prev_versions=["DISPERSING_MEDIUM:v0"],
    )

    scattering_model_psd_ld = PropertyTypeAssignment(
        code="SCATTERING_MODEL_PSD_LD",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SCATTERING_MODEL_PSD_LD",
        property_label="Light scattering model",
        description="Light scattering model for the analysis of particle size by laser "
        "diffraction methods according to ISO 13220. Could be Mie or "
        "Fraunhofer, depending on the actual particle size.",
        mandatory=True,
        section="Laser Diffraction PSD Details",
        prev_versions=["SCATTERING_MODEL_PSD_LD:v0"],
    )

    name_optical_parameter_set_sample = PropertyTypeAssignment(
        code="NAME_OPTICAL_PARAMETER_SET_SAMPLE",
        data_type="VARCHAR",
        property_label="Optical parameters designation",
        description="Designation of the dataset of optical parameters of the sample",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["NAME_OPTICAL_PARAMETERSET_SAMPLE:v0"],
    )

    refractive_index_sample = PropertyTypeAssignment(
        code="REFRACTIVE_INDEX_SAMPLE",
        data_type="REAL",
        property_label="Refractive index of sample",
        description="Refractive index of the sample",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["REFRACTIVE_INDEX_SAMPLE:v0"],
    )

    absorption_coefficient_sample = PropertyTypeAssignment(
        code="ABSORPTION_COEFFICIENT_SAMPLE",
        data_type="REAL",
        property_label="Absorption coefficient of sample",
        description="Absorption coefficient of the sample for blue light, if the "
        "measuring device has such a second light source",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["ABSORPTION_COEFF_SAMPLE:v0"],
    )

    refractive_index_blue_sample = PropertyTypeAssignment(
        code="REFRACTIVE_INDEX_BLUE_SAMPLE",
        data_type="REAL",
        property_label="Refractive index for blue light of sample",
        description="Refractive index of the sample for blue light, if the measuring "
        "device has such a second light source",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["REFRACTIVE_INDEX_BLUE_SAMPLE:v0"],
    )

    absorption_coefficient_blue_sample = PropertyTypeAssignment(
        code="ABSORPTION_COEFFICIENT_BLUE_SAMPLE",
        data_type="REAL",
        property_label="Absorption coefficient for blue light of sample",
        description="Absorption coefficient of the sample for blue light",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["ABSORPTION_COEFF_BLUE_SAMPLE:v0"],
    )

    laser_obscuration = PropertyTypeAssignment(
        code="LASER_OBSCURATION",
        data_type="REAL",
        property_label="Laser obscuration",
        description="Laser obscuration",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["LASER_OBSCURATION:v0"],
    )

    laser_transmission = PropertyTypeAssignment(
        code="LASER_TRANSMISSION",
        data_type="REAL",
        property_label="Laser transmission",
        description="Laser transmission",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["LASER_TRANSMISSION:v0"],
    )

    weighted_deviation = PropertyTypeAssignment(
        code="WEIGHTED_DEVIATION",
        data_type="REAL",
        property_label="Weighted deviation of fit",
        description="In the context of fitted data, the weighted deviation describes "
        "how much the individual measurement points deviate from the curve "
        "predicted by the model, taking into account their respective "
        "weights (e.g. uncertainties or relevance).",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["WEIGHTED_DEVIATION:v0"],
    )

    absolute_deviation = PropertyTypeAssignment(
        code="ABSOLUTE_DEVIATION",
        data_type="REAL",
        property_label="Absolute deviation of fit",
        description="The absolute deviation for fitted data describes the sum (or mean "
        "value) of the differences in magnitude between the measured "
        "values and the values predicted by the model without squaring and "
        "without weighting.",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["ABSOLUTE_DEVIATION:v0"],
    )

    d_10_micrometer = PropertyTypeAssignment(
        code="D_10_MICROMETER",
        data_type="REAL",
        property_label="Particle size D_10",
        units="micrometer",
        description="Particle size D_10 in µm",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["D_10_IN_MICROMETERS:v0"],
    )

    d_50_micrometer = PropertyTypeAssignment(
        code="D_50_MICROMETER",
        data_type="REAL",
        property_label="Particle size D_50",
        units="micrometer",
        description="Particle size D_50 in µm",
        mandatory=True,
        section="Laser Diffraction PSD Details",
        prev_versions=["D_50_IN_MICROMETERS:v0"],
    )

    d_90_micrometer = PropertyTypeAssignment(
        code="D_90_MICROMETER",
        data_type="REAL",
        property_label="Particle size D_90",
        units="micrometer",
        description="Particle size D_90 in µm",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["D_90_IN_MICROMETERS:v0"],
    )

    n_modes = PropertyTypeAssignment(
        code="N_MODES",
        data_type="INTEGER",
        property_label="Number of modes",
        description="Number of modes",
        mandatory=False,
        section="Laser Diffraction PSD Details",
        prev_versions=["MODE_COUNT:v0"],
    )

    # v0 properties of EXPERIMENTAL_STEP.LASER_DIFF_PSD_MEASUREMENT not redefined here:
    # SAMPLE_ID: already migrated to v1 Sample (SAMPLE_ID); link the sample via Activity INPUT


class MSBatch(Measurement):
    defs = ObjectTypeDef(
        code="MS_BATCH",
        description="An MSBatch is a measurement that records mass spectrometry (MS) "
        "data for a batch of samples.",
        generated_code_prefix="MS_BATCH",
        prev_versions=["EXPERIMENTAL_STEP.MS_BATCH:v0"],
    )

    ms_resolution = PropertyTypeAssignment(
        code="MS_RESOLUTION",
        data_type="REAL",
        property_label="Resolution",
        description="Approximate mass resolving power (m/Δm). Indicates the ability to "
        "separate two closely spaced m/z peaks; higher values mean better "
        "peak separation. Resolution depends on instrument type and "
        "measured mass.",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_RESOLUTION:v0"],
    )

    ms_intensity_range = PropertyTypeAssignment(
        code="MS_INTENSITY_RANGE",
        data_type="VARCHAR",
        property_label="Intensity range",
        description="Ion intensity range in [min-max]",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_INTENSITY_RANGE:v0"],
    )

    ms_scan_rate_hertz = PropertyTypeAssignment(
        code="MS_SCAN_RATE_HERTZ",
        data_type="REAL",
        property_label="Scan rate",
        units="hertz",
        description="Sample scan rate in [Hz]",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_SCAN_RATE:v0"],
    )

    ms_acquisition_mode = PropertyTypeAssignment(
        code="MS_ACQUISITION_MODE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MS_ACQUISITION_MODE",
        property_label="Acquisition mode",
        description="Aquisition mode",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_ACQUISITION_MODE:v0"],
    )

    ms_ion_polarity = PropertyTypeAssignment(
        code="MS_ION_POLARITY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MS_ION_POLARITY",
        property_label="Polarity",
        description="Ionization Polarity",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_ION_POLARITY:v0"],
    )

    ms_mass_range = PropertyTypeAssignment(
        code="MS_MASS_RANGE",
        data_type="VARCHAR",
        property_label="Mass range",
        description="Sample mass range in [min-max]",
        mandatory=False,
        section="MS Batch Details",
        prev_versions=["MS_MASS_RANGE:v0"],
    )


class FTIR(Measurement):
    defs = ObjectTypeDef(
        code="FTIR",
        description="An FTIR is a measurement that records the infrared spectrum of a "
        "sample by Fourier-transform infrared spectroscopy.",
        generated_code_prefix="FTIR",
        prev_versions=["EXPERIMENTAL_STEP.FTIR:v0"],
    )

    ftir_start_wavenumber_per_centimeter = PropertyTypeAssignment(
        code="FTIR_START_WAVENUMBER_PER_CENTIMETER",
        data_type="REAL",
        property_label="Start Wavenumber",
        units="1/centimeter",
        description="Start Wavenumber [1/cm]",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.START_WAVENUMBER:v0"],
    )

    ftir_end_wavenumber_per_centimeter = PropertyTypeAssignment(
        code="FTIR_END_WAVENUMBER_PER_CENTIMETER",
        data_type="REAL",
        property_label="End Wavenumber",
        units="1/centimeter",
        description="End Wavenumber [1/cm]",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.END_WAVENUMBER:v0"],
    )

    ftir_resolution_per_centimeter = PropertyTypeAssignment(
        code="FTIR_RESOLUTION_PER_CENTIMETER",
        data_type="INTEGER",
        property_label="Resolution",
        units="1/centimeter",
        description="Resolution [1/cm]",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.RESOLUTION:v0"],
    )

    n_scans = PropertyTypeAssignment(
        code="N_SCANS",
        data_type="INTEGER",
        property_label="Number of scans",
        description="Number of scans accumulated for the measurement.",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.SCANS:v0"],
    )

    ftir_accessory = PropertyTypeAssignment(
        code="FTIR_ACCESSORY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FTIR_ACCESSORIES",
        property_label="Accessory",
        description="FTIR Accessory",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.ACCESSORY:v0"],
    )

    ftir_is_flushed = PropertyTypeAssignment(
        code="FTIR_IS_FLUSHED",
        data_type="BOOLEAN",
        property_label="Flushed with Nitrogen",
        description="Flushed with Nitrogen",
        mandatory=False,
        section="FTIR Details",
        prev_versions=["FTIR.IS_FLUSHED:v0"],
    )


class DLS(Measurement):
    defs = ObjectTypeDef(
        code="DLS",
        description="A DLS is a measurement that determines the size distribution and "
        "zeta potential of particles in a dispersion by dynamic and "
        "electrophoretic light scattering.",
        generated_code_prefix="DLS",
        prev_versions=["EXPERIMENTAL_STEP.DLS:v0"],
    )

    # TODO: describes the sample, not the measurement; move to the sample entity once it exists.
    dls_material = PropertyTypeAssignment(
        code="DLS_MATERIAL",
        data_type="VARCHAR",
        property_label="Material Name",
        description="Material Name for DLS Measurement",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.MATERIAL:v0"],
    )

    dls_dispersant = PropertyTypeAssignment(
        code="DLS_DISPERSANT",
        data_type="VARCHAR",
        property_label="Dispersant",
        description="Dispersant for DLS Measurement",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.DISPERSANT:v0"],
    )

    dls_cell_description = PropertyTypeAssignment(
        code="DLS_CELL_DESCRIPTION",
        data_type="VARCHAR",
        property_label="Cell Description",
        description="DLS Cell Description",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.CELLDESCRIPTION:v0"],
    )

    dls_attenuator = PropertyTypeAssignment(
        code="DLS_ATTENUATOR",
        data_type="INTEGER",
        property_label="Attenuator",
        description="Attenuator for DLS Measurement",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.ATTENUATOR:v0"],
    )

    dls_z_average = PropertyTypeAssignment(
        code="DLS_Z_AVERAGE",
        data_type="REAL",
        property_label="Z-Average",
        description="Z-Average",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.ZAVG:v0"],
    )

    dls_pdi = PropertyTypeAssignment(
        code="DLS_PDI",
        data_type="REAL",
        property_label="PDI",
        description="Polydispersity Index",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PDI:v0"],
    )

    dls_zeta_potential_millivolt = PropertyTypeAssignment(
        code="DLS_ZETA_POTENTIAL_MILLIVOLT",
        data_type="REAL",
        property_label="Zeta Potential",
        units="millivolt",
        description="Zeta Potential [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.ZETA:v0"],
    )

    dls_peak1_intensity_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_INTENSITY_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 (Intensity)",
        units="nanometer",
        description="Peak 1 (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1INT:v0"],
    )

    dls_peak1_intensity_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_INTENSITY_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 Width (Intensity)",
        units="nanometer",
        description="Peak 1 Width (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1INTWIDTH:v0"],
    )

    dls_peak1_intensity_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK1_INTENSITY_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 1 Polydispersity (Intensity)",
        description="Peak 1 Polydispersity (Intensity)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1INTPD:v0"],
    )

    dls_peak2_intensity_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_INTENSITY_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 (Intensity)",
        units="nanometer",
        description="Peak 2 (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2INT:v0"],
    )

    dls_peak2_intensity_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_INTENSITY_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 Width (Intensity)",
        units="nanometer",
        description="Peak 2 Width (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2INTWIDTH:v0"],
    )

    dls_peak2_intensity_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK2_INTENSITY_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 2 Polydispersity (Intensity)",
        description="Peak 2 Polydispersity (Intensity)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2INTPD:v0"],
    )

    dls_peak3_intensity_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_INTENSITY_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 (Intensity)",
        units="nanometer",
        description="Peak 3 (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3INT:v0"],
    )

    dls_peak3_intensity_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_INTENSITY_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 Width (Intensity)",
        units="nanometer",
        description="Peak 3 Width (Intensity) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3INTWIDTH:v0"],
    )

    dls_peak3_intensity_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK3_INTENSITY_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 3 Polydispersity (Intensity)",
        description="Peak 3 Polydispersity (Intensity)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3INTPD:v0"],
    )

    dls_peak1_volume_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_VOLUME_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 (Volume)",
        units="nanometer",
        description="Peak 1 (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1VOL:v0"],
    )

    dls_peak1_volume_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_VOLUME_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 Width (Volume)",
        units="nanometer",
        description="Peak 1 Width (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1VOLWIDTH:v0"],
    )

    dls_peak1_volume_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK1_VOLUME_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 1 Polydispersity (Volume)",
        description="Peak 1 Polydispersity (Volume)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1VOLPD:v0"],
    )

    dls_peak2_volume_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_VOLUME_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 (Volume)",
        units="nanometer",
        description="Peak 2 (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2VOL:v0"],
    )

    dls_peak2_volume_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_VOLUME_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 Width (Volume)",
        units="nanometer",
        description="Peak 2 Width (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2VOLWIDTH:v0"],
    )

    dls_peak2_volume_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK2_VOLUME_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 2 Polydispersity (Volume)",
        description="Peak 2 Polydispersity (Volume)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2VOLPD:v0"],
    )

    dls_peak3_volume_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_VOLUME_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 (Volume)",
        units="nanometer",
        description="Peak 3 (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3VOL:v0"],
    )

    dls_peak3_volume_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_VOLUME_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 Width (Volume)",
        units="nanometer",
        description="Peak 3 Width (Volume) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3VOLWIDTH:v0"],
    )

    dls_peak3_volume_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK3_VOLUME_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 3 Polydispersity (Volume)",
        description="Peak 3 Polydispersity (Volume)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3VOLPD:v0"],
    )

    dls_peak1_number_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_NUMBER_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 (Number)",
        units="nanometer",
        description="Peak 1 (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1NUM:v0"],
    )

    dls_peak1_number_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK1_NUMBER_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 1 Width (Number)",
        units="nanometer",
        description="Peak 1 Width (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1NUMWIDTH:v0"],
    )

    dls_peak1_number_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK1_NUMBER_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 1 Polydispersity (Number)",
        description="Peak 1 Polydispersity (Number)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1NUMPD:v0"],
    )

    dls_peak2_number_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_NUMBER_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 (Number)",
        units="nanometer",
        description="Peak 2 (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2NUM:v0"],
    )

    dls_peak2_number_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK2_NUMBER_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 2 Width (Number)",
        units="nanometer",
        description="Peak 2 Width (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2NUMWIDTH:v0"],
    )

    dls_peak2_number_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK2_NUMBER_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 2 Polydispersity (Number)",
        description="Peak 2 Polydispersity (Number)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2NUMPD:v0"],
    )

    dls_peak3_number_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_NUMBER_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 (Number)",
        units="nanometer",
        description="Peak 3 (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3NUM:v0"],
    )

    dls_peak3_number_width_nanometer = PropertyTypeAssignment(
        code="DLS_PEAK3_NUMBER_WIDTH_NANOMETER",
        data_type="REAL",
        property_label="Peak 3 Width (Number)",
        units="nanometer",
        description="Peak 3 Width (Number) [nm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3NUMWIDTH:v0"],
    )

    dls_peak3_number_polydispersity = PropertyTypeAssignment(
        code="DLS_PEAK3_NUMBER_POLYDISPERSITY",
        data_type="REAL",
        property_label="Peak 3 Polydispersity (Number)",
        description="Peak 3 Polydispersity (Number)",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3NUMPD:v0"],
    )

    dls_peak1_zeta_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK1_ZETA_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 1 (Zeta)",
        units="millivolt",
        description="Peak 1 (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1ZETA:v0"],
    )

    dls_peak1_zeta_width_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK1_ZETA_WIDTH_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 1 Width (Zeta)",
        units="millivolt",
        description="Peak 1 Width (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK1ZETAWIDTH:v0"],
    )

    dls_peak2_zeta_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK2_ZETA_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 2 (Zeta)",
        units="millivolt",
        description="Peak 2 (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2ZETA:v0"],
    )

    dls_peak2_zeta_width_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK2_ZETA_WIDTH_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 2 Width (Zeta)",
        units="millivolt",
        description="Peak 2 Width (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK2ZETAWIDTH:v0"],
    )

    dls_peak3_zeta_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK3_ZETA_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 3 (Zeta)",
        units="millivolt",
        description="Peak 3 (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3ZETA:v0"],
    )

    dls_peak3_zeta_width_millivolt = PropertyTypeAssignment(
        code="DLS_PEAK3_ZETA_WIDTH_MILLIVOLT",
        data_type="REAL",
        property_label="Peak 3 Width (Zeta)",
        units="millivolt",
        description="Peak 3 Width (Zetapotential) [mV]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.PK3ZETAWIDTH:v0"],
    )

    dls_analysis_model = PropertyTypeAssignment(
        code="DLS_ANALYSIS_MODEL",
        data_type="VARCHAR",
        property_label="Analysis Model",
        description="Analysis Model",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.ANALYSISMODEL:v0"],
    )

    dls_intercept = PropertyTypeAssignment(
        code="DLS_INTERCEPT",
        data_type="REAL",
        property_label="Measured Intercept",
        description="Measured Intercept",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.INTERCEPT:v0"],
    )

    dls_size_merit = PropertyTypeAssignment(
        code="DLS_SIZE_MERIT",
        data_type="REAL",
        property_label="Size Merit",
        description="Size Merit",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.SIZEMERIT:v0"],
    )

    dls_cumulants_fit_error = PropertyTypeAssignment(
        code="DLS_CUMULANTS_FIT_ERROR",
        data_type="REAL",
        property_label="Cumulants Fit Error",
        description="Cumulants Fit Error",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.CUMULANTSFITERROR:v0"],
    )

    dls_multimodal_fit_error = PropertyTypeAssignment(
        code="DLS_MULTIMODAL_FIT_ERROR",
        data_type="REAL",
        property_label="Multimodal Fit Error",
        description="Multimodal Fit Error",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.MULTIMODALFITERROR:v0"],
    )

    dls_fka_model = PropertyTypeAssignment(
        code="DLS_FKA_MODEL",
        data_type="VARCHAR",
        property_label="Fka Model",
        description="Fka Model",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.FKAMODEL:v0"],
    )

    dls_measured_voltage_volt = PropertyTypeAssignment(
        code="DLS_MEASURED_VOLTAGE_VOLT",
        data_type="REAL",
        property_label="Measured Voltage",
        units="volt",
        description="Measured Voltage [V]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.VOLT:v0"],
    )

    dls_conductivity_millisiemens_per_centimeter = PropertyTypeAssignment(
        code="DLS_CONDUCTIVITY_MILLISIEMENS_PER_CENTIMETER",
        data_type="REAL",
        property_label="Conductivity",
        units="millisiemens/centimeter",
        description="Conductivity [mS/cm]",
        mandatory=False,
        section="DLS Details",
        prev_versions=["DLS.COND:v0"],
    )


class DCPD(Measurement):
    defs = ObjectTypeDef(
        code="DCPD",
        description="A DCPD is a measurement that monitors the crack length in a "
        "specimen from the drop in electrical potential under a direct "
        "current (direct current potential drop method).",
        generated_code_prefix="DCPD",
        prev_versions=["EXPERIMENTAL_STEP.DCPD:v0"],
    )

    dcpd_potential_drop_calibration = PropertyTypeAssignment(
        code="DCPD_POTENTIAL_DROP_CALIBRATION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DCPD_POT_CAL",
        property_label="Potential Drop Calibration",
        description="Potential Drop Calibration",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_POT_DROP_CAL:v0"],
    )

    dcpd_current_ampere = PropertyTypeAssignment(
        code="DCPD_CURRENT_AMPERE",
        data_type="REAL",
        property_label="Current",
        units="ampere",
        description="DCPD Current [A]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_CURRENT:v0"],
    )

    dcpd_initial_crack_length_millimeter = PropertyTypeAssignment(
        code="DCPD_INITIAL_CRACK_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Initial crack length (measured optically)",
        units="millimeter",
        description="Initial Cracklength (measured optically) [mm]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_INITIAL_CRACKLENGTH:v0"],
    )

    dcpd_yzero_fitted_millimeter = PropertyTypeAssignment(
        code="DCPD_YZERO_FITTED_MILLIMETER",
        data_type="REAL",
        property_label="Y0 in Johnson Formula fitted for Notch Geometry",
        units="millimeter",
        description="Y0 in Johnson Formula fitted for Notch Geometry [mm]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_YZERO_FITTED:v0"],
    )

    fem_fit_equation = PropertyTypeAssignment(
        code="FEM_FIT_EQUATION",
        data_type="VARCHAR",
        property_label="Equation of FEM Fit a = f(U)",
        description="Equation of FEM Fit a = f(U)",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["FEM_FIT_EQ:v0"],
    )

    dcpd_proportional_potential = PropertyTypeAssignment(
        code="DCPD_PROPORTIONAL_POTENTIAL",
        data_type="BOOLEAN",
        property_label="Output Signal proportional to Potential Drop",
        description="Output Signal proportional to Potential Drop",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_PROPORTIONAL_POTENTIAL:v0"],
    )

    dcpd_initial_potential_drop_volt = PropertyTypeAssignment(
        code="DCPD_INITIAL_POTENTIAL_DROP_VOLT",
        data_type="REAL",
        property_label="Initial Potential Drop (amplified)",
        units="volt",
        description="Initial Potential Drop (amplified) [V]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_INITIAL_POTENTIAL_DROP:v0"],
    )

    dcpd_amplification_factor = PropertyTypeAssignment(
        code="DCPD_AMPLIFICATION_FACTOR",
        data_type="REAL",
        property_label="Amplification Factor",
        description="Amplification Factor",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_AMPLIFICATION_FACTOR:v0"],
    )

    dcpd_linearised_potential = PropertyTypeAssignment(
        code="DCPD_LINEARISED_POTENTIAL",
        data_type="BOOLEAN",
        property_label="Output signal proportional to crack length",
        description="Output Signal Proportional to Cracklength",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_LINEARISED_POTENTIAL:v0"],
    )

    dcpd_temperature_compensation = PropertyTypeAssignment(
        code="DCPD_TEMPERATURE_COMPENSATION",
        data_type="BOOLEAN",
        property_label="Temperature Compensation",
        description="Temperature Compensation",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_TEMP_COMP:v0"],
    )

    dcpd_initial_temperature_celsius = PropertyTypeAssignment(
        code="DCPD_INITIAL_TEMPERATURE_CELSIUS",
        data_type="REAL",
        property_label="Initial Temperature",
        units="celsius",
        description="Initial Temperature [°C]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_INITIAL_TEMP:v0"],
    )

    dcpd_temperature_coefficient_per_kelvin = PropertyTypeAssignment(
        code="DCPD_TEMPERATURE_COEFFICIENT_PER_KELVIN",
        data_type="REAL",
        property_label="Temperature Coefficient of Resistivity",
        units="1/kelvin",
        description="Temperature Coefficient of Resistivity [°C^-1]",
        mandatory=False,
        section="DCPD Details",
        prev_versions=["DCPD_TEMP_COEFF:v0"],
    )


class SIMS(Measurement):
    defs = ObjectTypeDef(
        code="SIMS",
        description="A SIMS is a measurement that analyses a surface by time-of-flight "
        "secondary ion mass spectrometry (ToF-SIMS) in spectrometry, depth "
        "profiling or imaging mode.",
        generated_code_prefix="SIMS",
        prev_versions=["EXPERIMENTAL_STEP.SIMS:v0"],
    )

    # Changed from VARCHAR (v0) to a PERSON reference. Migration note: v0 stores free-text
    # names; each must be matched to a v1 Person object, unmatched names need manual handling.
    customer = PropertyTypeAssignment(
        code="CUSTOMER",
        data_type="OBJECT",
        object_code="PERSON",
        property_label="Customer",
        description="Name of the person for whom the measurement is performed",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["CUSTOMER:v0"],
    )

    measurement_mode = PropertyTypeAssignment(
        code="MEASUREMENT_MODE",
        data_type="VARCHAR",
        property_label="Measurement Mode",
        description="Which measurement mode was used?",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["MEASUREMENT_MODE:v0"],
    )

    sims_primary_ion = PropertyTypeAssignment(
        code="SIMS_PRIMARY_ION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SIMS_PRIMARY_ION",
        property_label="Primary Ion",
        description="Primary ion used for analysis",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_PRIMARY_ION:v0"],
    )

    sims_polarity = PropertyTypeAssignment(
        code="SIMS_POLARITY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="MS_ION_POLARITY",
        property_label="Polarity",
        description="Polarity",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_POLARITY:v0"],
    )

    sims_lmig_current_dc_nanoampere = PropertyTypeAssignment(
        code="SIMS_LMIG_CURRENT_DC_NANOAMPERE",
        data_type="REAL",
        property_label="LMIG Current DC",
        units="nanoampere",
        description="LMIG Current direct current (DC) in nA",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_LMIG_CURRENT_DC:v0"],
    )

    sims_lmig_current_p_picoampere = PropertyTypeAssignment(
        code="SIMS_LMIG_CURRENT_P_PICOAMPERE",
        data_type="REAL",
        property_label="LMIG Current P",
        units="picoampere",
        description="LMIG Current pulsed (P) in pA",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_LMIG_CURRENT_P:v0"],
    )

    sims_lmig_pulse_width_nanoseconds = PropertyTypeAssignment(
        code="SIMS_LMIG_PULSE_WIDTH_NANOSECONDS",
        data_type="REAL",
        property_label="Primary ion beam pulse width",
        units="nanosecond",
        description="Primary ion beam pulse width in ns",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_LMIG_PULSE_WIDTH:v0"],
    )

    sims_lmig_raster_size_micrometer = PropertyTypeAssignment(
        code="SIMS_LMIG_RASTER_SIZE_MICROMETER",
        data_type="REAL",
        property_label="Primary ion beam raster size",
        units="micrometer",
        description="Primary ion beam raster size in µm",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_LMIG_RASTER_SIZE:v0"],
    )

    charge_compensation_volt = PropertyTypeAssignment(
        code="CHARGE_COMPENSATION_VOLT",
        data_type="REAL",
        property_label="Charge compensation",
        units="volt",
        description="Charge compensation in V",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["CHARGE_COMPENSATION:v0"],
    )

    delayed_extraction = PropertyTypeAssignment(
        code="DELAYED_EXTRACTION",
        data_type="BOOLEAN",
        property_label="Was delayed extraction used?",
        description="Indicates whether delayed extraction is used",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["DELAYED_EXTRACTION:v0"],
    )

    gas_flooding = PropertyTypeAssignment(
        code="GAS_FLOODING",
        data_type="BOOLEAN",
        property_label="Was gas flooding used?",
        description="Indicates whether gas flooding is used",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["GAS_FLOODING:v0"],
    )

    stop_condition = PropertyTypeAssignment(
        code="STOP_CONDITION",
        data_type="VARCHAR",
        property_label="Stop Condition",
        description="Stop condition for acquisition",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["STOP_CONDITION:v0"],
    )

    sputter_source = PropertyTypeAssignment(
        code="SPUTTER_SOURCE",
        data_type="VARCHAR",
        property_label="Sputter Source",
        description="Sputter Source",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SPUTTER_SOURCE:v0"],
    )

    sims_dsc_voltage_kilovolt = PropertyTypeAssignment(
        code="SIMS_DSC_VOLTAGE_KILOVOLT",
        data_type="REAL",
        property_label="DSC Voltage",
        units="kilovolt",
        description="DSC Voltage in kV",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_DSC_VOLTAGE:v0"],
    )

    sims_dsc_current_nanoampere = PropertyTypeAssignment(
        code="SIMS_DSC_CURRENT_NANOAMPERE",
        data_type="REAL",
        property_label="DSC Current",
        units="nanoampere",
        description="DSC Current in nA",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_DSC_CURRENT:v0"],
    )

    sims_dsc_raster_size_micrometer = PropertyTypeAssignment(
        code="SIMS_DSC_RASTER_SIZE_MICROMETER",
        data_type="REAL",
        property_label="Secondary ion beam raster size",
        units="micrometer",
        description="Secondary (Sputter) ion beam raster size in µm",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["SIMS_DSC_RASTER_SIZE:v0"],
    )

    stitching = PropertyTypeAssignment(
        code="STITCHING",
        data_type="BOOLEAN",
        property_label="Stitching",
        description="Indicates whether the image was acquired by stitching",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["STITCHING:v0"],
    )

    stitching_total_area = PropertyTypeAssignment(
        code="STITCHING_TOTAL_AREA",
        data_type="VARCHAR",
        property_label="Total stitching area (mm x mm)",
        description="Total area of the stitched image in mm x mm",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["STITCHING_TOTAL_AREA:v0"],
    )

    stitching_frames_per_patch = PropertyTypeAssignment(
        code="STITCHING_FRAMES_PER_PATCH",
        data_type="INTEGER",
        property_label="Frames per Patch",
        description="Number of frames acquired for each patch",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["STITCHING_FRAMES_PER_PATCH:v0"],
    )

    stitching_pixel_density_pixels_per_millimeter = PropertyTypeAssignment(
        code="STITCHING_PIXEL_DENSITY_PIXELS_PER_MILLIMETER",
        data_type="REAL",
        property_label="Pixel Density",
        units="pixels/millimeter",
        description="Pixel density of the stitched image in pixel/mm",
        mandatory=False,
        section="SIMS Details",
        prev_versions=["STITCHING_PIXEL_DENSITY:v0"],
    )


class NMR(Measurement):
    defs = ObjectTypeDef(
        code="NMR",
        description="An NMR is a measurement that records nuclear magnetic resonance "
        "spectra of a sample.",
        generated_code_prefix="NMR",
        prev_versions=["EXPERIMENTAL_STEP.NMR:v0"],
    )

    nmr_nucleus_direct = PropertyTypeAssignment(
        code="NMR_NUCLEUS_DIRECT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="NMR_NUCLEI",
        property_label="Nucleus (direct)",
        description="Nucleus (direct)",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.NUCLEUS_DIRECT:v0"],
    )

    nmr_nucleus_indirect = PropertyTypeAssignment(
        code="NMR_NUCLEUS_INDIRECT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="NMR_NUCLEI",
        property_label="Nucleus (indirect, 2D only)",
        description="Nucleus (indirect, 2D only)",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.NUCLEUS_INDIRECT:v0"],
    )

    nmr_solvent = PropertyTypeAssignment(
        code="NMR_SOLVENT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="NMR_SOLVENTS",
        property_label="Solvent",
        description="NMR Solvent",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.SOLVENT:v0"],
    )

    nmr_frequency_megahertz = PropertyTypeAssignment(
        code="NMR_FREQUENCY_MEGAHERTZ",
        data_type="REAL",
        property_label="Frequency",
        units="megahertz",
        description="NMR Frequency [MHz]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.FREQUENCY:v0"],
    )

    nmr_experiment = PropertyTypeAssignment(
        code="NMR_EXPERIMENT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="NMR_EXPERIMENT_TYPES",
        property_label="Experiment",
        description="NMR Experiment",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.EXPERIMENT:v0"],
    )

    n_scans = PropertyTypeAssignment(
        code="N_SCANS",
        data_type="INTEGER",
        property_label="Number of scans",
        description="Number of scans accumulated for the measurement.",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.SCANS:v0"],
    )

    nmr_start_chemical_shift_parts_per_million = PropertyTypeAssignment(
        code="NMR_START_CHEMICAL_SHIFT_PARTS_PER_MILLION",
        data_type="REAL",
        property_label="Start Chemical Shift",
        units="ppm",
        description="Start Chemical Shift [ppm]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.START_CHEMICAL_SHIFT:v0"],
    )

    nmr_end_chemical_shift_parts_per_million = PropertyTypeAssignment(
        code="NMR_END_CHEMICAL_SHIFT_PARTS_PER_MILLION",
        data_type="REAL",
        property_label="End Chemical Shift",
        units="ppm",
        description="End Chemical Shift [ppm]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.END_CHEMICAL_SHIFT:v0"],
    )

    nmr_is_qnmr = PropertyTypeAssignment(
        code="NMR_IS_QNMR",
        data_type="BOOLEAN",
        property_label="Quantitative NMR",
        description="Quantitative NMR",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.IS_QNMR:v0"],
    )

    nmr_pulse_angle_degrees = PropertyTypeAssignment(
        code="NMR_PULSE_ANGLE_DEGREES",
        data_type="REAL",
        property_label="Pulse Angle",
        units="degree",
        description="Pulse Angle [degree]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.PULSE_ANGLE:v0"],
    )

    nmr_interpulse_delay_seconds = PropertyTypeAssignment(
        code="NMR_INTERPULSE_DELAY_SECONDS",
        data_type="REAL",
        property_label="Interpulse Delay",
        units="second",
        description="Interpulse Delay [s]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.INTERPULSE_DELAY:v0"],
    )

    nmr_acquisition_time_seconds = PropertyTypeAssignment(
        code="NMR_ACQUISITION_TIME_SECONDS",
        data_type="REAL",
        property_label="Acquisition Time",
        units="second",
        description="Acquisition Time [s]",
        mandatory=False,
        section="NMR Details",
        prev_versions=["NMR.ACQUISITION_TIME:v0"],
    )


class ThermographicMeasurement(Measurement):
    defs = ObjectTypeDef(
        code="THERMOGRAPHIC_MEASUREMENT",
        description="A ThermographicMeasurement is a measurement that records the "
        "infrared radiation emitted by an object to determine its surface "
        "temperature distribution.",
        generated_code_prefix="THERMOGR",
        prev_versions=["EXPERIMENTAL_STEP.THERMOGRAPHIC_MEASUREMENT:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from EXPERIMENTAL_STEP.THERMOGRAPHIC_MEASUREMENT:v0):
    # ASSOCIATED_PROJECT  (OBJECT reference to PROJECT, which has no v1 object type yet)


class ImageSeries(ImagingMeasurement):
    defs = ObjectTypeDef(
        code="IMAGE_SERIES",
        description="An ImageSeries is a measurement that records a series of one or "
        "more still images.",
        generated_code_prefix="IMG_SERIES",
        prev_versions=["EXPERIMENTAL_STEP.IMAGE_SERIES:v0"],
    )

    n_images = PropertyTypeAssignment(
        code="N_IMAGES",
        data_type="INTEGER",
        property_label="Number of images recorded",
        description="Number of images recorded",
        mandatory=False,
        section="Image Series Details",
        prev_versions=["IMAGE_SERIES_COUNT:v0"],
    )


class ElectronMicroscopy(Measurement):
    defs = ObjectTypeDef(
        code="ELECTRON_MICROSCOPY",
        description="An ElectronMicroscopy is a measurement that images or analyses a sample "
        "with an electron beam.",
        generated_code_prefix="EM",
    )

    # Shared by SEM and TEM; each field links both v0 codes. Kept as text, as in v0.
    image_size_x = PropertyTypeAssignment(
        code="IMAGE_SIZE_X",
        data_type="VARCHAR",
        property_label="Image size X",
        description="Image size in X direction.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.IMAGESIZEX:v0", "TEM.IMAGESIZEX:v0"],
    )

    image_size_y = PropertyTypeAssignment(
        code="IMAGE_SIZE_Y",
        data_type="VARCHAR",
        property_label="Image size Y",
        description="Image size in Y direction.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.IMAGESIZEY:v0", "TEM.IMAGESIZEY:v0"],
    )

    operating_mode = PropertyTypeAssignment(
        code="OPERATING_MODE",
        data_type="VARCHAR",
        property_label="Operating mode",
        description="Operating mode of the electron microscope.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.OPERATINGMODE:v0", "TEM.OPERATINGMODE:v0"],
    )

    detector = PropertyTypeAssignment(
        code="DETECTOR",
        data_type="VARCHAR",
        property_label="Detector",
        description="Detector used to record the signal.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.DETECTOR:v0", "TEM.DETECTOR:v0"],
    )

    projector_mode = PropertyTypeAssignment(
        code="PROJECTOR_MODE",
        data_type="VARCHAR",
        property_label="Projector mode",
        description="Projector mode of the electron microscope.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.PROJECTORMODE:v0", "TEM.PROJECTORMODE:v0"],
    )

    pixel_size_x = PropertyTypeAssignment(
        code="PIXEL_SIZE_X",
        data_type="VARCHAR",
        property_label="Pixel size X",
        description="Pixel size in X direction.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.PIXELSIZEX:v0", "TEM.PIXELSIZEX:v0"],
    )

    pixel_size_y = PropertyTypeAssignment(
        code="PIXEL_SIZE_Y",
        data_type="VARCHAR",
        property_label="Pixel size Y",
        description="Pixel size in Y direction.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.PIXELSIZEY:v0", "TEM.PIXELSIZEY:v0"],
    )

    acceleration_voltage = PropertyTypeAssignment(
        code="ACCELERATION_VOLTAGE",
        data_type="VARCHAR",
        property_label="Acceleration voltage (keV)",
        description="Acceleration voltage of the electron beam [keV].",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.ACCELERATIONVOLTAGE:v0", "TEM.ACCELERATIONVOLTAGE:v0"],
    )

    magnification = PropertyTypeAssignment(
        code="MAGNIFICATION",
        data_type="VARCHAR",
        property_label="Magnification",
        description="Magnification of the image.",
        mandatory=False,
        section="Electron Microscopy Details",
        prev_versions=["SEM.MAGNIFICATION:v0", "TEM.MAGNIFICATION:v0"],
    )


class SEM(ElectronMicroscopy):
    defs = ObjectTypeDef(
        code="SEM",
        description="An SEM is a measurement that images a sample surface by scanning "
        "it with a focused electron beam (scanning electron microscopy).",
        generated_code_prefix="SEM",
        prev_versions=["EXPERIMENTAL_STEP.SEM:v0"],
    )

    sem_working_distance = PropertyTypeAssignment(
        code="SEM_WORKING_DISTANCE",
        data_type="VARCHAR",
        property_label="Working Distance (mm)",
        description="Working Distance [mm]",
        mandatory=False,
        section="SEM Details",
        prev_versions=["SEM.WORKINGDISTANCE:v0"],
    )


class TEM(ElectronMicroscopy):
    defs = ObjectTypeDef(
        code="TEM",
        description="A TEM is a measurement that images or analyses a thin sample with "
        "an electron beam transmitted through it (transmission electron "
        "microscopy).",
        generated_code_prefix="TEM",
        prev_versions=["EXPERIMENTAL_STEP.TEM:v0"],
    )

    tem_camera_length = PropertyTypeAssignment(
        code="TEM_CAMERA_LENGTH",
        data_type="VARCHAR",
        property_label="Camera Length",
        description="Camera Length",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.CAMERALENGTH:v0"],
    )

    tem_spot_index = PropertyTypeAssignment(
        code="TEM_SPOT_INDEX",
        data_type="VARCHAR",
        property_label="Spot Index",
        description="Spot Index",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.SPOT_INDEX:v0"],
    )

    tem_gun_lens_setting = PropertyTypeAssignment(
        code="TEM_GUN_LENS_SETTING",
        data_type="VARCHAR",
        property_label="Gun Lens Setting",
        description="Gun Lens Setting",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.GUN_LENS_SETTING:v0"],
    )

    tem_c2_aperture_name = PropertyTypeAssignment(
        code="TEM_C2_APERTURE_NAME",
        data_type="VARCHAR",
        property_label="C2 Aperture",
        description="C2 Aperture",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.C2_APERTURE_NAME:v0"],
    )

    tem_objective_aperture_name = PropertyTypeAssignment(
        code="TEM_OBJECTIVE_APERTURE_NAME",
        data_type="VARCHAR",
        property_label="Objective Aperture",
        description="Objective Aperture",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.OBJ_APERTURE_NAME:v0"],
    )

    tem_saed_aperture_diameter = PropertyTypeAssignment(
        code="TEM_SAED_APERTURE_DIAMETER",
        data_type="VARCHAR",
        property_label="SAED Aperture Diameter",
        description="SAED Aperture Diameter",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.SAED_APERTUREDIAMETER:v0"],
    )

    tem_saed_aperture_position_x = PropertyTypeAssignment(
        code="TEM_SAED_APERTURE_POSITION_X",
        data_type="VARCHAR",
        property_label="SAED aperture position X",
        description="SAED Aperture Pos X",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.SAED_APERTUREPOSX:v0"],
    )

    tem_saed_aperture_position_y = PropertyTypeAssignment(
        code="TEM_SAED_APERTURE_POSITION_Y",
        data_type="VARCHAR",
        property_label="SAED aperture position Y",
        description="SAED Aperture Pos Y",
        mandatory=False,
        section="TEM Details",
        prev_versions=["TEM.SAED_APERTUREPOSY:v0"],
    )


class XRD(Measurement):
    defs = ObjectTypeDef(
        code="XRD",
        description="An XRD is a measurement that records the diffraction of X-rays by "
        "a sample to determine its crystal structure (X-ray diffraction).",
        generated_code_prefix="XRD",
    )

    # OPEN: most PowderXRD properties (tube settings, wavelength, goniometer, 2Theta
    # range, step size, time per step) apply to any XRD and could move up here.


class PowderXRD(XRD):
    defs = ObjectTypeDef(
        code="POWDER_XRD",
        description="A PowderXRD is an XRD that records the X-ray diffraction pattern "
        "of a powder sample.",
        generated_code_prefix="PXRD",
        prev_versions=["EXPERIMENTAL_STEP.PXRD_MEASUREMENT:v0"],
    )

    time_per_step_seconds = PropertyTypeAssignment(
        code="TIME_PER_STEP_SECONDS",
        data_type="REAL",
        property_label="Time per step",
        units="second",
        description="Time per step in seconds",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["TIME_PER_STEP:v0"],
    )

    rotation_speed_revolutions_per_minute = PropertyTypeAssignment(
        code="ROTATION_SPEED_REVOLUTIONS_PER_MINUTE",
        data_type="REAL",
        property_label="Rotation speed",
        units="revolutions_per_minute",
        description="Sample rotation speed in revolutions per minute (rpm)",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["ROTATION_SPEED:v0"],
    )

    xray_tube_voltage_kilovolt = PropertyTypeAssignment(
        code="XRAY_TUBE_VOLTAGE_KILOVOLT",
        data_type="REAL",
        property_label="X-ray tube voltage",
        units="kilovolt",
        description="Acceleration voltage of the X-ray tube in kilovolts (kV)",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["VOLTAGE:v0"],
    )

    xray_tube_current_milliampere = PropertyTypeAssignment(
        code="XRAY_TUBE_CURRENT_MILLIAMPERE",
        data_type="REAL",
        property_label="X-ray tube current",
        units="milliampere",
        description="Tube current of the X-ray source in milliamperes (mA)",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["CURRENT:v0"],
    )

    xray_tube_material = PropertyTypeAssignment(
        code="XRAY_TUBE_MATERIAL",
        data_type="VARCHAR",
        property_label="X-ray tube material",
        description="Material of the X-ray tube anode (e.g. Cu, Co, Mo)",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["TUBE_MATERIAL:v0"],
    )

    xray_wavelength_angstrom = PropertyTypeAssignment(
        code="XRAY_WAVELENGTH_ANGSTROM",
        data_type="REAL",
        property_label="X-ray wavelength",
        units="angstrom",
        description="Wavelength of the X-ray radiation in Angstrom (Å). This "
        "wavelength is associated with the tube, and it can refer to alpha "
        "1 or to the average depending on the tube configuration",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["XRAY_WAVELENGTH:v0"],
    )

    xray_tube_configuration_name = PropertyTypeAssignment(
        code="XRAY_TUBE_CONFIGURATION_NAME",
        data_type="VARCHAR",
        property_label="X-ray tube configuration",
        description="Instrument-specific X-ray tube configuration identifier",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["TUBE_CONFIGURATION_NAME:v0"],
    )

    goniometer_type = PropertyTypeAssignment(
        code="GONIOMETER_TYPE",
        data_type="VARCHAR",
        property_label="Goniometer type",
        description="Type of goniometer used for the measurement",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["GONIOMETER_TYPE:v0"],
    )

    start_2theta_degrees = PropertyTypeAssignment(
        code="START_2THETA_DEGREES",
        data_type="REAL",
        property_label="Start 2Theta",
        units="degree",
        description="Starting angle of the 2Theta range in degrees",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["START_2THETA:v0"],
    )

    end_2theta_degrees = PropertyTypeAssignment(
        code="END_2THETA_DEGREES",
        data_type="REAL",
        property_label="End 2Theta",
        units="degree",
        description="Ending angle of the 2Theta range in degrees",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["END_2THETA:v0"],
    )

    step_size_2theta_degrees = PropertyTypeAssignment(
        code="STEP_SIZE_2THETA_DEGREES",
        data_type="REAL",
        property_label="Step size 2Theta",
        units="degree",
        description="Step size of the 2Theta range in degrees",
        mandatory=False,
        section="Powder XRD Details",
        prev_versions=["STEP_SIZE_2THETA:v0"],
    )


class UVVis(Measurement):
    defs = ObjectTypeDef(
        code="UV_VIS",
        description="A UVVis is a measurement that records the absorption or "
        "transmission of ultraviolet and visible light by a sample (UV-vis "
        "spectroscopy).",
        generated_code_prefix="UV_VIS",
    )

    # New in v1, no v0 equivalent. Stored as a percentage (0-100 %).
    transparency_percent = PropertyTypeAssignment(
        code="TRANSPARENCY_PERCENT",
        data_type="REAL",
        property_label="Transparency",
        units="percent",
        description="Share of the incident ultraviolet or visible light transmitted "
        "through the sample.",
        mandatory=False,
        section="UV-Vis Details",
    )


class SAXSMeasurement(Measurement):
    defs = ObjectTypeDef(
        code="SAXS_MEASUREMENT",
        description="A SAXSMeasurement is a measurement that records the small-angle "
        "X-ray scattering (SAXS) of a sample to characterise its nanoscale "
        "structure.",
        generated_code_prefix="SAXS",
        prev_versions=["EXPERIMENTAL_STEP.SAXS_MEASUREMENT:v0"],
    )

    exposure_time_seconds = PropertyTypeAssignment(
        code="EXPOSURE_TIME_SECONDS",
        data_type="REAL",
        property_label="Exposure time",
        units="second",
        description="Exposure time in seconds",
        mandatory=True,
        section="SAXS Details",
        prev_versions=["EXPOSURE_TIME_IN_SECONDS:v0"],
    )

    n_frames = PropertyTypeAssignment(
        code="N_FRAMES",
        data_type="INTEGER",
        property_label="Number of frames",
        description="Number of frames",
        mandatory=True,
        section="SAXS Details",
        prev_versions=["FRAME_COUNT:v0"],
    )


class MouseMeasurement(SAXSMeasurement):
    defs = ObjectTypeDef(
        code="MOUSE_MEASUREMENT",
        description="A MouseMeasurement is a SAXS measurement performed with the MOUSE "
        "instrument.",
        generated_code_prefix="MOUSE",
        prev_versions=["EXPERIMENTAL_STEP.SAXS_MEASUREMENT.MOUSE_MEASUREMENT:v0"],
    )

    sample_position = PropertyTypeAssignment(
        code="SAMPLE_POSITION",
        data_type="VARCHAR",
        property_label="Sample Position",
        description="The sample position ID in the sample holder. Used to record the "
        "spatial/orientational position of the sample within the holder or "
        "setup. Different sample holders might get new names, or one-off "
        "sample holders might have a temporary ID.",
        mandatory=False,
        section="MOUSE Details",
        prev_versions=["SAMPLE_POSITION:v0"],
    )

    measurement_protocol_file = PropertyTypeAssignment(
        code="MEASUREMENT_PROTOCOL_FILE",
        data_type="MULTILINE_VARCHAR",
        property_label="Measurement Protocol",
        description="Location of the measurement script",
        mandatory=False,
        section="MOUSE Details",
        prev_versions=["MEASUREMENT_PROTOCOL_FILE:v0"],
    )

    measurement_protocol_options = PropertyTypeAssignment(
        code="MEASUREMENT_PROTOCOL_OPTIONS",
        data_type="VARCHAR",
        property_label="Measurement protocol options",
        description="JSON with key-value combinations",
        mandatory=False,
        section="MOUSE Details",
        prev_versions=["MEASUREMENT_PROTOCOL_OPTIONS:v0"],
    )

    sample_thickness_millimeter = PropertyTypeAssignment(
        code="SAMPLE_THICKNESS_MILLIMETER",
        data_type="REAL",
        property_label="Thickness",
        units="millimeter",
        description="Thickness in mm",
        mandatory=False,
        section="MOUSE Details",
        prev_versions=["SIZE_THICKNESS_IN_MILLIMETER:v0"],
    )

    processing_protocol_file = PropertyTypeAssignment(
        code="PROCESSING_PROTOCOL_FILE",
        data_type="MULTILINE_VARCHAR",
        property_label="Data processing protocol",
        description="Location of the data processing protocol",
        mandatory=False,
        section="MOUSE Details",
        prev_versions=["PROCESSING_PROTOCOL_FILE:v0"],
    )

    # v0 properties of EXPERIMENTAL_STEP.SAXS_MEASUREMENT.MOUSE_MEASUREMENT not redefined here:
    # RESPONSIBLE_PERSON: inherited from Activity (RESPONSIBLE_PERSON)


class ThermalAnalysis(Measurement):
    defs = ObjectTypeDef(
        code="THERMAL_ANALYSIS",
        description="A ThermalAnalysis is a measurement that determines how a property "
        "of a sample changes under a controlled temperature program.",
        generated_code_prefix="THERM_ANAL",
    )


class DSC(ThermalAnalysis):
    defs = ObjectTypeDef(
        code="DSC",
        description="A DSC is a thermal analysis that measures the heat flow into or "
        "out of a sample relative to a reference (differential scanning "
        "calorimetry).",
        generated_code_prefix="DSC",
    )


class TGA(ThermalAnalysis):
    defs = ObjectTypeDef(
        code="TGA",
        description="A TGA is a thermal analysis that measures the change in mass of a "
        "sample as a function of temperature or time (thermogravimetric "
        "analysis).",
        generated_code_prefix="TGA",
    )
