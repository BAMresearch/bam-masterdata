from bam_masterdata.datamodel.v1.entities import AtomicScaleSystem, SimulatedSystem
from bam_masterdata.metadata.definitions import PropertyTypeAssignment


def test_simulated_system_has_only_general_properties():
    own_codes = {
        prop.code
        for prop in vars(SimulatedSystem).values()
        if isinstance(prop, PropertyTypeAssignment)
    }
    assert own_codes == {"REPRESENTED_MATERIAL"}
    assert SimulatedSystem.defs.code == "SIMULATED_SYSTEM"
    assert SimulatedSystem.defs.generated_code_prefix == "SIM_SYS"
    assert SimulatedSystem.defs.iri == [
        "http://purls.helmholtz-metadaten.de/cmso/ComputationalSample"
    ]
    assert not SimulatedSystem.defs.prev_versions


def test_atomic_scale_system_identity_and_properties():
    assert issubclass(AtomicScaleSystem, SimulatedSystem)
    assert AtomicScaleSystem.defs.code == "ATOMIC_SCALE_SYSTEM"
    assert AtomicScaleSystem.defs.generated_code_prefix == "AT_SC_SYS"
    assert AtomicScaleSystem.defs.iri == [
        "http://purls.helmholtz-metadaten.de/cmso/AtomicScaleSample"
    ]
    assert AtomicScaleSystem.defs.prev_versions == [
        "MAT_SIM_STRUCTURE:v0",
        "MAT_SIM_STRUCTURE.CRYSTAL:v0",
        "MAT_SIM_STRUCTURE.AMORPHOUS:v0",
    ]
    own_codes = {
        prop.code
        for prop in vars(AtomicScaleSystem).values()
        if isinstance(prop, PropertyTypeAssignment)
    }
    assert own_codes == {
        "SYSTEM_TYPE",
        "STRUCTURAL_ORDER",
        "N_PARTICLES",
        "TOTAL_CHARGE",
        "TOTAL_SPIN_MULTIPLICITY",
        "CHEMICAL_FORMULA_DESCRIPTIVE",
        "CHEMICAL_FORMULA_REDUCED",
        "CHEMICAL_FORMULA_IUPAC",
        "CHEMICAL_FORMULA_HILL",
        "CHEMICAL_FORMULA_ANONYMOUS",
        "LATTICE_VECTORS",
        "PERIODIC_A",
        "PERIODIC_B",
        "PERIODIC_C",
        "CELL_VOLUME",
        "CELL_LENGTH_A",
        "CELL_LENGTH_B",
        "CELL_LENGTH_C",
        "CELL_ANGLE_ALPHA",
        "CELL_ANGLE_BETA",
        "CELL_ANGLE_GAMMA",
        "SPACE_GROUP_NUMBER",
        "SPACE_GROUP_SYMBOL",
        "POINT_GROUP_SYMBOL",
        "HALL_SYMBOL",
        "HALL_NUMBER",
        "LATTICE_TYPE",
        "LATTICE_CENTERING",
        "STRUKTURBERICHT_DESIGNATION",
        "PROTOTYPE_FORMULA",
        "PROTOTYPE_AFLOW_ID",
        "SYMMETRY_TOLERANCE",
        "SYMMETRY_TOOL",
    }
    assert "REPRESENTED_MATERIAL" in {
        prop.code for prop in AtomicScaleSystem().properties
    }
