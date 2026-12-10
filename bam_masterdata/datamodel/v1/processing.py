# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Processing*
# ├── AdditiveManufacturing
# │   ├── TwoPhotonPolymerization
# │   ├── MSLA
# │   └── Xolography
# ├── ThermalTreatment
# │   ├── Debinding
# │   └── Sintering
# └── RazorbladeNotching
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.activities import Processing
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class AdditiveManufacturing(Processing):
    defs = ObjectTypeDef(
        code="ADDITIVE_MANUFACTURING",
        description="An AdditiveManufacturing is a processing that builds an object "
        "layer by layer from a digital model by selectively adding "
        "material.",
        generated_code_prefix="ADD_MANUF",
    )


class TwoPhotonPolymerization(AdditiveManufacturing):
    defs = ObjectTypeDef(
        code="TWO_PHOTON_POLYMERIZATION",
        description="A TwoPhotonPolymerization (2PP) is an additive manufacturing that "
        "cures a photoresist through two-photon absorption in the focus of "
        "a pulsed laser to build micro- and nanoscale structures.",
        generated_code_prefix="TPP",
    )


class MSLA(AdditiveManufacturing):
    defs = ObjectTypeDef(
        code="MSLA",
        description="An MSLA is an additive manufacturing that cures a liquid "
        "photopolymer resin layer by layer with light projected through a "
        "masking display (masked stereolithography).",
        generated_code_prefix="MSLA",
    )


class Xolography(AdditiveManufacturing):
    defs = ObjectTypeDef(
        code="XOLOGRAPHY",
        description="A Xolography is an additive manufacturing that solidifies a "
        "photopolymer resin volume where two light beams of different "
        "wavelengths intersect.",
        generated_code_prefix="XOLO",
    )


class ThermalTreatment(Processing):
    defs = ObjectTypeDef(
        code="THERMAL_TREATMENT",
        description="A ThermalTreatment is a processing that subjects a material to a "
        "controlled temperature program to change its structure or "
        "properties.",
        generated_code_prefix="THERM_TREAT",
    )


class Debinding(ThermalTreatment):
    defs = ObjectTypeDef(
        code="DEBINDING",
        description="A Debinding is a thermal treatment that removes the binder from a "
        "shaped part before sintering.",
        generated_code_prefix="DEBIND",
    )


class Sintering(ThermalTreatment):
    defs = ObjectTypeDef(
        code="SINTERING",
        description="A Sintering is a thermal treatment that densifies a powder or "
        "porous body by heating it below its melting point.",
        generated_code_prefix="SINTER",
    )


class RazorbladeNotching(Processing):
    defs = ObjectTypeDef(
        code="RAZORBLADE_NOTCHING",
        description="A RazorbladeNotching is a processing that sharpens or introduces "
        "a notch in a specimen with repeated strokes of a razor blade.",
        generated_code_prefix="RAZOR_NOTCH",
        prev_versions=["EXPERIMENTAL_STEP.RAZORBLADE_NOTCHING:v0"],
    )

    razor_stroke_length_millimeter = PropertyTypeAssignment(
        code="RAZOR_STROKE_LENGTH_MILLIMETER",
        data_type="REAL",
        property_label="Stroke Length",
        units="millimeter",
        description="Stroke Length [mm]",
        mandatory=False,
        section="Razorblade Notching Details",
        prev_versions=["RAZOR_STROKELENGTH:v0"],
    )

    razor_stroke_speed_millimeter_per_second = PropertyTypeAssignment(
        code="RAZOR_STROKE_SPEED_MILLIMETER_PER_SECOND",
        data_type="REAL",
        property_label="Stroke Speed",
        units="millimeter/second",
        description="Stroke Speed [mm/s]",
        mandatory=False,
        section="Razorblade Notching Details",
        prev_versions=["RAZOR_STROKESPEED:v0"],
    )

    razor_n_strokes = PropertyTypeAssignment(
        code="RAZOR_N_STROKES",
        data_type="INTEGER",
        property_label="Stroke Count",
        description="Stroke Count",
        mandatory=False,
        section="Razorblade Notching Details",
        prev_versions=["RAZOR_STROKECOUNT:v0"],
    )

    razor_depth_micrometer = PropertyTypeAssignment(
        code="RAZOR_DEPTH_MICROMETER",
        data_type="REAL",
        property_label="Notch Depth Increase according to Gauge",
        units="micrometer",
        description="Notch Depth Increase according to Gauge [µm]",
        mandatory=False,
        section="Razorblade Notching Details",
        prev_versions=["RAZOR_DEPTH:v0"],
    )
