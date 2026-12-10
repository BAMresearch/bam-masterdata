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
