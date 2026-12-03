# Computation schema (datamodel v1)

This page explains how computations are stored in `datamodel/v1`: which object types exist, how they are linked, and how they relate to [nomad-simulations](https://github.com/nomad-coe/nomad-simulations) and [PMDco](https://github.com/materialdigital/core-ontology). The types themselves do not depend on a specific code. The VASP and LAMMPS details are collected at the end of this page.

## The idea in short

A computation in openBIS is stored as several linked objects instead of one big object:

- the **run** (for example a `GEOMETRY_OPTIMIZATION`), which records what was done and where it ran
- the **physical model** (a `COMPUTATIONAL_METHOD` subtype such as `DFT_METHOD`)
- the **numerical settings** (a parameter set such as `ELECTRONIC_STRUCTURE_PARAMETERS`)
- the **systems** that go in and come out (`ATOMIC_SCALE_SYSTEM`)
- the **results** (a results type such as `GEOMETRY_OPTIMIZATION_RESULTS`)

Methods, parameter sets and systems can be reused by many runs. Runs that build on each other are connected as openBIS parents and children.

## Object types

### Runs

| Type | Parent | What it is |
|-|-|-|
| `COMPUTATION` | `ACTIVITY` | any run of software, with execution details (cores, walltime, `EXECUTED_ON`) |
| `SIMULATION` | `COMPUTATION` | a computation that uses a computational model of a system |
| `SINGLE_POINT_CALCULATION` | `SIMULATION` | energy and other properties of one fixed configuration |
| `GEOMETRY_OPTIMIZATION` | `SIMULATION` | moves atoms (and the cell, if allowed) towards a local energy minimum |
| `MOLECULAR_DYNAMICS` | `SIMULATION` | integrates the equations of motion over time |
| `MONTE_CARLO_SIMULATION` | `SIMULATION` | samples configurations by random sampling |
| `NUDGED_ELASTIC_BAND` | `SIMULATION` | finds a minimum energy path between two configurations |
| `SIMULATION_ANALYSIS` | `ANALYSIS` | derives information from the results of other simulations |
| `EQUATION_OF_STATE_FIT` | `SIMULATION_ANALYSIS` | fits E(V) to energies at several volumes |

`EQUATION_OF_STATE_FIT` is an analysis, not a simulation: it runs no model itself, it only fits the results of its parent simulations.

### Physical model

`COMPUTATIONAL_METHOD` is the parent of all methods and has no properties of its own.

| Type | Parent | Holds |
|-|-|-|
| `ELECTRONIC_STRUCTURE_METHOD` | `COMPUTATIONAL_METHOD` | spin, relativity, dispersion correction |
| `DFT_METHOD` | `ELECTRONIC_STRUCTURE_METHOD` | exchange-correlation functional, Hubbard settings |
| `INTERATOMIC_POTENTIAL_METHOD` | `COMPUTATIONAL_METHOD` | a link to an `INTERATOMIC_POTENTIAL` |

The object type says what kind of method it is, so there is no separate method type property. `XC_FUNCTIONAL` names the whole functional, including vdW-DF functionals such as optB88-vdW. A nonlocal kernel added to another functional (for example SCAN+rVV10) cannot be recorded yet.

### Numerical settings

`ELECTRONIC_STRUCTURE_PARAMETERS`, `GEOMETRY_OPTIMIZATION_PARAMETERS`, `MOLECULAR_DYNAMICS_PARAMETERS` and `EQUATION_OF_STATE_FIT_PARAMETERS` are subtypes of `PARAMETER_SET`. `PSEUDOPOTENTIAL` and `INTERATOMIC_POTENTIAL` are parameter sets too, and are linked from the electronic structure parameters and the interatomic potential method.

### Systems

`SIMULATED_SYSTEM` is the model of a material at any length scale. Its only own property is `REPRESENTED_MATERIAL`, the real material or sample it is a model of. `ATOMIC_SCALE_SYSTEM` is the atomic-scale subtype and holds the composition, cell and symmetry. Positions, velocities and species are not properties: the structure file is attached to the object.

### Results

The results types are subtypes of `CALCULATION_DATUM`: `SINGLE_POINT_RESULTS`, `GEOMETRY_OPTIMIZATION_RESULTS`, `MOLECULAR_DYNAMICS_RESULTS` and `EQUATION_OF_STATE_FIT_RESULTS`. Monte Carlo and NEB runs have no results type yet.

## How the objects are linked

| Link | From | To |
|-|-|-|
| `COMPUTATIONAL_METHOD` | any computation | a method subtype |
| `*_PARAMETERS` | a run | its parameter set |
| `INITIAL_SYSTEM` | single point, geometry optimization, MD, Monte Carlo | the system at the start |
| `FINAL_SYSTEM` | geometry optimization, MD, Monte Carlo | the system at the end |
| `SIMULATED_SYSTEM` | any simulation | all systems involved |
| `*_RESULTS` | a run | its results object |
| `DESCRIBED_SYSTEM` | results | the system the results are about |
| `REPRESENTED_MATERIAL` | a simulated system | a `MATERIAL` or `SAMPLE` |
| `EXECUTED_ON` | any computation | an `HPC` |
| openBIS parents | a computation | the computations whose outputs it used |

Things to know:

- In openBIS an OBJECT property only accepts the exact type it names, not its subtypes. So `COMPUTATIONAL_METHOD`, the system links and `REPRESENTED_MATERIAL` accept any object type (`object_code="(ALL)"`). openBIS does not check the linked type, so use the intended subtypes.
- When a run continues from another one, its `INITIAL_SYSTEM` is the same object as the earlier run's `FINAL_SYSTEM`, not a copy, and the earlier run is its parent.
- A single point calculation has only one configuration, so it has no `FINAL_SYSTEM`.
- A NEB run lists both end points and the images in `SIMULATED_SYSTEM`. It has no initial or final system, because both end points are inputs.
- An equation of state fit has one parent simulation per volume. Its results describe the reference structure that was scaled.

## Crosswalk

| Concept | nomad-simulations | v1 | PMDco and related ontologies |
|-|-|-|-|
| The run | `Simulation` | `SIMULATION` and its subtypes | simulation process (PMD_0000933), a computing process (PMD_0000583) |
| Kind of run | workflows `SinglePoint`, `GeometryOptimization`, `MolecularDynamics`, `EquationOfState` | the `SIMULATION` subtypes and `EQUATION_OF_STATE_FIT` | no IRI; the matching PMDco classes are deprecated |
| Physical model | `ModelMethod` (`DFT`, `ForceField`, `contributions`) | `COMPUTATIONAL_METHOD` subtypes | simulation method specification (PMD_0000931) on the base type |
| Numerical settings | `numerical_settings` (`KMesh`, `Smearing`, `SelfConsistency`, `Pseudopotential`) and the workflow `method` | `PARAMETER_SET` subtypes | part of the plan specification |
| Run to model and settings | (subsections of `Simulation`) | `COMPUTATIONAL_METHOD`, `*_PARAMETERS` | executes (STATO_0000102); not set in the code yet |
| Structure | `ModelSystem` | `ATOMIC_SCALE_SYSTEM` | CMSO atomic scale sample, a subclass of computational sample |
| Start of a run | workflow `method.initial_system` | `INITIAL_SYSTEM` | has specified input (OBI_0000293) |
| End of a run | (no dedicated field) | `FINAL_SYSTEM` | has specified output (OBI_0000299) |
| Material it models | (not modelled) | `REPRESENTED_MATERIAL` | is about (IAO_0000136) |
| Results | workflow `results`, `Outputs` | results types | calculation datum (PMD_0025035), linked by has specified output (OBI_0000299) |
| System the results describe | `Outputs.model_system_ref` | `DESCRIBED_SYSTEM` | is about (IAO_0000136) |
| Program | `Program` | `SOFTWARE` | software (IAO_0000010) |
| Where it ran | (not modelled) | `HPC` via `EXECUTED_ON` | computing device (PMD_0000582), has participant (RO_0000057) |
| Run times | `wall_start`, `wall_end`, `cpu1_start`, `cpu1_end` | `WALLTIME_H`, `CORE_TIME_H` | |
| Runs that build on each other | workflow tasks | openBIS parents | the same system object is output of one run and input of the next; precedes (BFO_0000063) for the order |

PMDco deprecated its specific simulation classes (Monte Carlo, structural optimization, ab initio and empirical potential MD) in [issue #533](https://github.com/materialdigital/core-ontology/issues/533), so the run subtypes carry no IRI. The released `pmdco-full.ttl` may still list them as active until the next release.

CMSO also has `hasMaterial`, but its target is a theoretical material, not a real sample, so it is not the same as `REPRESENTED_MATERIAL`.

### ModelSystem and ATOMIC_SCALE_SYSTEM

| nomad-simulations `ModelSystem` | v1 `ATOMIC_SCALE_SYSTEM` |
|-|-|
| `type` | `SYSTEM_TYPE` (`active_atom`, `monomer`, `molecule / cluster` and `unavailable` have no v1 term) |
| `n_particles`, `total_charge`, `total_spin_multiplicity` | `N_PARTICLES`, `TOTAL_CHARGE`, `TOTAL_SPIN_MULTIPLICITY` |
| `chemical_formula` | `CHEMICAL_FORMULA_*` |
| `lattice_vectors`, `periodic_boundary_conditions`, `volume` | `LATTICE_VECTORS`, `PERIODIC_A/B/C`, `CELL_VOLUME` |
| `symmetry` (`GlobalCrystalSymmetry`) | the properties in "Symmetry Details" |
| `lattice_type` = `r - trigonal` | `LATTICE_TYPE` = `HEXAGONAL` with `LATTICE_CENTERING` = `RHOMBOHEDRAL` |
| `dimensionality` | not stored: it follows from `SYSTEM_TYPE` |
| `positions`, `velocities`, `particle_states`, `sub_systems`, `representations` | in the attached structure file |
| `is_representative`, `time_step`, `branch_label`, `branch_depth` | not needed: each object is one system, and the link pointing to it gives its role |

## Code reference

How v1 properties correspond to VASP and LAMMPS input and output. LAMMPS values assume `units metal` (time in ps, pressure in bar).

| v1 code | VASP | LAMMPS |
|-|-|-|
| `PSEUDOPOTENTIALS` | POTCAR | |
| `PLANE_WAVE_CUTOFF` | ENCUT | |
| `KPOINT_MESH_TYPE` | KPOINTS mode, KGAMMA | |
| `KPOINT_SPACING` | KSPACING | |
| `SYMMETRY_USAGE` | ISYM: `CRYSTAL_SYMMETRY` = 1, 2, 3; `TIME_REVERSAL_ONLY` = 0; `NONE` = -1 | |
| `OCCUPATION_SCHEME` | ISMEAR: `GAUSSIAN` = 0; `FERMI_DIRAC` = -1; `METHFESSEL_PAXTON` > 0; `TETRAHEDRON` = -4; `TETRAHEDRON_BLOECHL` = -5; `FIXED` = -2 | |
| `SMEARING_WIDTH` | SIGMA | |
| `METHFESSEL_PAXTON_ORDER` | positive ISMEAR | |
| `N_BANDS` | NBANDS | |
| `ELECTRONIC_ALGORITHM` | ALGO: `BLOCKED_DAVIDSON` = Normal; `RMM_DIIS` = VeryFast; `BLOCKED_DAVIDSON_THEN_RMM_DIIS` = Fast; `ALL_BAND_CONJUGATE_GRADIENT` = All; `EXACT_DIAGONALIZATION` = Exact | |
| `SCF_ENERGY_CONVERGENCE` | EDIFF | |
| `MAX_SCF_ITERATIONS` | NELM | |
| `GEOMETRY_OPTIMIZATION_ALGORITHM` | IBRION: `QUASI_NEWTON_RMM_DIIS` = 1; `CONJUGATE_GRADIENT` = 2; `DAMPED_MOLECULAR_DYNAMICS` = 3 | |
| `FORCE_CONVERGENCE` | absolute value of a negative EDIFFG | minimize ftol |
| `FORCE_CONVERGENCE_NORM` | `MAX_ATOM_NORM` | min_modify norm: `MAX_ATOM_NORM` = max; `MAX_COMPONENT` = inf; `GLOBAL_VECTOR_NORM` = two (default) |
| `IONIC_ENERGY_CONVERGENCE` | positive EDIFFG | |
| `IONIC_RELATIVE_ENERGY_CONVERGENCE` | | minimize etol |
| `MAX_IONIC_STEPS` | NSW | minimize maxiter |
| `VELOCITY_INITIALIZATION_TEMPERATURE` | | velocity create |
| `TARGET_TEMPERATURE_START`, `TARGET_TEMPERATURE_END` | | fix nvt/npt Tstart, Tstop |
| `TARGET_PRESSURE_START`, `TARGET_PRESSURE_END` | | fix npt Pstart, Pstop (bar; 1 GPa = 10000 bar) |
| `TIME_STEP` | POTIM (fs; divide by 1000) | timestep |
| `N_TIME_STEPS` | NSW | |
| `THERMOSTAT_TIME_CONSTANT` | | fix langevin damp |
| `MAX_FORCE_COMPONENT` | | thermo fmax |
| `FORCE_VECTOR_NORM`, `AVERAGE_FORCE_VECTOR_NORM` | | thermo fnorm |
| `FINAL_POTENTIAL_ENERGY` | | thermo pe |
| `FINAL_PRESSURE` | OUTCAR "external pressure" (kbar; 1 GPa = 10 kbar) | |
| `TOTAL_FREE_ENERGY` | free energy TOTEN | |
| `TOTAL_ENERGY_WITHOUT_ENTROPY` | energy without entropy | |
| `TOTAL_ENERGY_ZERO_SMEARING` | energy(sigma->0) | |
| `FERMI_ENERGY` | E-fermi | |

## Notes on results

- **Total magnetic moment** is only stored for collinear spin-polarized calculations. In noncollinear calculations the moment is a vector.
- **Electronic energies**: without smearing the three total energies are the same. VASP energies are relative to the PAW reference atoms, so only compare runs that used the same POTCARs.
- **Final pressure**: codes differ in the sign of the stress they print. Check the convention of the source.
- **Bulk modulus** from scaling the cell equally in all directions is only the true bulk modulus for cubic cells with relaxed atomic positions. See `EOS_STRAIN_AXES`.
