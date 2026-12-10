# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Test*
# ├── FCGTest
# └── MechanicalTest
#     └── IndentationTest
#         └── NanoIndentationTest
#
# END AUTO-GENERATED CLASS HIERARCHY


from bam_masterdata.datamodel.v1.activities import Test
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class FCGTest(Test):
    defs = ObjectTypeDef(
        code="FCG_TEST",
        description="An FCGTest is a test in which a specimen is subjected to cyclic "
        "loading to characterize fatigue crack growth or to introduce a fatigue "
        "precrack.",
        generated_code_prefix="FCG_TEST",
        prev_versions=[
            "EXPERIMENTAL_STEP.FCG_TEST:v0",
            "EXPERIMENTAL_STEP.FCG_STEP:v0",
        ],
    )

    fcg_nominal_r = PropertyTypeAssignment(
        code="FCG_NOMINAL_R",
        data_type="REAL",
        property_label="Nominal R-ratio",
        description="Target ratio of minimum to maximum loading specified for the fatigue "
        "crack growth test.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_NOMINAL_R:v0"],
    )

    fcg_loading_program = PropertyTypeAssignment(
        code="FCG_LOADING_PROGRAM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FCG_LOADING_PROGRAM",
        property_label="Loading program",
        description="Loading program specifying which force or stress intensity parameters "
        "are held constant, increased, or decreased during the test.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_STEP_TYPE:v0"],
    )

    fcg_precracking = PropertyTypeAssignment(
        code="FCG_PRECRACKING",
        data_type="BOOLEAN",
        property_label="Precracking",
        description="Whether the activity is performed to introduce or extend a fatigue "
        "precrack in the specimen.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_STEP_PRECRACK:v0"],
    )

    fcg_threshold = PropertyTypeAssignment(
        code="FCG_THRESHOLD",
        data_type="BOOLEAN",
        property_label="Determine crack growth threshold",
        description="Whether determining the threshold stress intensity factor range for "
        "fatigue crack growth is an objective of the test.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_THRSHLD:v0"],
    )

    fcg_paris = PropertyTypeAssignment(
        code="FCG_PARIS",
        data_type="BOOLEAN",
        property_label="Determine Paris-law parameters",
        description="Whether determining the Paris-law parameters describing fatigue crack "
        "growth is an objective of the test.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_PARIS:v0"],
    )

    fcg_cyclic_r = PropertyTypeAssignment(
        code="FCG_CYCLIC_R",
        data_type="BOOLEAN",
        property_label="Determine cyclic R-curve",
        description="Whether determining the cyclic crack resistance curve is an objective "
        "of the test.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["FCG_CYCLIC_R:v0"],
    )

    deltak_exponent = PropertyTypeAssignment(
        code="DELTAK_EXPONENT",
        data_type="REAL",
        property_label="Stress intensity range variation parameter",
        units="1/mm",
        description="Parameter controlling the increase or decrease of the stress intensity "
        "factor range with crack extension, according to the loading program.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["DELTAK_EXPONENT:v0"],
    )

    increment_dadn = PropertyTypeAssignment(
        code="INCREMENT_DADN",
        data_type="REAL",
        property_label="Crack growth rate evaluation increment",
        units="mm",
        description="Crack-length increment used to calculate the fatigue crack growth "
        "rate, da/dN.",
        mandatory=False,
        section="FCG Test Details",
        prev_versions=["INCREMENT_DADN:v0"],
    )

    initial_cycles = PropertyTypeAssignment(
        code="INITIAL_CYCLES",
        data_type="REAL",
        property_label="Initial cycle count",
        description="Loading cycle counter reading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_CYCLES:v0"],
    )

    initial_cracklength = PropertyTypeAssignment(
        code="INITIAL_CRACKLENGTH",
        data_type="REAL",
        property_label="Initial crack length",
        units="mm",
        description="Crack length at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_CRACKLENGTH:v0"],
    )

    initial_r_ratio = PropertyTypeAssignment(
        code="INITIAL_R_RATIO",
        data_type="REAL",
        property_label="Initial R-ratio",
        description="Ratio of minimum to maximum loading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_R_RATIO:v0"],
    )

    initial_deltak = PropertyTypeAssignment(
        code="INITIAL_DELTAK",
        data_type="REAL",
        property_label="Initial stress intensity factor range",
        units="MPa * m**0.5",
        description="Range between the maximum and minimum stress intensity factors at the "
        "start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_DELTAK:v0"],
    )

    initial_kmax = PropertyTypeAssignment(
        code="INITIAL_KMAX",
        data_type="REAL",
        property_label="Initial maximum stress intensity factor",
        units="MPa * m**0.5",
        description="Maximum stress intensity factor at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_KMAX:v0"],
    )

    initial_kmin = PropertyTypeAssignment(
        code="INITIAL_KMIN",
        data_type="REAL",
        property_label="Initial minimum stress intensity factor",
        units="MPa * m**0.5",
        description="Minimum stress intensity factor at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_KMIN:v0"],
    )

    initial_kamp = PropertyTypeAssignment(
        code="INITIAL_KAMP",
        data_type="REAL",
        property_label="Initial stress intensity factor amplitude",
        units="MPa * m**0.5",
        description="Stress intensity factor amplitude at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_KAMP:v0"],
    )

    initial_kmean = PropertyTypeAssignment(
        code="INITIAL_KMEAN",
        data_type="REAL",
        property_label="Initial mean stress intensity factor",
        units="MPa * m**0.5",
        description="Mean stress intensity factor at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_KMEAN:v0"],
    )

    initial_geomfun = PropertyTypeAssignment(
        code="INITIAL_GEOMFUN",
        data_type="REAL",
        property_label="Initial geometry function value",
        description="Value of the geometry function used to calculate the stress intensity "
        "factor at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_GEOMFUN:v0"],
    )

    initial_deltaf = PropertyTypeAssignment(
        code="INITIAL_DELTAF",
        data_type="REAL",
        property_label="Initial force range",
        units="kN",
        description="Difference between the maximum and minimum applied forces at the start "
        "of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_DELTAF:v0"],
    )

    initial_fmax = PropertyTypeAssignment(
        code="INITIAL_FMAX",
        data_type="REAL",
        property_label="Initial maximum force",
        units="kN",
        description="Maximum force of the cyclic loading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_FMAX:v0"],
    )

    initial_fmin = PropertyTypeAssignment(
        code="INITIAL_FMIN",
        data_type="REAL",
        property_label="Initial minimum force",
        units="kN",
        description="Minimum force of the cyclic loading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_FMIN:v0"],
    )

    initial_famp = PropertyTypeAssignment(
        code="INITIAL_FAMP",
        data_type="REAL",
        property_label="Initial force amplitude",
        units="kN",
        description="Force amplitude of the cyclic loading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_FAMP:v0"],
    )

    initial_fmean = PropertyTypeAssignment(
        code="INITIAL_FMEAN",
        data_type="REAL",
        property_label="Initial mean force",
        units="kN",
        description="Mean force of the cyclic loading at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_FMEAN:v0"],
    )

    initial_ssy_ratio = PropertyTypeAssignment(
        code="INITIAL_SSY_RATIO",
        data_type="REAL",
        property_label="Initial ligament length ratio",
        description="Ratio of the remaining ligament length to the critical ligament length "
        "at the start of the test.",
        mandatory=False,
        section="Initial Conditions",
        prev_versions=["INITIAL_SSY_RATIO:v0"],
    )

    final_cycles = PropertyTypeAssignment(
        code="FINAL_CYCLES",
        data_type="REAL",
        property_label="Final cycle count",
        description="Loading cycle counter reading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_CYCLES:v0"],
    )

    final_cracklength = PropertyTypeAssignment(
        code="FINAL_CRACKLENGTH",
        data_type="REAL",
        property_label="Final crack length",
        units="mm",
        description="Crack length at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_CRACKLENGTH:v0"],
    )

    final_r_ratio = PropertyTypeAssignment(
        code="FINAL_R_RATIO",
        data_type="REAL",
        property_label="Final R-ratio",
        description="Ratio of minimum to maximum loading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_R_RATIO:v0"],
    )

    final_deltak = PropertyTypeAssignment(
        code="FINAL_DELTAK",
        data_type="REAL",
        property_label="Final stress intensity factor range",
        units="MPa * m**0.5",
        description="Range between the maximum and minimum stress intensity factors at the "
        "end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_DELTAK:v0"],
    )

    final_geomfun = PropertyTypeAssignment(
        code="FINAL_GEOMFUN",
        data_type="REAL",
        property_label="Final geometry function value",
        description="Value of the geometry function used to calculate the stress intensity "
        "factor at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_GEOMFUN:v0"],
    )

    final_deltaf = PropertyTypeAssignment(
        code="FINAL_DELTAF",
        data_type="REAL",
        property_label="Final force range",
        units="kN",
        description="Difference between the maximum and minimum applied forces at the end "
        "of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_DELTAF:v0"],
    )

    final_fmax = PropertyTypeAssignment(
        code="FINAL_FMAX",
        data_type="REAL",
        property_label="Final maximum force",
        units="kN",
        description="Maximum force of the cyclic loading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_FMAX:v0"],
    )

    final_fmin = PropertyTypeAssignment(
        code="FINAL_FMIN",
        data_type="REAL",
        property_label="Final minimum force",
        units="kN",
        description="Minimum force of the cyclic loading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_FMIN:v0"],
    )

    final_famp = PropertyTypeAssignment(
        code="FINAL_FAMP",
        data_type="REAL",
        property_label="Final force amplitude",
        units="kN",
        description="Force amplitude of the cyclic loading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_FAMP:v0"],
    )

    final_fmean = PropertyTypeAssignment(
        code="FINAL_FMEAN",
        data_type="REAL",
        property_label="Final mean force",
        units="kN",
        description="Mean force of the cyclic loading at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_FMEAN:v0"],
    )

    final_ssy_ratio = PropertyTypeAssignment(
        code="FINAL_SSY_RATIO",
        data_type="REAL",
        property_label="Final ligament length ratio",
        description="Ratio of the remaining ligament length to the critical ligament length "
        "at the end of the test.",
        mandatory=False,
        section="Final Conditions",
        prev_versions=["FINAL_SSY_RATIO:v0"],
    )

    propagation = PropertyTypeAssignment(
        code="PROPAGATION",
        data_type="BOOLEAN",
        property_label="Crack propagation observed",
        description="Whether fatigue crack propagation was observed during the test. Crack "
        "arrest may also occur during the same test.",
        mandatory=False,
        section="Test Results",
        prev_versions=["PROPAGATION:v0"],
    )

    arrest = PropertyTypeAssignment(
        code="ARREST",
        data_type="BOOLEAN",
        property_label="Crack arrest observed",
        description="Whether fatigue crack arrest was observed during the test. Crack "
        "propagation may also occur during the same test.",
        mandatory=False,
        section="Test Results",
        prev_versions=["ARREST:v0"],
    )

    delta_a = PropertyTypeAssignment(
        code="DELTA_A",
        data_type="REAL",
        property_label="Crack extension",
        units="mm",
        description="Increase in crack length over the test interval.",
        mandatory=False,
        section="Test Results",
        prev_versions=["DELTA_A:v0"],
    )

    delta_n = PropertyTypeAssignment(
        code="DELTA_N",
        data_type="INTEGER",
        property_label="Number of loading cycles",
        description="Number of loading cycles performed over the test interval.",
        mandatory=False,
        section="Test Results",
        prev_versions=["DELTA_N:v0"],
    )

    fcg_result_threshold = PropertyTypeAssignment(
        code="FCG_RESULT_THRESHOLD",
        data_type="REAL",
        property_label="Threshold stress intensity factor range",
        units="MPa * m**0.5",
        description="Threshold stress intensity factor range for fatigue crack growth "
        "determined from the test.",
        mandatory=False,
        section="Test Results",
        prev_versions=["FCG_RESULT_THRSHLD:v0"],
    )

    fcg_result_paris_c = PropertyTypeAssignment(
        code="FCG_RESULT_PARIS_C",
        data_type="REAL",
        property_label="Paris-law coefficient C",
        description="Coefficient C obtained by fitting the Paris law to the crack growth "
        "data. Its units depend on the crack growth rate and stress intensity "
        "factor range units used in the fit.",
        mandatory=False,
        section="Test Results",
        prev_versions=["FCG_RESULT_PARIS_C:v0"],
    )

    fcg_result_paris_m = PropertyTypeAssignment(
        code="FCG_RESULT_PARIS_M",
        data_type="REAL",
        property_label="Paris-law exponent m",
        description="Exponent m obtained by fitting the Paris law to the crack growth data.",
        mandatory=False,
        section="Test Results",
        prev_versions=["FCG_RESULT_PARIS_M:v0"],
    )

    fcg_result_cyclic_r_a = PropertyTypeAssignment(
        code="FCG_RESULT_CYCLIC_R_A",
        data_type="REAL",
        property_label="Cyclic R-curve coefficient A",
        description="Coefficient A obtained by fitting the cyclic crack resistance curve, "
        "interpreted according to the fitted equation and its unit convention.",
        mandatory=False,
        section="Test Results",
        prev_versions=["FCG_RESULT_CYCLICR_A:v0"],
    )

    fcg_result_cyclic_r_b = PropertyTypeAssignment(
        code="FCG_RESULT_CYCLIC_R_B",
        data_type="REAL",
        property_label="Cyclic R-curve coefficient b",
        description="Coefficient b obtained by fitting the cyclic crack resistance curve, "
        "interpreted according to the fitted equation and its unit convention.",
        mandatory=False,
        section="Test Results",
        prev_versions=["FCG_RESULT_CYCLICR_B:v0"],
    )

    # Related v0 types not migrated to v1 and which will be deprecated:
    # EXPERIMENTAL_STEP.FCG_EVALUATION  (1 property)


class MechanicalTest(Test):
    defs = ObjectTypeDef(
        code="MECHANICAL_TEST",
        description="A MechanicalTest is a test that determines the response of a "
        "material to applied mechanical loads.",
        generated_code_prefix="MECH_TEST",
        prev_versions=["EXPERIMENTAL_STEP.MECHANICAL_TEST:v0"],
    )


class IndentationTest(MechanicalTest):
    defs = ObjectTypeDef(
        code="INDENTATION_TEST",
        description="An IndentationTest is a mechanical test that determines hardness "
        "or elastic properties by pressing an indenter into the surface of "
        "a material.",
        generated_code_prefix="INDENT_TEST",
    )


class NanoIndentationTest(IndentationTest):
    defs = ObjectTypeDef(
        code="NANOINDENTATION_TEST",
        description="A NanoIndentationTest is an indentation test with loads and "
        "penetration depths small enough to probe material properties at "
        "the nanometre scale.",
        generated_code_prefix="NANOINDENT_TEST",
    )
