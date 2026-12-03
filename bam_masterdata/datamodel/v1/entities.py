# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Entity*
# ├── Context
# │   ├── Software
# │   ├── ParameterSet
# │   │   ├── Pseudopotential
# │   │   ├── InteratomicPotential
# │   │   ├── ElectronicStructureParameters
# │   │   ├── GeometryOptimizationParameters
# │   │   ├── MolecularDynamicsParameters
# │   │   └── EquationOfStateFitParameters
# │   ├── Classification
# │   ├── Document
# │   ├── Method
# │   │   └── ComputationalMethod
# │   │       ├── ElectronicStructureMethod
# │   │       │   └── DFTMethod
# │   │       └── InteratomicPotentialMethod
# │   ├── SimulatedSystem
# │   │   └── AtomicScaleSystem
# │   └── DataItem
# │       ├── CalculationDatum
# │       │   ├── SinglePointResults
# │       │   ├── GeometryOptimizationResults
# │       │   ├── MolecularDynamicsResults
# │       │   └── EquationOfStateFitResults
# │       └── MeasurementDatum
# ├── Location
# └── MaterialEntity
#     ├── GentechFacility
#     ├── Organization
#     │   └── BAMOrganization
#     ├── Organism
#     │   └── Animal
#     │       └── Person
#     │           └── BAMPerson
#     └── PhysicalObject
#         ├── Device
#         │   ├── Instrument
#         │   ├── Sensor
#         │   ├── Equipment
#         │   └── HPC
#         ├── Sample
#         ├── Material
#         └── Chemical
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.base_objects import Entity
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class Context(Entity):
    defs = ObjectTypeDef(
        code="CONTEXT",
        description="A Context is an entity that represents information about "
        "entities or activities and provides descriptive, configurational, or classificatory context.",
        generated_code_prefix="CONTX",
        iri=["http://purl.obolibrary.org/obo/IAO_0000030"],
    )


class Software(Context):
    defs = ObjectTypeDef(
        code="SOFTWARE",
        description="A Software is a context that specifies a computer program or library, in a given version, which "
        "can be executed to carry out a computational activity.",
        generated_code_prefix="SOFTW",
        iri=["http://purl.obolibrary.org/obo/IAO_0000010"],
        prev_versions=["SOFTWARE_CODE:v0"],
    )

    version = PropertyTypeAssignment(
        code="VERSION",
        data_type="VARCHAR",
        property_label="Version",
        description="Version identifier of the entity, such as a release number or a date.",
        mandatory=False,
        section="Software Details",
        prev_versions=["VERSION:v0"],
    )

    license = PropertyTypeAssignment(
        code="LICENSE",
        data_type="VARCHAR",
        property_label="License",
        description="License under which the entity is distributed.",
        mandatory=False,
        section="Software Details",
        prev_versions=["LICENSE:v0"],
    )

    link = PropertyTypeAssignment(
        code="LINK",
        data_type="HYPERLINK",
        property_label="Link",
        description="Website or download location of the entity, such as the project page or a repository.",
        mandatory=False,
        section="Software Details",
        prev_versions=["SOURCE_LINK:v0"],
    )

    software_name = PropertyTypeAssignment(
        code="SOFTWARE_NAME",
        data_type="VARCHAR",
        property_label="Software name",
        description="Name of the program without its version, such as VASP or LAMMPS.",
        mandatory=False,
        section="Software Details",
        prev_versions=["SOFTWARE_NAME:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from SOFTWARE_CODE:v0):
    # REFERENCE


class ParameterSet(Context):
    defs = ObjectTypeDef(
        code="PARAMETER_SET",
        description="A ParameterSet is a context that specifies a set of parameters, which can be used to configure "
        "an activity or an entity.",
        generated_code_prefix="PARAM_SET",
        prev_versions=["PARAMETER_SET:v0"],
    )

    generic_parameters = PropertyTypeAssignment(
        code="GENERIC_PARAMETERS",
        data_type="JSON",
        property_label="Generic Parameters",
        description="A JSON object containing generic parameters.",
        mandatory=False,
        section="Parameter Set Details",
    )

    # Properties from v0 that need to be migrated to v1 (from PARAMETER_SET:v0):
    # PARAMETER_SET.SPREADSHEET


class Classification(Context):
    defs = ObjectTypeDef(
        code="CLASSIFICATION",
        description="A Classification is a context that specifies a category, or label which can be "
        "used to classify entities or activities.",
        generated_code_prefix="CLASSIF",
    )


class Document(Context):
    defs = ObjectTypeDef(
        code="DOCUMENT",
        description="A Document is a context that specifies a document, which can be used to provide "
        "information about entities or activities.",
        generated_code_prefix="DOCUM",
        iri=["http://purl.obolibrary.org/obo/IAO_0000310"],
        prev_versions=["DOCUMENT:v0"],
    )

    document_type = PropertyTypeAssignment(
        code="DOCUMENT_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DOCUMENT_TYPE",
        property_label="Document Type",
        description="Type of the document, such as a publication, a report, or a protocol.",
        mandatory=False,
        section="Document Details",
        prev_versions=["DOCUMENT_TYPE:v0"],
    )

    version = PropertyTypeAssignment(
        code="VERSION",
        data_type="VARCHAR",
        property_label="Version",
        description="Version identifier of the entity, such as a release number or a date.",
        mandatory=False,
        section="Document Details",
        prev_versions=["VERSION:v0"],
    )

    authors = PropertyTypeAssignment(
        code="AUTHOR",
        data_type="VARCHAR",
        property_label="Authors",
        description="Author of the entity.",
        mandatory=False,
        section="Document Details",
        # multivalued=True,  # ! no multivalued VARCHAR (check openBIS 7 property type)
        prev_versions=["AUTHOR:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from DOCUMENT:v0):
    # DOCUMENT_ID
    # AUTHOR_PERSON
    # DOCUMENT_LINK


class Method(Context):
    defs = ObjectTypeDef(
        code="METHOD",
        description="A Method is a context that specifies a procedure or technique "
        "for carrying out an activity",
        generated_code_prefix="METHO",
        prev_versions=["TEST_METHOD:v0"],
    )

    # Properties from v0 not migrated (from MEASURING_INSTRUMENT:v0)
    # INSTRUMENT_CLASSIFICATION
    # TEST_METHOD_KIND


class Location(Entity):
    defs = ObjectTypeDef(
        code="LOCATION",
        description="A Location is an entity that specifies a physical or spatial place, which can be used to "
        "describe where an entity is located or where an activity takes place.",
        generated_code_prefix="LOCAT",
        iri=["http://purl.obolibrary.org/obo/BFO_0000029"],
    )

    coordinates = PropertyTypeAssignment(
        code="COORDINATES",
        data_type="JSON",
        property_label="Coordinates",
        description="Coordinates of the location, defined by latitude and longitude.",
        mandatory=False,
        section="Location Details",
    )


class MaterialEntity(Entity):
    defs = ObjectTypeDef(
        code="MATERIAL_ENTITY",
        description="A MaterialEntity is an entity that has some portion of matter as a proper or improper "
        "continuant part, and persists through time while possibly gaining or losing parts.",
        generated_code_prefix="MAT_ENT",
        iri=["http://purl.obolibrary.org/obo/BFO_0000040"],
    )


class GentechFacility(MaterialEntity):
    defs = ObjectTypeDef(
        code="GENTECH_FACILITY",
        description="A GentechFacility is a material entity equipped for "
        "genetic engineering work in a contained system and provided with "
        "measures to contain the organisms used in that work",
        generated_code_prefix="GENT_FAC",
        prev_versions=["BAM_GENTECH_FACILITY:v0"],
    )

    gentech_safety_level = PropertyTypeAssignment(
        code="GENTECH_SAFETY_LEVEL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="GENTECH_SAFETY_LEVEL",
        property_label="Genetic engineering safety level",
        description="""Safety level applicable to genetic engineering work carried out in this facility""",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_SAFETY_LEVEL:v0"],
    )

    gentech_project_lead = PropertyTypeAssignment(
        code="GENTECH_PROJECT_LEAD",
        data_type="OBJECT",
        object_code="PERSON",
        property_label="Genetic engineering project leader",
        description="""Person appointed to plan, direct or supervise genetic engineering work carried out in this facility""",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_PROJECT_LEAD:v0"],
    )

    gentech_biosafety_officer = PropertyTypeAssignment(
        code="GENTECH_BIOSAFETY_OFFICER",
        data_type="OBJECT",
        object_code="PERSON",
        property_label="Biosafety officer",
        description="""Person appointed to oversee the project leader's biosafety duties and advise the operator on biological safety""",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_BIOSAFETY_OFFICER:v0"],
    )


class Organization(MaterialEntity):
    defs = ObjectTypeDef(
        code="ORGANIZATION",
        description="An Organization is a material entity whose members are people or "
        "other organizations acting together under shared rules and roles "
        "to pursue common objectives",
        generated_code_prefix="ORGANIZ",
        iri=["http://purl.obolibrary.org/obo/OBI_0000245"],
    )


class BAMOrganization(Organization):
    defs = ObjectTypeDef(
        code="BAM_ORGANIZATION",
        description="A BAM organization is an organization that constitutes an internal "
        "organizational unit of the Bundesanstalt für Materialforschung "
        "und -prüfung (BAM)",
        generated_code_prefix="BAM_ORGANIZ",
    )

    bam_oe = PropertyTypeAssignment(  # ! not in bam-masterdata
        code="BAM_OE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="BAM_OE",
        property_label="BAM organizational entity",
        description="""BAM organizational entity (OE)""",
        mandatory=True,
        section="BAM Information",
        prev_versions=["BAM_OE:v0"],
    )


class Organism(MaterialEntity):
    defs = ObjectTypeDef(
        code="ORGANISM",
        description="An Organism is a material entity that is a living system, capable of growth, reproduction, "
        "and response to stimuli.",
        generated_code_prefix="ORGANIS",
        prev_versions=["ORGANISM:v0"],
    )

    # TODO add `ignore` to avoid useless Inventory Details properties for Organism-derived types


class Animal(Organism):
    defs = ObjectTypeDef(
        code="ANIMAL",
        description="An Animal is an organism that is a member of the kingdom Animalia, characterized by "
        "multicellularity, heterotrophy, and motility.",
        generated_code_prefix="ANIMAL",
    )


class Person(Animal):
    defs = ObjectTypeDef(
        code="PERSON",
        description="A Person is an animal that is a member of the species Homo sapiens.",
        generated_code_prefix="PERSON",
        prev_versions=["PERSON:v0"],
    )

    given_name = PropertyTypeAssignment(
        code="GIVEN_NAME",
        data_type="VARCHAR",
        property_label="Given Name",
        description="The given name of the person.",
        mandatory=True,
        section="Personal Details",
        prev_versions=["GIVEN_NAME:v0"],
    )

    family_name = PropertyTypeAssignment(
        code="FAMILY_NAME",
        data_type="VARCHAR",
        property_label="Family Name",
        description="The family name of the person.",
        mandatory=True,
        section="Personal Details",
        prev_versions=["FAMILY_NAME:v0"],
    )

    affiliation = PropertyTypeAssignment(
        code="AFFILIATION",
        data_type="VARCHAR",
        property_label="Affiliation",
        description="The affiliation of the person.",
        mandatory=True,
        section="Personal Details",
        prev_versions=["AFFILIATION:v0"],
    )

    email = PropertyTypeAssignment(
        code="EMAIL",
        data_type="VARCHAR",
        property_label="Email",
        description="The email address of the person.",
        mandatory=False,
        section="Personal Details",
        prev_versions=["EMAIL:v0"],
    )

    telephone = PropertyTypeAssignment(
        code="TELEPHONE",
        data_type="VARCHAR",
        property_label="Telephone",
        description="The telephone number of the person.",
        mandatory=False,
        section="Personal Details",
        prev_versions=["TELEPHONE:v0"],
    )

    address = PropertyTypeAssignment(
        code="ADDRESS",
        data_type="MULTILINE_VARCHAR",
        property_label="Address",
        description="The postal address of the person.",
        mandatory=False,
        section="Personal Details",
        prev_versions=["ADDRESS:v0"],
    )

    orcid = PropertyTypeAssignment(
        code="ORCID",
        data_type="VARCHAR",
        property_label="ORCID",
        description="The ORCID identifier of the person.",
        mandatory=False,
        section="Personal Details",
    )

    person_role = PropertyTypeAssignment(
        code="PERSON_ROLE",
        data_type="VARCHAR",
        property_label="Role",
        description="The role of the person in the context of a project or activity.",
        mandatory=False,
        section="Personal Details",
    )


class BAMPerson(Person):
    defs = ObjectTypeDef(
        code="BAM_PERSON",
        description="A BAMPerson is a person that is affiliated with the Bundesanstalt für Materialforschung und -prüfung (BAM).",
        generated_code_prefix="BAM_PERSON",
    )

    bam_organization = PropertyTypeAssignment(
        code="BAM_ORGANIZATION",
        data_type="OBJECT",
        object_code="BAM_ORGANIZATION",
        property_label="BAM organizational entity",
        description="The organizational unit of the person within BAM.",
        mandatory=False,
        section="Personal Details",
    )

    bam_username = PropertyTypeAssignment(
        code="BAM_USERNAME",
        data_type="VARCHAR",
        property_label="BAM Username",
        description="The username of the person within BAM's IT systems.",
        mandatory=False,
        section="Personal Details",
        prev_versions=["BAM_USERNAME:v0"],
    )

    bam_data_store_status = PropertyTypeAssignment(
        code="BAM_DATA_STORE_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="BAM_DATA_STORE_STATUS",
        property_label="BAM Data Store Status",
        description="The status of the person's data in BAM's data store, such as active or inactive.",
        mandatory=False,
        section="Personal Details",
        prev_versions=["BAM_DATA_STORE_USER_STATUS:v0"],
    )


class PhysicalObject(MaterialEntity):
    defs = ObjectTypeDef(
        code="PHYSICAL_OBJECT",
        description="A PhysicalObject is a material entity that is identified, handled, stored, or "
        "managed as a distinct physical item in a scientific or technical context.",
        generated_code_prefix="PHYS_OBJ",
    )

    manufacturer = PropertyTypeAssignment(
        code="MANUFACTURER",
        data_type="VARCHAR",
        property_label="Manufacturer",
        description="Organization that manufactured the item.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["MANUFACTURER:v0"],
    )

    supplier = PropertyTypeAssignment(
        code="SUPPLIER",
        data_type="VARCHAR",
        property_label="Supplier",
        description="Organization that supplied the item.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["SUPPLIER:v0"],
    )

    lot_number = PropertyTypeAssignment(
        code="LOT_NUMBER",
        data_type="VARCHAR",
        property_label="Lot number",
        description="Manufacturer or supplier batch/lot identifier.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["LOT_NUMBER:v0"],
    )

    location = PropertyTypeAssignment(
        code="LOCATION",
        data_type="OBJECT",
        object_code="LOCATION",
        property_label="Location",
        description="Physical location.",
        mandatory=False,
        section="Inventory Details",
    )

    responsible_persons = PropertyTypeAssignment(
        code="RESPONSIBLE_PERSON",
        data_type="OBJECT",
        object_code="PERSON",
        property_label="Responsible persons",
        description="Responsible persons.",
        mandatory=False,
        multivalued=True,
        section="Inventory Details",
        prev_versions=["RESPONSIBLE_PERSON:v0"],
    )


class Device(PhysicalObject):
    defs = ObjectTypeDef(
        code="DEVICE",
        description="A Device is a physical object that is designed and/or used to perform a technical function.",
        generated_code_prefix="DEVIC",
        iri=["https://w3id.org/pmd/co/PMD_0000602"],
    )

    device_model_name = PropertyTypeAssignment(
        code="DEVICE_MODEL_NAME",
        data_type="VARCHAR",
        property_label="Device model",
        description="Manufacturer's model designation of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["DEVICE_MODEL_NAME:v0", "MODEL_NAME:v0"],
    )

    serial_number = PropertyTypeAssignment(
        code="SERIAL_NUMBER",
        data_type="VARCHAR",
        property_label="Serial number",
        description="Manufacturer-assigned serial number of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["SERIAL_NUMBER:v0"],
    )

    inventory_number = PropertyTypeAssignment(
        code="INVENTORY_NUMBER",
        data_type="VARCHAR",
        property_label="Inventory number",
        description="Inventory number.",
        mandatory=False,
        section="Device Details",
        prev_versions=["BAM_INVENTORY_NUMBER:v0"],
    )

    mac_address = PropertyTypeAssignment(
        code="MAC_ADDRESS",
        data_type="VARCHAR",
        property_label="MAC address",
        description="Network interface MAC address of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["MAC_ADDRESS:v0"],
    )

    device_status = PropertyTypeAssignment(
        code="DEVICE_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DEVICE_STATUS",
        property_label="Device status",
        description="Current operational or availability status of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["INSTRUMENT_STATUS:v0", "EQUIPMENT_STATUS:v0"],
    )


class Instrument(Device):
    defs = ObjectTypeDef(
        code="INSTRUMENT",
        description="An Instrument is a device used to perform, support, or control an experimental "
        "activity. For example, microscopes, XRD instruments, spectrometer, etc, and it can be optionally "
        "used together with sensors to describe fully an experimental setup.",
        generated_code_prefix="INST",
        prev_versions=["INSTRUMENT:v0"],
    )

    last_calibration = PropertyTypeAssignment(
        code="LAST_CALIBRATION",
        data_type="DATE",
        property_label="Last calibration",
        description="Date on which the device was last calibrated.",
        mandatory=False,
        section="Calibration Details",
        prev_versions=["LAST_CALIBRATION:v0"],
    )

    calibration_status = PropertyTypeAssignment(
        code="CALIBRATION_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CALIBRATION_STATUS",
        property_label="Calibration status",
        description="Current calibration status of the device.",
        mandatory=False,
        section="Calibration Details",
    )

    # Properties from v0 that need to be migrated to v1 (from DEVICE:v0):
    # DFG_DEVICE_CODE
    # INVENTORY_NO
    # INVENTORY_NO_ADD


class Sensor(Device):
    defs = ObjectTypeDef(
        code="SENSOR",
        description="A Sensor is a device used to detect, measure, or record a physical, chemical, "
        "biological, or environmental quality. For example, cameras, thermocouples, pressure sensors, etc.",
        generated_code_prefix="SENS",
        prev_versions=["MEASURING_INSTRUMENT:v0"],
    )

    # Properties from v0 not migrated (from MEASURING_INSTRUMENT:v0)
    # INSTRUMENT_CLASSIFICATION
    # TEST_METHOD_KIND

    # Properties from v0 not migrated (from TESTING_EQUIPMENT:v0)
    # MEASUREMENT_QUANTITY


class Equipment(Device):
    defs = ObjectTypeDef(
        code="EQUIPMENT",
        description="An Equipment is a device used to support laboratory, technical, or operational work "
        "without performing a measurement itself. For example, glovebox, freezer, mixer, etc.",
        generated_code_prefix="EQUIP",
        prev_versions=["TOOL:v0"],
    )

    equipment_purpose = PropertyTypeAssignment(
        code="EQUIPMENT_PURPOSE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="EQUIPMENT_PURPOSE",
        property_label="Equipment purpose",
        description="Equipment purpose",
        mandatory=False,
        section="Equipment details",
        prev_versions=["TOOL_PURPOSE:v0"],
    )


class Sample(PhysicalObject):
    defs = ObjectTypeDef(
        code="SAMPLE",
        description="A Sample is a physical object that is identified and treated as a discrete unit as input "
        "and/or output in the context of a scientific activity.",
        generated_code_prefix="SAMP",
        prev_versions=["AUXILIARY_MATERIAL:v0", "SAMPLE:v0"],
    )

    sample_id = PropertyTypeAssignment(
        code="SAMPLE_ID",
        data_type="VARCHAR",
        property_label="Sample ID",
        description="The identifier of the sample.",
        mandatory=True,
        section="Sample Details",
        prev_versions=["SAMPLE_ID:v0"],
    )

    sample_geometry = PropertyTypeAssignment(
        code="SAMPLE_GEOMETRY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SAMPLE_GEOMETRY",
        property_label="Sample geometry",
        description="Geometric shape of the sample, used to classify its overall sample geometry.",
        mandatory=False,
        section="Sample Details",
        prev_versions=["SAMPLE_GEOMETRY:v0"],
    )

    sample_origin = PropertyTypeAssignment(
        code="SAMPLE_ORIGIN",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SAMPLE_ORIGIN",
        property_label="Sample origin",
        description="Origin of the sample, describing where or how the sampled material was obtained or produced.",
        mandatory=False,
        section="Sample Details",
        prev_versions=["SAMPLE_ORIGIN:v0"],
    )

    date_of_production = PropertyTypeAssignment(
        code="DATE_OF_PRODUCTION",
        data_type="DATE",
        property_label="Date of production",
        description="Date on which the sample was produced or prepared.",
        mandatory=False,
        section="Sample Details",
        prev_versions=[
            "PRODUCTION_DATE:v0",
            "DATE_OF_PRODUCTION:v0",
            "GMO_PRODUCTION_DATE:v0",
        ],
    )

    sample_status = PropertyTypeAssignment(
        code="SAMPLE_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SAMPLE_STATUS",
        property_label="Sample status",
        description="""Status of the sample""",
        mandatory=False,
        section="Sample Details",
        prev_versions=["TEST_OBJ_STATUS:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from SAMPLE:v0):
    # SAMPLE_ID_NUMBER
    # BARCODE_EXTERNAL
    # PHYSICAL_STATE

    # Properties from v0 that need to be migrated to v1 (from AUXILIARY_MATERIAL:v0):
    # AUXILIARY_MATERIAL_TYPE


class Material(PhysicalObject):
    defs = ObjectTypeDef(
        code="MATERIAL",
        description="A Material is a physical object that is composed of a physical substance or "
        "mixture of substances and that is characterized primarily by its composition, structure, "
        "and resulting properties for use, production, study, or processing in a scientific, technical, "
        "or industrial context.",
        generated_code_prefix="MATER",
        iri=["https://w3id.org/pmd/co/PMD_0000000"],
        prev_versions=["MATERIAL_V1:v0", "RAW_MATERIAL_CODE:v0"],
    )

    material_id = PropertyTypeAssignment(
        code="MATERIAL_ID",
        data_type="VARCHAR",
        property_label="Material ID",
        description="The identifier of the material.",
        mandatory=True,
        section="Material Details",
    )

    material_type = PropertyTypeAssignment(
        code="MATERIAL_TYPE",
        data_type="VARCHAR",
        property_label="Material Type",
        description="The type of the material, such as a chemical, a polymer, or a metal.",
        mandatory=False,
        section="Material Details",
    )

    material_composition = PropertyTypeAssignment(
        code="MATERIAL_COMPOSITION",
        data_type="JSON",
        property_label="Material Composition",
        description="The composition of the material, defined by its constituent substances and their proportions.",
        mandatory=False,
        section="Material Details",
    )

    # Properties from v0 that need to be migrated to v1 (from MATERIAL_V1:v0):
    # MAT_BONDING_TYPE
    # MAT_STRUCTURE
    # CHEM_SPECIES_BY_WT_IN_PCT
    # CHEM_SPECIES_BY_COMP_IN_PCT

    # Properties from v0 that need to be migrated to v1 (from RAW_MATERIAL_CODE:v0):
    # MATERIAL_NUMBER
    # MATERIAL_GROUP
    # CHARACTERISTICS


class Chemical(PhysicalObject):
    defs = ObjectTypeDef(
        code="CHEMICAL",
        description="A Chemical is a physical object that is composed of one or more chemical substances "
        "and is identified, used, produced, studied, or managed primarily according to its chemical "
        "composition or chemical identity.",
        generated_code_prefix="CHEM",
        iri=["http://purl.obolibrary.org/obo/CHEBI_24431"],
        prev_versions=["CHEMICAL:v0"],
    )

    iupac_name = PropertyTypeAssignment(
        code="IUPAC_NAME",
        data_type="VARCHAR",
        property_label="IUPAC name",
        description="Preferred or systematic IUPAC name of the chemical.",
        mandatory=False,
        section="Chemical Identity",
        prev_versions=["IUPAC_NAME:v0"],
    )

    chemical_formula_descriptive = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_DESCRIPTIVE",
        data_type="VARCHAR",
        property_label="Descriptive formula",
        description="Chemical formula in a human-readable form chosen by the author, such as Fe3C or CuSO4·5H2O.",
        mandatory=False,
        section="Chemical Identity",
        prev_versions=["CHEM_SPECIES_BY_N_ATOMS:v0"],
    )

    chemical_formula_reduced = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_REDUCED",
        data_type="VARCHAR",
        property_label="Reduced formula",
        description="Alphabetically sorted chemical formula with reduced integer proportions, such as CFe3.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_iupac = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_IUPAC",
        data_type="VARCHAR",
        property_label="IUPAC formula",
        description="Chemical formula with reduced proportions and the elements ordered by electronegativity following the IUPAC nomenclature.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_hill = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_HILL",
        data_type="VARCHAR",
        property_label="Hill formula",
        description="Chemical formula in Hill notation: carbon first, then hydrogen, then the other elements in alphabetical order.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_anonymous = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_ANONYMOUS",
        data_type="VARCHAR",
        property_label="Anonymous formula",
        description="Reduced formula with the elements ordered by proportion and replaced by letters, such as A2B for H2O.",
        mandatory=False,
        section="Chemical Identity",
    )

    cas_number = PropertyTypeAssignment(
        code="CAS_NUMBER",
        data_type="VARCHAR",
        property_label="CAS number",
        description="Chemical Abstracts Service registry number.",
        mandatory=False,
        section="Chemical Identifiers",
        prev_versions=["CAS_NUMBER:v0"],
    )

    inchi = PropertyTypeAssignment(
        code="INCHI",
        data_type="VARCHAR",
        property_label="InChI",
        description="International Chemical Identifier.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    inchi_key = PropertyTypeAssignment(
        code="INCHI_KEY",
        data_type="VARCHAR",
        property_label="InChIKey",
        description="Hashed representation of an InChI identifier.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    smiles = PropertyTypeAssignment(
        code="SMILES",
        data_type="VARCHAR",
        property_label="SMILES",
        description="SMILES representation of the chemical structure.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    canonical_smiles = PropertyTypeAssignment(
        code="CANONICAL_SMILES",
        data_type="VARCHAR",
        property_label="Canonical SMILES",
        description="Canonicalized SMILES representation of the chemical structure.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    pubchem_cid = PropertyTypeAssignment(
        code="PUBCHEM_CID",
        data_type="INTEGER",
        property_label="PubChem CID",
        description="PubChem compound identifier.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    pubchem_link = PropertyTypeAssignment(
        code="PUBCHEM_LINK",
        data_type="HYPERLINK",
        property_label="PubChem link",
        description="Link to the corresponding PubChem compound entry.",
        mandatory=False,
        section="Chemical Identifiers",
    )

    molar_mass_gmol = PropertyTypeAssignment(
        code="MOLAR_MASS_GMOL",
        data_type="REAL",
        units="g/mol",
        property_label="Molar mass",
        description="Molar mass of the chemical species.",
        mandatory=False,
        section="Chemical Properties",
        prev_versions=["MASS_MOLAR:v0"],
    )

    date_bottling = PropertyTypeAssignment(
        code="DATE_BOTTLING",
        data_type="DATE",
        property_label="Bottling date",
        description="Date on which the material was bottled.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["DATE_BOTTLING:v0"],
    )

    date_opening = PropertyTypeAssignment(
        code="DATE_OPENING",
        data_type="DATE",
        property_label="Opening date",
        description="Date on which the container was first opened.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["DATE_OPENING:v0"],
    )

    date_expiration = PropertyTypeAssignment(
        code="DATE_EXPIRATION",
        data_type="DATE",
        property_label="Expiration date",
        description="Date after which the material should not be used.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["DATE_EXPIRATION:v0"],
    )

    is_empty = PropertyTypeAssignment(
        code="IS_EMPTY",
        data_type="BOOLEAN",
        property_label="Is empty",
        description="Whether the inventory item has been depleted.",
        mandatory=False,
        section="Inventory Details",
        prev_versions=["SUBSTANCE_EMPTY:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from CHEMICAL:v0):
    # DENSITY_GRAM_PER_CUBIC_CM
    # CONCENTRATION
    # PRODUCT_CATEGORY
    # BARCODE_EXTERNAL


class Pseudopotential(ParameterSet):
    defs = ObjectTypeDef(
        code="PSEUDOPOTENTIAL",
        description="A Pseudopotential is a parameter set that specifies a pseudopotential or PAW dataset replacing the "
        "core electrons of a chemical species in electronic structure calculations.",
        generated_code_prefix="PSEUDO",
        prev_versions=["PSEUDOPOTENTIAL:v0"],
    )

    version = PropertyTypeAssignment(
        code="VERSION",
        data_type="VARCHAR",
        property_label="Version",
        description="Version identifier of the entity, such as a release number or a date.",
        mandatory=False,
        section="Pseudopotential Details",
        prev_versions=["VERSION:v0"],
    )

    license = PropertyTypeAssignment(
        code="LICENSE",
        data_type="VARCHAR",
        property_label="License",
        description="License under which the entity is distributed.",
        mandatory=False,
        section="Pseudopotential Details",
        prev_versions=["LICENSE:v0"],
    )

    chemical_species = PropertyTypeAssignment(
        code="CHEMICAL_SPECIES",
        data_type="VARCHAR",
        property_label="Chemical species",
        description="Chemical species described by the entity, given as element symbols such as Fe or C.",
        mandatory=False,
        section="Pseudopotential Details",
        multivalued=True,
        prev_versions=["CHEM_SPECIES_ADDRESSED:v0"],
    )

    pseudopotential_type = PropertyTypeAssignment(
        code="PSEUDOPOTENTIAL_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PSEUDOPOTENTIAL_TYPE",
        property_label="Pseudopotential type",
        description="Formalism of the pseudopotential, such as norm-conserving, ultrasoft, or PAW.",
        mandatory=False,
        section="Pseudopotential Details",
        prev_versions=["PSEUDOPOT_TYPE:v0"],
    )

    xc_functional = PropertyTypeAssignment(
        code="XC_FUNCTIONAL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="XC_FUNCTIONAL",
        property_label="Exchange-correlation functional",
        description="Exchange-correlation functional, such as PBE or HSE06.",
        mandatory=False,
        section="Generation",
        prev_versions=["ATOM_XC_FUNCTIONAL:v0"],
    )

    functional_compatibility = PropertyTypeAssignment(
        code="FUNCTIONAL_COMPATIBILITY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="JACOBS_LADDER",
        property_label="Functional compatibility",
        description="Families of exchange-correlation functionals the pseudopotential is meant to be used with.",
        mandatory=False,
        section="Pseudopotential Details",
        multivalued=True,
        prev_versions=["PSEUDOPOT_FUNC:v0"],
    )

    n_valence_electrons = PropertyTypeAssignment(
        code="N_VALENCE_ELECTRONS",
        data_type="REAL",
        property_label="Number of valence electrons",
        description="Number of valence electrons treated explicitly by the pseudopotential.",
        mandatory=False,
        section="Pseudopotential Details",
    )

    reference_configuration = PropertyTypeAssignment(
        code="REFERENCE_CONFIGURATION",
        data_type="VARCHAR",
        property_label="Reference configuration",
        description="Electronic configuration used to generate the pseudopotential, such as 3p6 3d7 4s1.",
        mandatory=False,
        section="Pseudopotential Details",
    )

    semicore_states = PropertyTypeAssignment(
        code="SEMICORE_STATES",
        data_type="VARCHAR",
        property_label="Semicore states",
        description="Semicore shells treated as valence states by the pseudopotential, such as 3p.",
        mandatory=False,
        section="Pseudopotential Details",
        prev_versions=["PSEUDOPOT_SEMICORE:v0"],
    )

    is_gw_optimized = PropertyTypeAssignment(
        code="IS_GW_OPTIMIZED",
        data_type="BOOLEAN",
        property_label="GW optimized",
        description="Whether the pseudopotential is optimized for GW and other excited-state calculations.",
        mandatory=False,
        section="Pseudopotential Details",
    )

    recommended_cutoff = PropertyTypeAssignment(
        code="RECOMMENDED_CUTOFF",
        data_type="REAL",
        property_label="Recommended cutoff",
        units="eV",
        description="Plane-wave cutoff energy for the wavefunctions recommended for the pseudopotential.",
        mandatory=False,
        section="Pseudopotential Details",
    )

    pseudization_scheme = PropertyTypeAssignment(
        code="PSEUDIZATION_SCHEME",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PSEUDIZATION_SCHEME",
        property_label="Pseudization scheme",
        description="Method used to generate the smooth part of the pseudopotential.",
        mandatory=False,
        section="Pseudopotential Details",
    )

    software_compatibility = PropertyTypeAssignment(
        code="SOFTWARE_COMPATIBILITY",
        data_type="VARCHAR",
        property_label="Software compatibility",
        description="Software that can use the entity as input.",
        mandatory=False,
        section="Pseudopotential Details",
        prev_versions=["SW_COMPATIBILITY:v0", "SFTW_COMPATIBILITY:v0"],
    )


class InteratomicPotential(ParameterSet):
    defs = ObjectTypeDef(
        code="INTERATOMIC_POTENTIAL",
        description="An InteratomicPotential is a parameter set that specifies a parametrized interatomic potential, such "
        "as an EAM potential file or a machine-learned potential, that gives energies and forces as a function of "
        "the atomic positions.",
        generated_code_prefix="IAP",
        prev_versions=["INTERATOMIC_POTENTIAL:v0"],
    )

    version = PropertyTypeAssignment(
        code="VERSION",
        data_type="VARCHAR",
        property_label="Version",
        description="Version identifier of the entity, such as a release number or a date.",
        mandatory=False,
        section="Interatomic Potential Details",
        prev_versions=["VERSION:v0"],
    )

    license = PropertyTypeAssignment(
        code="LICENSE",
        data_type="VARCHAR",
        property_label="License",
        description="License under which the entity is distributed.",
        mandatory=False,
        section="Interatomic Potential Details",
        prev_versions=["LICENSE:v0"],
    )

    interatomic_potential_type = PropertyTypeAssignment(
        code="INTERATOMIC_POTENTIAL_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="INTERATOMIC_POTENTIAL_TYPE",
        property_label="Interatomic potential type",
        description="Functional form of the interatomic potential.",
        mandatory=False,
        section="Interatomic Potential Details",
        prev_versions=["ATOM_POTENTIAL_STYLE:v0"],
    )

    is_general_purpose_model = PropertyTypeAssignment(
        code="IS_GENERAL_PURPOSE_MODEL",
        data_type="BOOLEAN",
        property_label="General-purpose model",
        description="Whether the potential is a machine-learned model trained to cover most of "
        "the periodic table, such as a foundation model. Only applies to machine-learned "
        "potentials.",
        mandatory=False,
        section="Interatomic Potential Details",
    )

    kim_id = PropertyTypeAssignment(
        code="KIM_ID",
        data_type="VARCHAR",
        property_label="OpenKIM ID",
        description="Identifier of the potential in the OpenKIM repository, such as EAM_Dynamo_Mendelev_2003_Fe__MO_546673549085_000.",
        mandatory=False,
        section="Interatomic Potential Details",
    )

    chemical_species = PropertyTypeAssignment(
        code="CHEMICAL_SPECIES",
        data_type="VARCHAR",
        property_label="Chemical species",
        description="Chemical species described by the entity, given as element symbols such as Fe or C.",
        mandatory=False,
        section="Interatomic Potential Details",
        multivalued=True,
        prev_versions=["CHEM_SPECIES_ADDRESSED:v0"],
    )

    link = PropertyTypeAssignment(
        code="LINK",
        data_type="HYPERLINK",
        property_label="Link",
        description="Website or download location of the entity, such as the project page or a repository.",
        mandatory=False,
        section="Interatomic Potential Details",
        prev_versions=["SOURCE_LINK:v0"],
    )

    software_compatibility = PropertyTypeAssignment(
        code="SOFTWARE_COMPATIBILITY",
        data_type="VARCHAR",
        property_label="Software compatibility",
        description="Software that can use the entity as input.",
        mandatory=False,
        section="Interatomic Potential Details",
        prev_versions=["SW_COMPATIBILITY:v0", "SFTW_COMPATIBILITY:v0"],
    )


class SimulatedSystem(Context):
    defs = ObjectTypeDef(
        code="SIMULATED_SYSTEM",
        description="A SimulatedSystem is a context that specifies the model of a material used in or produced by a "
        "computation, at any length scale. Its subtypes hold the properties of each kind of system.",
        generated_code_prefix="SIM_SYS",
        iri=["http://purls.helmholtz-metadaten.de/cmso/ComputationalSample"],
    )

    represented_material = PropertyTypeAssignment(
        code="REPRESENTED_MATERIAL",
        data_type="OBJECT",
        object_code="(ALL)",
        property_label="Represented material",
        description="Material or sample that this simulated system is a model of.",
        mandatory=False,
        section="System Details",
        multivalued=True,
        iri=["http://purl.obolibrary.org/obo/IAO_0000136"],
    )


# Particle positions, velocities, species, and sub-systems are not properties: they are attached as a structure
# file to the AtomicScaleSystem object.
class AtomicScaleSystem(SimulatedSystem):
    defs = ObjectTypeDef(
        code="ATOMIC_SCALE_SYSTEM",
        description="An AtomicScaleSystem is a simulated system at the atomic length scale: a set of particles, "
        "such as atoms, with their positions, cell, and periodicity.",
        generated_code_prefix="AT_SC_SYS",
        iri=["http://purls.helmholtz-metadaten.de/cmso/AtomicScaleSample"],
        prev_versions=[
            "MAT_SIM_STRUCTURE:v0",
            "MAT_SIM_STRUCTURE.CRYSTAL:v0",
            "MAT_SIM_STRUCTURE.AMORPHOUS:v0",
        ],
    )

    system_type = PropertyTypeAssignment(
        code="SYSTEM_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYSTEM_TYPE",
        property_label="System type",
        description="Physical kind of the system, such as molecule, surface, or bulk. The boundary conditions of "
        "the calculation are given by PERIODIC_A, PERIODIC_B and PERIODIC_C.",
        mandatory=False,
        section="System Details",
    )

    structural_order = PropertyTypeAssignment(
        code="STRUCTURAL_ORDER",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="STRUCTURAL_ORDER",
        property_label="Structural order",
        description="Long-range order of the atomic arrangement, as asserted by the author. Not applicable to atoms and molecules.",
        mandatory=False,
        section="System Details",
    )

    n_particles = PropertyTypeAssignment(
        code="N_PARTICLES",
        data_type="INTEGER",
        property_label="Number of particles",
        description="Number of particles, such as atoms, in the system.",
        mandatory=False,
        section="System Details",
        prev_versions=["N_ATOMS_TOTAL:v0"],
    )

    total_charge = PropertyTypeAssignment(
        code="TOTAL_CHARGE",
        data_type="INTEGER",
        property_label="Total charge",
        description="Net charge of the system in units of the elementary charge.",
        mandatory=False,
        section="System Details",
    )

    total_spin_multiplicity = PropertyTypeAssignment(
        code="TOTAL_SPIN_MULTIPLICITY",
        data_type="INTEGER",
        property_label="Total spin multiplicity",
        description="Spin multiplicity 2S+1 of the system, such as 1 for a singlet or 2 for a doublet.",
        mandatory=False,
        section="System Details",
    )

    chemical_formula_descriptive = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_DESCRIPTIVE",
        data_type="VARCHAR",
        property_label="Descriptive formula",
        description="Chemical formula in a human-readable form chosen by the author, such as Fe3C or CuSO4·5H2O.",
        mandatory=False,
        section="Chemical Formula",
        prev_versions=["CHEM_SPECIES_BY_N_ATOMS:v0"],
    )

    chemical_formula_reduced = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_REDUCED",
        data_type="VARCHAR",
        property_label="Reduced formula",
        description="Alphabetically sorted chemical formula with reduced integer proportions, such as CFe3.",
        mandatory=False,
        section="Chemical Formula",
    )

    chemical_formula_iupac = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_IUPAC",
        data_type="VARCHAR",
        property_label="IUPAC formula",
        description="Chemical formula with reduced proportions and the elements ordered by electronegativity following the IUPAC nomenclature.",
        mandatory=False,
        section="Chemical Formula",
    )

    chemical_formula_hill = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_HILL",
        data_type="VARCHAR",
        property_label="Hill formula",
        description="Chemical formula in Hill notation: carbon first, then hydrogen, then the other elements in alphabetical order.",
        mandatory=False,
        section="Chemical Formula",
    )

    chemical_formula_anonymous = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_ANONYMOUS",
        data_type="VARCHAR",
        property_label="Anonymous formula",
        description="Reduced formula with the elements ordered by proportion and replaced by letters, such as A2B for H2O.",
        mandatory=False,
        section="Chemical Formula",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R13.
    lattice_vectors = PropertyTypeAssignment(
        code="LATTICE_VECTORS",
        data_type="JSON",
        property_label="Lattice vectors",
        description="Lattice vectors of the cell in angstrom, as a 3x3 matrix whose rows are the vectors a, b, and c.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["SIM_CELL_VECTORS:v0"],
    )

    periodic_a = PropertyTypeAssignment(
        code="PERIODIC_A",
        data_type="BOOLEAN",
        property_label="Periodic along a",
        description="Whether periodic boundary conditions apply along the lattice vector a.",
        mandatory=False,
        section="Cell Details",
    )

    periodic_b = PropertyTypeAssignment(
        code="PERIODIC_B",
        data_type="BOOLEAN",
        property_label="Periodic along b",
        description="Whether periodic boundary conditions apply along the lattice vector b.",
        mandatory=False,
        section="Cell Details",
    )

    periodic_c = PropertyTypeAssignment(
        code="PERIODIC_C",
        data_type="BOOLEAN",
        property_label="Periodic along c",
        description="Whether periodic boundary conditions apply along the lattice vector c.",
        mandatory=False,
        section="Cell Details",
    )

    cell_volume = PropertyTypeAssignment(
        code="CELL_VOLUME",
        data_type="REAL",
        property_label="Cell volume",
        units="angstrom**3",
        description="Volume of the cell.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_VOLUME_IN_A3:v0", "SIM_CELL_VOLUME_IN_A3:v0"],
    )

    cell_length_a = PropertyTypeAssignment(
        code="CELL_LENGTH_A",
        data_type="REAL",
        property_label="Cell length a",
        units="angstrom",
        description="Length of the lattice vector a.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_PARAM_A_IN_A:v0"],
    )

    cell_length_b = PropertyTypeAssignment(
        code="CELL_LENGTH_B",
        data_type="REAL",
        property_label="Cell length b",
        units="angstrom",
        description="Length of the lattice vector b.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_PARAM_B_IN_A:v0"],
    )

    cell_length_c = PropertyTypeAssignment(
        code="CELL_LENGTH_C",
        data_type="REAL",
        property_label="Cell length c",
        units="angstrom",
        description="Length of the lattice vector c.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_PARAM_C_IN_A:v0"],
    )

    cell_angle_alpha = PropertyTypeAssignment(
        code="CELL_ANGLE_ALPHA",
        data_type="REAL",
        property_label="Cell angle alpha",
        units="degree",
        description="Angle between the lattice vectors b and c.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_ANGALPHA_IN_DEG:v0"],
    )

    cell_angle_beta = PropertyTypeAssignment(
        code="CELL_ANGLE_BETA",
        data_type="REAL",
        property_label="Cell angle beta",
        units="degree",
        description="Angle between the lattice vectors a and c.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_ANGBETA_IN_DEG:v0"],
    )

    cell_angle_gamma = PropertyTypeAssignment(
        code="CELL_ANGLE_GAMMA",
        data_type="REAL",
        property_label="Cell angle gamma",
        units="degree",
        description="Angle between the lattice vectors a and b.",
        mandatory=False,
        section="Cell Details",
        prev_versions=["LATTICE_ANGGAMMA_IN_DEG:v0"],
    )

    space_group_number = PropertyTypeAssignment(
        code="SPACE_GROUP_NUMBER",
        data_type="INTEGER",
        property_label="Space group number",
        description="International Tables number of the space group of the system, from 1 to 230.",
        mandatory=False,
        section="Symmetry Details",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R14.
    space_group_symbol = PropertyTypeAssignment(
        code="SPACE_GROUP_SYMBOL",
        data_type="VARCHAR",
        property_label="Space group symbol",
        description="International Tables symbol of the space group of the system, such as Fm-3m.",
        mandatory=False,
        section="Symmetry Details",
        prev_versions=["SPACE_GROUP:v0"],
    )

    point_group_symbol = PropertyTypeAssignment(
        code="POINT_GROUP_SYMBOL",
        data_type="VARCHAR",
        property_label="Point group symbol",
        description="Hermann-Mauguin symbol of the crystallographic point group, such as m-3m.",
        mandatory=False,
        section="Symmetry Details",
    )

    hall_symbol = PropertyTypeAssignment(
        code="HALL_SYMBOL",
        data_type="VARCHAR",
        property_label="Hall symbol",
        description="Hall symbol of the space group setting, such as -F 4 2 3.",
        mandatory=False,
        section="Symmetry Details",
    )

    hall_number = PropertyTypeAssignment(
        code="HALL_NUMBER",
        data_type="INTEGER",
        property_label="Hall number",
        description="Number from 1 to 530 identifying the Hall symbol of the space group setting.",
        mandatory=False,
        section="Symmetry Details",
    )

    lattice_type = PropertyTypeAssignment(
        code="LATTICE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LATTICE_TYPE",
        property_label="Lattice type",
        description="Crystal family of the Bravais lattice.",
        mandatory=False,
        section="Symmetry Details",
    )

    lattice_centering = PropertyTypeAssignment(
        code="LATTICE_CENTERING",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LATTICE_CENTERING",
        property_label="Lattice centering",
        description="Centering of the Bravais lattice.",
        mandatory=False,
        section="Symmetry Details",
    )

    strukturbericht_designation = PropertyTypeAssignment(
        code="STRUKTURBERICHT_DESIGNATION",
        data_type="VARCHAR",
        property_label="Strukturbericht designation",
        description="Strukturbericht classification of the structure, such as B3 or L10.",
        mandatory=False,
        section="Symmetry Details",
    )

    prototype_formula = PropertyTypeAssignment(
        code="PROTOTYPE_FORMULA",
        data_type="VARCHAR",
        property_label="Prototype formula",
        description="Formula of the prototype structure in the AFLOW encyclopedia of crystallographic prototypes.",
        mandatory=False,
        section="Symmetry Details",
    )

    prototype_aflow_id = PropertyTypeAssignment(
        code="PROTOTYPE_AFLOW_ID",
        data_type="VARCHAR",
        property_label="Prototype AFLOW ID",
        description="Identifier of the prototype structure in the AFLOW encyclopedia of crystallographic prototypes.",
        mandatory=False,
        section="Symmetry Details",
    )

    symmetry_tolerance = PropertyTypeAssignment(
        code="SYMMETRY_TOLERANCE",
        data_type="REAL",
        property_label="Symmetry tolerance",
        units="angstrom",
        description="Distance tolerance used to determine the symmetry.",
        mandatory=False,
        section="Symmetry Details",
    )

    symmetry_tool = PropertyTypeAssignment(
        code="SYMMETRY_TOOL",
        data_type="VARCHAR",
        property_label="Symmetry tool",
        description="Software used to determine the symmetry, such as spglib.",
        mandatory=False,
        section="Symmetry Details",
    )


class ComputationalMethod(Method):
    defs = ObjectTypeDef(
        code="COMPUTATIONAL_METHOD",
        description="A ComputationalMethod is a method that specifies the model solved in a computation. "
        "Its subtypes hold the properties of each kind of method.",
        generated_code_prefix="COMP_METH",
        iri=["https://w3id.org/pmd/co/PMD_0000931"],
    )


class ElectronicStructureMethod(ComputationalMethod):
    defs = ObjectTypeDef(
        code="ELECTRONIC_STRUCTURE_METHOD",
        description="An ElectronicStructureMethod is a computational method that solves for the electronic structure of a system.",
        generated_code_prefix="EL_STRUCT_METH",
    )

    dispersion_model = PropertyTypeAssignment(
        code="DISPERSION_MODEL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DISPERSION_MODEL",
        property_label="Dispersion model",
        description="Empirical dispersion correction added to the functional.",
        mandatory=False,
        section="Dispersion",
    )

    dispersion_damping = PropertyTypeAssignment(
        code="DISPERSION_DAMPING",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DISPERSION_DAMPING",
        property_label="Dispersion damping",
        description="Short-range damping function of the dispersion correction.",
        mandatory=False,
        section="Dispersion",
    )

    is_spin_polarized = PropertyTypeAssignment(
        code="IS_SPIN_POLARIZED",
        data_type="BOOLEAN",
        property_label="Spin-polarized",
        description="Whether the two spin channels are treated separately.",
        mandatory=False,
        section="Electronic Structure Details",
        prev_versions=["ATOM_SPIN_POLARIZED:v0"],
    )

    non_collinear_magnetism = PropertyTypeAssignment(
        code="NON_COLLINEAR_MAGNETISM",
        data_type="BOOLEAN",
        property_label="Non-collinear magnetism",
        description="Whether the magnetic moments are allowed to point in arbitrary directions.",
        mandatory=False,
        section="Electronic Structure Details",
        prev_versions=["ATOM_NON_COLL_MAG:v0"],
    )

    relativity_level = PropertyTypeAssignment(
        code="RELATIVITY_LEVEL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RELATIVITY_LEVEL",
        property_label="Relativity level",
        description="Relativistic treatment of the valence electrons.",
        mandatory=False,
        section="Relativity",
    )

    relativity_approximation = PropertyTypeAssignment(
        code="RELATIVITY_APPROXIMATION",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RELATIVITY_APPROXIMATION",
        property_label="Relativity approximation",
        description="Approximation or decoupling scheme of the relativistic treatment.",
        mandatory=False,
        section="Relativity",
    )


class DFTMethod(ElectronicStructureMethod):
    defs = ObjectTypeDef(
        code="DFT_METHOD",
        description="A DFTMethod is a computational method based on density functional theory.",
        generated_code_prefix="DFT_METH",
    )

    xc_functional = PropertyTypeAssignment(
        code="XC_FUNCTIONAL",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="XC_FUNCTIONAL",
        property_label="Exchange-correlation functional",
        description="Exchange-correlation functional, such as PBE or HSE06.",
        mandatory=False,
        section="XC Functional",
        prev_versions=["ATOM_XC_FUNCTIONAL:v0"],
    )

    xc_components = PropertyTypeAssignment(
        code="XC_COMPONENTS",
        data_type="VARCHAR",
        property_label="XC components",
        description="LibXC labels of the components of the exchange-correlation functional, such as XC_GGA_X_PBE.",
        mandatory=False,
        section="XC Functional",
        multivalued=True,
    )

    jacobs_ladder = PropertyTypeAssignment(
        code="JACOBS_LADDER",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="JACOBS_LADDER",
        property_label="Jacob's ladder",
        description="Highest rung of Jacob's ladder among the components of the exchange-correlation functional.",
        mandatory=False,
        section="XC Functional",
    )

    global_exact_exchange = PropertyTypeAssignment(
        code="GLOBAL_EXACT_EXCHANGE",
        data_type="REAL",
        property_label="Global exact exchange",
        description="Global fraction of exact (Hartree-Fock) exchange mixed into the functional.",
        mandatory=False,
        section="XC Functional",
    )

    hubbard_correction = PropertyTypeAssignment(
        code="HUBBARD_CORRECTION",
        data_type="BOOLEAN",
        property_label="Hubbard correction",
        description="Whether a Hubbard (DFT+U) correction is applied.",
        mandatory=False,
        section="Hubbard Interactions",
        prev_versions=["ATOM_XC_U_CORRECTION:v0"],
    )

    hubbard_parameters = PropertyTypeAssignment(
        code="HUBBARD_PARAMETERS",
        data_type="JSON",
        property_label="Hubbard parameters",
        description="Hubbard interactions as a list with one entry per corrected orbital, with the keys orbital, u_effective, u_interaction, and j_hunds_coupling, with energies in eV.",
        mandatory=False,
        section="Hubbard Interactions",
    )

    double_counting_correction = PropertyTypeAssignment(
        code="DOUBLE_COUNTING_CORRECTION",
        data_type="VARCHAR",
        property_label="Double counting correction",
        description="Double counting correction scheme of the Hubbard interactions, such as Dudarev or Liechtenstein.",
        mandatory=False,
        section="Hubbard Interactions",
    )


class InteratomicPotentialMethod(ComputationalMethod):
    defs = ObjectTypeDef(
        code="INTERATOMIC_POTENTIAL_METHOD",
        description="An InteratomicPotentialMethod is a computational method that uses an interatomic potential.",
        generated_code_prefix="IAP_METH",
    )

    interatomic_potential = PropertyTypeAssignment(
        code="INTERATOMIC_POTENTIAL",
        data_type="OBJECT",
        object_code="INTERATOMIC_POTENTIAL",
        property_label="Interatomic potential",
        description="Interatomic potential used, if the method type is an interatomic potential.",
        mandatory=False,
        section="Interatomic Potential",
    )


class HPC(Device):
    defs = ObjectTypeDef(
        code="HPC",
        description="An HPC is a device comprising a high-performance computing cluster "
        "used to execute computations.",
        generated_code_prefix="HPC",
        prev_versions=["HPC:v0"],
        iri=["https://w3id.org/pmd/co/PMD_0000582"],
    )

    operating_system = PropertyTypeAssignment(
        code="OPERATING_SYSTEM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OPERATING_SYSTEM",
        property_label="Operating system",
        description="Operating system of the nodes of the cluster.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["OPERATING_SYSTEM:v0"],
    )

    queuing_system = PropertyTypeAssignment(
        code="QUEUING_SYSTEM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="QUEUING_SYSTEM",
        property_label="Queuing system",
        description="Job scheduler used on the cluster.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["QUEUING_SYSTEM:v0"],
    )

    alias = PropertyTypeAssignment(
        code="ALIAS",
        data_type="VARCHAR",
        property_label="Alias",
        description="Alternative name of the entity, such as an abbreviation or nickname.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["ALIAS:v0"],
    )

    cpu_nodes_config = PropertyTypeAssignment(
        code="CPU_NODES_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="CPU node configuration",
        description="Configuration of the CPU nodes of the cluster, such as processor type, cores and memory per node.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["CPU_NODES_CONFIG:v0"],
    )

    gpu_nodes_config = PropertyTypeAssignment(
        code="GPU_NODES_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="GPU node configuration",
        description="Configuration of the GPU nodes of the cluster, such as GPU type and number of GPUs per node.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["GPU_NODES_CONFIG:v0"],
    )

    file_system_config = PropertyTypeAssignment(
        code="FILE_SYSTEM_CONFIG",
        data_type="MULTILINE_VARCHAR",
        property_label="File system configuration",
        description="Configuration of the file systems available on the cluster.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["FILE_SYSTEM_CONFIG:v0"],
    )

    external_address = PropertyTypeAssignment(
        code="HPC_EXT_PHYS_ADDRESS",
        data_type="VARCHAR",
        property_label="External HPC address",
        description="Physical address of the cluster when it is operated by an external institution.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["HPC_EXT_PHYS_ADDRESS:v0"],
    )

    external_contact = PropertyTypeAssignment(
        code="HPC_EXT_EMAIL_ADDRESS",
        data_type="VARCHAR",
        property_label="External HPC contact",
        description="Email address or point of contact of the cluster when it is operated by an external institution.",
        mandatory=False,
        section="HPC Details",
        prev_versions=["HPC_EXT_EMAIL_ADDRESS:v0"],
    )


class ElectronicStructureParameters(ParameterSet):
    defs = ObjectTypeDef(
        code="ELECTRONIC_STRUCTURE_PARAMETERS",
        description="ElectronicStructureParameters is a parameter set for electronic-structure calculations, "
        "including basis settings, pseudopotential or PAW datasets where used, Brillouin-zone sampling where "
        "applicable, occupations, and self-consistent field convergence. Basis definitions and code-specific "
        "settings without dedicated properties are stored in GENERIC_PARAMETERS. Pseudopotential or PAW datasets "
        "also affect the physical approximation, not only the numerics. The physical model itself (functional, "
        "spin treatment, DFT+U) is a DFTMethod.",
        generated_code_prefix="EL_PARAM",
    )

    pseudopotentials = PropertyTypeAssignment(
        code="PSEUDOPOTENTIALS",
        data_type="OBJECT",
        object_code="PSEUDOPOTENTIAL",
        property_label="Pseudopotentials",
        description="Pseudopotentials or PAW datasets, where used, one per chemical species.",
        mandatory=False,
        section="Pseudopotentials",
        multivalued=True,
    )

    plane_wave_cutoff = PropertyTypeAssignment(
        code="PLANE_WAVE_CUTOFF",
        data_type="REAL",
        property_label="Plane-wave cutoff",
        units="eV",
        description="Kinetic-energy cutoff of the plane-wave basis set for the wave functions. "
        "Applicable only when the wave functions use a plane-wave basis.",
        mandatory=False,
        section="Basis Set",
        iri=["https://purls.helmholtz-metadaten.de/asmo/EnergyCutoff"],
        prev_versions=["ATOM_E_CUTOFF_IN_EV:v0"],
    )

    # Migration: see docs/explanations/computation_schema.md, rule R2.
    kpoint_mesh_type = PropertyTypeAssignment(
        code="KPOINT_MESH_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="KPOINT_MESH_TYPE",
        property_label="K-point mesh type",
        description="How the k-points sampling the Brillouin zone are placed, such as a Gamma-centered or a "
        "Monkhorst-Pack mesh.",
        mandatory=False,
        section="Brillouin Zone Sampling",
        iri=["https://purls.helmholtz-metadaten.de/asmo/KPointMesh"],
    )

    # Migration: see docs/explanations/computation_schema.md, rule R3.
    kpoint_mesh_b1 = PropertyTypeAssignment(
        code="KPOINT_MESH_B1",
        data_type="INTEGER",
        property_label="K-point subdivisions along b1",
        description="Number of subdivisions of the k-point mesh along the first reciprocal lattice vector b1.",
        mandatory=False,
        section="Brillouin Zone Sampling",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R3.
    kpoint_mesh_b2 = PropertyTypeAssignment(
        code="KPOINT_MESH_B2",
        data_type="INTEGER",
        property_label="K-point subdivisions along b2",
        description="Number of subdivisions of the k-point mesh along the second reciprocal lattice vector b2.",
        mandatory=False,
        section="Brillouin Zone Sampling",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R3.
    kpoint_mesh_b3 = PropertyTypeAssignment(
        code="KPOINT_MESH_B3",
        data_type="INTEGER",
        property_label="K-point subdivisions along b3",
        description="Number of subdivisions of the k-point mesh along the third reciprocal lattice vector b3.",
        mandatory=False,
        section="Brillouin Zone Sampling",
    )

    kpoint_spacing = PropertyTypeAssignment(
        code="KPOINT_SPACING",
        data_type="REAL",
        property_label="K-point spacing",
        units="1/angstrom",
        description="Requested k-point spacing, if the mesh was generated from a spacing. The "
        "realized subdivisions are KPOINT_MESH_B1 to B3.",
        mandatory=False,
        section="Brillouin Zone Sampling",
        prev_versions=["ATOMISTIC_KPT_SPACIN_IN_1_A:v0"],
    )

    symmetry_usage = PropertyTypeAssignment(
        code="SYMMETRY_USAGE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="SYMMETRY_USAGE",
        property_label="Symmetry usage",
        description="Which symmetries are used to reduce the k-point sampling and to symmetrize quantities.",
        mandatory=False,
        section="Brillouin Zone Sampling",
    )

    occupation_scheme = PropertyTypeAssignment(
        code="OCCUPATION_SCHEME",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OCCUPATION_SCHEME",
        property_label="Occupation scheme",
        description="Method used to set the (partial) occupations of the Kohn-Sham orbitals, such as Gaussian "
        "smearing or the tetrahedron method.",
        mandatory=False,
        section="Occupations",
        prev_versions=["ELECTRONIC_SMEARING:v0"],
    )

    smearing_width = PropertyTypeAssignment(
        code="SMEARING_WIDTH",
        data_type="REAL",
        property_label="Smearing width",
        units="eV",
        description="Width of the smearing function. For Fermi-Dirac smearing it equals the "
        "electronic temperature times the Boltzmann constant. Not used by the tetrahedron methods without smearing.",
        mandatory=False,
        section="Occupations",
        prev_versions=["ATOM_SIGMA_IN_EV:v0"],
    )

    methfessel_paxton_order = PropertyTypeAssignment(
        code="METHFESSEL_PAXTON_ORDER",
        data_type="INTEGER",
        property_label="Methfessel-Paxton order",
        description="Order of the Methfessel-Paxton expansion, if that occupation scheme is used.",
        mandatory=False,
        section="Occupations",
    )

    n_bands = PropertyTypeAssignment(
        code="N_BANDS",
        data_type="INTEGER",
        property_label="Number of bands",
        description="Number of Kohn-Sham orbitals computed at each k-point.",
        mandatory=False,
        section="Self-Consistent Field",
    )

    electronic_algorithm = PropertyTypeAssignment(
        code="ELECTRONIC_ALGORITHM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ELECTRONIC_ALGORITHM",
        property_label="Electronic algorithm",
        description="Algorithm used to optimize the Kohn-Sham orbitals in the self-consistent field cycle.",
        mandatory=False,
        section="Self-Consistent Field",
        prev_versions=["ATOM_ELEC_MIN_ALGO:v0"],
    )

    scf_energy_convergence = PropertyTypeAssignment(
        code="SCF_ENERGY_CONVERGENCE",
        data_type="REAL",
        property_label="SCF energy convergence threshold",
        units="eV",
        description="The self-consistent field cycle stops when the total energy changes by less than this value "
        "between two iterations.",
        mandatory=False,
        section="Self-Consistent Field",
        prev_versions=["ATOM_EL_E_TOL_IN_EV:v0"],
    )

    max_scf_iterations = PropertyTypeAssignment(
        code="MAX_SCF_ITERATIONS",
        data_type="INTEGER",
        property_label="Maximum number of SCF iterations",
        description="Largest number of self-consistent field iterations per ionic step.",
        mandatory=False,
        section="Self-Consistent Field",
    )

    initial_wavefunctions_reused = PropertyTypeAssignment(
        code="INITIAL_WAVEFUNCTIONS_REUSED",
        data_type="BOOLEAN",
        property_label="Initial wave functions from a previous run",
        description="Whether the initial wave functions are read from a previous calculation.",
        mandatory=False,
        section="Self-Consistent Field",
        prev_versions=["ATOM_WAVEFUNC_REUSE:v0"],
    )

    initial_density_reused = PropertyTypeAssignment(
        code="INITIAL_DENSITY_REUSED",
        data_type="BOOLEAN",
        property_label="Initial charge density from a previous run",
        description="Whether the initial charge density is read from a previous calculation.",
        mandatory=False,
        section="Self-Consistent Field",
        prev_versions=["ATOM_CHGDENS_REUSE:v0"],
    )


class GeometryOptimizationParameters(ParameterSet):
    defs = ObjectTypeDef(
        code="GEOMETRY_OPTIMIZATION_PARAMETERS",
        description="GeometryOptimizationParameters is a parameter set that states which degrees of freedom "
        "of a structure may relax, the algorithm that moves them, and when the optimization counts as converged.",
        generated_code_prefix="GEO_OPT_PARAM",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R16.
    relaxation_degrees_of_freedom = PropertyTypeAssignment(
        code="RELAXATION_DEGREES_OF_FREEDOM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="RELAXATION_DEGREE_OF_FREEDOM",
        property_label="Relaxation degrees of freedom",
        description="Degrees of freedom of the structure that may change during the optimization: atomic "
        "positions, cell shape, cell volume.",
        mandatory=False,
        section="Degrees of Freedom",
        multivalued=True,
        iri=["https://purls.helmholtz-metadaten.de/asmo/RelaxationDOF"],
    )

    geometry_optimization_algorithm = PropertyTypeAssignment(
        code="GEOMETRY_OPTIMIZATION_ALGORITHM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="GEOMETRY_OPTIMIZATION_ALGORITHM",
        property_label="Geometry optimization algorithm",
        description="Algorithm used to move the nuclei, and the cell if allowed, towards a local energy minimum.",
        mandatory=False,
        section="Algorithm",
        prev_versions=["ATOM_IONIC_MIN_ALGO:v0"],
    )

    # Migration: see docs/explanations/computation_schema.md, rule R4.
    force_convergence = PropertyTypeAssignment(
        code="FORCE_CONVERGENCE",
        data_type="REAL",
        property_label="Force convergence threshold",
        units="eV/angstrom",
        description="The optimization stops when the force reduction given by FORCE_CONVERGENCE_NORM is below this "
        "value. Thresholds for different reductions are not comparable.",
        mandatory=False,
        section="Convergence",
    )

    force_convergence_norm = PropertyTypeAssignment(
        code="FORCE_CONVERGENCE_NORM",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="FORCE_CONVERGENCE_NORM",
        property_label="Force convergence norm",
        description="Reduction of the atomic forces compared with the force convergence threshold, such as the "
        "largest per-atom force norm or the norm of the 3N-dimensional force vector.",
        mandatory=False,
        section="Convergence",
    )

    # Migration: see docs/explanations/computation_schema.md, rule R5.
    ionic_energy_convergence = PropertyTypeAssignment(
        code="IONIC_ENERGY_CONVERGENCE",
        data_type="REAL",
        property_label="Ionic energy convergence threshold",
        units="eV",
        description="Absolute criterion: the optimization stops when the total energy changes by less than this "
        "value between two ionic steps. For a relative criterion use "
        "IONIC_RELATIVE_ENERGY_CONVERGENCE.",
        mandatory=False,
        section="Convergence",
    )

    ionic_relative_energy_convergence = PropertyTypeAssignment(
        code="IONIC_RELATIVE_ENERGY_CONVERGENCE",
        data_type="REAL",
        property_label="Ionic relative energy convergence threshold",
        description="Dimensionless relative criterion: the optimization stops when the energy change between two "
        "iterations, divided by the magnitude of the energy, is below this value.",
        mandatory=False,
        section="Convergence",
    )

    max_ionic_steps = PropertyTypeAssignment(
        code="MAX_IONIC_STEPS",
        data_type="INTEGER",
        property_label="Maximum number of ionic steps",
        description="Largest number of ionic steps the optimization may take. "
        "A requested upper bound, distinct from N_IONIC_STEPS, the number actually carried out.",
        mandatory=False,
        section="Convergence",
        prev_versions=["MAX_ITERS:v0"],
    )


class MolecularDynamicsParameters(ParameterSet):
    defs = ObjectTypeDef(
        code="MOLECULAR_DYNAMICS_PARAMETERS",
        description="MolecularDynamicsParameters is a parameter set that states the statistical ensemble to "
        "be sampled, the target conditions, the integration time step and length, and the thermostat and barostat "
        "algorithms used to approach the ensemble.",
        generated_code_prefix="MD_PARAM",
    )

    thermodynamic_ensemble = PropertyTypeAssignment(
        code="THERMODYNAMIC_ENSEMBLE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="THERMODYNAMIC_ENSEMBLE",
        property_label="Thermodynamic ensemble",
        description="Statistical ensemble the run is meant to sample, such as NVE, NVT, or NPT.",
        mandatory=False,
        section="Statistical Ensemble",
        iri=["https://purls.helmholtz-metadaten.de/asmo/StatisticalEnsemble"],
        prev_versions=["ATOM_MD_ENSEMBLE:v0"],
    )

    # Migration of the MD targets: see docs/explanations/computation_schema.md, rule R6.
    velocity_initialization_temperature = PropertyTypeAssignment(
        code="VELOCITY_INITIALIZATION_TEMPERATURE",
        data_type="REAL",
        property_label="Velocity initialization temperature",
        units="K",
        description="Temperature of the Maxwell-Boltzmann distribution from which the initial velocities are "
        "drawn. Not the measured instantaneous temperature at the start.",
        mandatory=False,
        section="Statistical Ensemble",
    )

    target_temperature_start = PropertyTypeAssignment(
        code="TARGET_TEMPERATURE_START",
        data_type="REAL",
        property_label="Target temperature at start",
        units="K",
        description="Target temperature of the thermostat at the start of the run.",
        mandatory=False,
        section="Statistical Ensemble",
    )

    target_temperature_end = PropertyTypeAssignment(
        code="TARGET_TEMPERATURE_END",
        data_type="REAL",
        property_label="Target temperature at end",
        units="K",
        description="Target temperature of the thermostat at the end of the run; equal to the start "
        "value for runs at constant temperature.",
        mandatory=False,
        section="Statistical Ensemble",
    )

    target_pressure_start = PropertyTypeAssignment(
        code="TARGET_PRESSURE_START",
        data_type="REAL",
        property_label="Target pressure at start",
        units="GPa",
        description="Hydrostatic target pressure of the barostat at the start of the run. A scalar "
        "describes only hydrostatic or equal-axis targets, not independently controlled stress components.",
        mandatory=False,
        section="Statistical Ensemble",
    )

    target_pressure_end = PropertyTypeAssignment(
        code="TARGET_PRESSURE_END",
        data_type="REAL",
        property_label="Target pressure at end",
        units="GPa",
        description="Hydrostatic target pressure of the barostat at the end of the run; equal to "
        "the start value for runs at constant pressure.",
        mandatory=False,
        section="Statistical Ensemble",
    )

    time_step = PropertyTypeAssignment(
        code="TIME_STEP",
        data_type="REAL",
        property_label="Time step",
        units="ps",
        description="Time step used to integrate the equations of motion of the nuclei.",
        mandatory=False,
        section="Integration",
        iri=["https://purls.helmholtz-metadaten.de/asmo/TimeStep"],
        prev_versions=["ATOM_MD_TIME_STP_IN_PS:v0"],
    )

    n_time_steps = PropertyTypeAssignment(
        code="N_TIME_STEPS",
        data_type="INTEGER",
        property_label="Number of time steps",
        description="Number of time steps to integrate.",
        mandatory=False,
        section="Integration",
    )

    simulated_time = PropertyTypeAssignment(
        code="SIMULATED_TIME",
        data_type="REAL",
        property_label="Simulated time",
        units="ps",
        description="Requested physical duration of the run, i.e. the requested number of time steps times the time "
        "step, assuming a constant time step. The duration actually reached can be shorter, for example if the run "
        "was interrupted; it follows from N_IONIC_STEPS of the MolecularDynamics.",
        mandatory=False,
        section="Integration",
        prev_versions=["ATOM_SIM_TIME_PS_IN_PS:v0"],
    )

    thermostat = PropertyTypeAssignment(
        code="THERMOSTAT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="THERMOSTAT",
        property_label="Thermostat",
        description="Algorithm used to control the temperature.",
        mandatory=False,
        section="Temperature Control",
        iri=["https://purls.helmholtz-metadaten.de/asmo/Thermostat"],
    )

    thermostat_time_constant = PropertyTypeAssignment(
        code="THERMOSTAT_TIME_CONSTANT",
        data_type="REAL",
        property_label="Thermostat time constant",
        units="ps",
        description="Characteristic relaxation time of the thermostat coupling. For Langevin dynamics, the damping "
        "time tau of the friction force -m v / tau, i.e. the inverse of a friction rate gamma in "
        "-m gamma v. If the friction is given as a coefficient zeta in -zeta v, the time is m / zeta instead.",
        mandatory=False,
        section="Temperature Control",
    )

    barostat = PropertyTypeAssignment(
        code="BAROSTAT",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="BAROSTAT",
        property_label="Barostat",
        description="Algorithm used to control the pressure.",
        mandatory=False,
        section="Pressure Control",
        iri=["https://purls.helmholtz-metadaten.de/asmo/Barostat"],
    )

    barostat_time_constant = PropertyTypeAssignment(
        code="BAROSTAT_TIME_CONSTANT",
        data_type="REAL",
        property_label="Barostat time constant",
        units="ps",
        description="Characteristic relaxation time of the barostat coupling.",
        mandatory=False,
        section="Pressure Control",
    )

    pressure_coupling = PropertyTypeAssignment(
        code="PRESSURE_COUPLING",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PRESSURE_COUPLING",
        property_label="Pressure coupling",
        description="Which cell degrees of freedom the barostat may change.",
        mandatory=False,
        section="Pressure Control",
    )


class EquationOfStateFitParameters(ParameterSet):
    defs = ObjectTypeDef(
        code="EQUATION_OF_STATE_FIT_PARAMETERS",
        description="EquationOfStateFitParameters is a parameter set that states the equation of state "
        "fitted to energy-volume data, which computed energy is fitted, and how the volumes were sampled.",
        generated_code_prefix="EOS_PARAM",
    )

    equation_of_state = PropertyTypeAssignment(
        code="EQUATION_OF_STATE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="EQUATION_OF_STATE",
        property_label="Equation of state",
        description="Equation-of-state model fitted to the energy-volume data, such as Birch-Murnaghan or Vinet.",
        mandatory=False,
        section="Fit",
        iri=["https://purls.helmholtz-metadaten.de/asmo/EquationOfStateFit"],
        prev_versions=["MURN_EQN_OF_STATE:v0"],
    )

    # Migration: see docs/explanations/computation_schema.md, rule R15.
    equation_of_state_order = PropertyTypeAssignment(
        code="EQUATION_OF_STATE_ORDER",
        data_type="INTEGER",
        property_label="Fit order",
        description="Order of the fitted polynomial, or order of the finite-strain expansion for Birch-Murnaghan "
        "and Poirier-Tarantola (such as 3 for third order). Its meaning depends on EQUATION_OF_STATE.",
        mandatory=False,
        section="Fit",
    )

    fitted_energy = PropertyTypeAssignment(
        code="FITTED_ENERGY",
        data_type="VARCHAR",
        property_label="Fitted energy",
        description="Which computed energy is fitted, such as the total energy extrapolated to zero smearing or "
        "the potential energy of a force field. Fits to different energies give different results.",
        mandatory=False,
        section="Fit",
    )

    n_volumes = PropertyTypeAssignment(
        code="EOS_N_VOLUMES",
        data_type="INTEGER",
        property_label="Number of volumes",
        description="Number of cell volumes, i.e. energy-volume data points.",
        mandatory=False,
        section="Volume Sampling",
        prev_versions=["MURN_N_DATA_POINTS:v0"],
    )

    relative_volume_range = PropertyTypeAssignment(
        code="EOS_RELATIVE_VOLUME_RANGE",
        data_type="REAL",
        property_label="Relative volume range",
        description="Largest relative change of the volume: the volumes span (1 - r) to (1 + r) times the "
        "reference volume, such as 0.1 for plus or minus 10 percent.",
        mandatory=False,
        section="Volume Sampling",
        iri=["https://purls.helmholtz-metadaten.de/asmo/VolumeRange"],
        prev_versions=["MURN_STRAINVOL_RANGE:v0"],
    )

    strain_axes = PropertyTypeAssignment(
        code="EOS_STRAIN_AXES",
        data_type="VARCHAR",
        property_label="Strain axes",
        description="Axes along which the cell is strained to change its volume, as given to the workflow; "
        "straining along all three axes scales the cell isotropically, which still constrains its shape.",
        mandatory=False,
        section="Volume Sampling",
        prev_versions=["MURN_STRAIN_AXES:v0"],
    )


class DataItem(Context):
    defs = ObjectTypeDef(
        code="DATA_ITEM",
        description="A DataItem is a context that records values intended to be a truthful statement about "
        "something, such as a measured or calculated result.",
        generated_code_prefix="DATA_ITEM",
        iri=["http://purl.obolibrary.org/obo/IAO_0000027"],
    )


class CalculationDatum(DataItem):
    defs = ObjectTypeDef(
        code="CALCULATION_DATUM",
        description="A CalculationDatum is a data item that is an output of a computation.",
        generated_code_prefix="CALC_DATUM",
        iri=["https://w3id.org/pmd/co/PMD_0025035"],
    )

    described_system = PropertyTypeAssignment(
        code="DESCRIBED_SYSTEM",
        data_type="OBJECT",
        object_code="(ALL)",
        property_label="Described system",
        description="Simulated system whose properties these results describe. "
        "Linked objects should be SimulatedSystem subtypes, such as AtomicScaleSystem.",
        mandatory=False,
        section="Results",
        iri=["http://purl.obolibrary.org/obo/IAO_0000136"],
    )


class MeasurementDatum(DataItem):
    defs = ObjectTypeDef(
        code="MEASUREMENT_DATUM",
        description="A MeasurementDatum is a data item that records the output of a measurement.",
        generated_code_prefix="MEAS_DATUM",
        iri=["http://purl.obolibrary.org/obo/IAO_0000109"],
    )


# Results shared by single point calculations, geometry optimizations, and molecular dynamics. Values refer to
# the final configuration; for a single point calculation that is its only configuration.

MAX_FORCE_NORM = PropertyTypeAssignment(
    code="MAX_FORCE_NORM",
    data_type="REAL",
    property_label="Maximum force norm",
    units="eV/angstrom",
    description="Largest norm of the force on a single atom in the final configuration.",
    mandatory=False,
    section="Results",
)

# Migration: see docs/explanations/computation_schema.md, rule R8.
MAX_FORCE_COMPONENT = PropertyTypeAssignment(
    code="MAX_FORCE_COMPONENT",
    data_type="REAL",
    property_label="Maximum force component",
    units="eV/angstrom",
    description="Largest absolute Cartesian component of the force on any atom in the final configuration.",
    mandatory=False,
    section="Results",
    prev_versions=["ATOM_FORCE_MAX_IN_EV_A:v0"],
)

FORCE_VECTOR_NORM = PropertyTypeAssignment(
    code="FORCE_VECTOR_NORM",
    data_type="REAL",
    property_label="Force vector norm",
    units="eV/angstrom",
    description="Euclidean norm of the 3N-dimensional vector of all atomic forces in the final configuration.",
    mandatory=False,
    section="Results",
    prev_versions=["ATOM_FIN_FNORM_IN_EV_A:v0"],
)

FINAL_PRESSURE = PropertyTypeAssignment(
    code="FINAL_PRESSURE",
    data_type="REAL",
    property_label="Final pressure",
    units="GPa",
    description="Hydrostatic pressure of the final configuration, with the convention that positive values mean "
    "the system is compressed and would expand if allowed, and negative values mean it would contract.",
    mandatory=False,
    section="Results",
    iri=["https://purls.helmholtz-metadaten.de/asmo/Pressure"],
    prev_versions=["ATOM_FIN_PRESS_IN_GPA:v0"],
)

# Migration of the v0 final energies: see docs/explanations/computation_schema.md, rule R11.
FINAL_POTENTIAL_ENERGY = PropertyTypeAssignment(
    code="FINAL_POTENTIAL_ENERGY",
    data_type="REAL",
    property_label="Final potential energy",
    units="eV",
    description="Potential energy of the final nuclear configuration as given by the referenced computational "
    "method, such as the energy of a force field. For molecular dynamics, the configuration of the last time step.",
    mandatory=False,
    section="Results",
    iri=["https://purls.helmholtz-metadaten.de/asmo/PotentialEnergy"],
)

SCF_CONVERGED = PropertyTypeAssignment(
    code="SCF_CONVERGED",
    data_type="BOOLEAN",
    property_label="SCF converged",
    description="Whether the self-consistent field cycle of the final configuration reached its convergence "
    "threshold.",
    mandatory=False,
    section="Electronic Structure Results",
)

N_IRREDUCIBLE_KPOINTS = PropertyTypeAssignment(
    code="N_IRREDUCIBLE_KPOINTS",
    data_type="INTEGER",
    property_label="Number of irreducible k-points",
    description="Number of k-points left after the mesh was reduced by the symmetry used in the calculation.",
    mandatory=False,
    section="Electronic Structure Results",
)

TOTAL_FREE_ENERGY = PropertyTypeAssignment(
    code="TOTAL_FREE_ENERGY",
    data_type="REAL",
    property_label="Total free energy",
    units="eV",
    description="Total energy of the final configuration including the electronic entropy term -TS of the "
    "smeared occupations.",
    mandatory=False,
    section="Electronic Structure Results",
)

TOTAL_ENERGY_WITHOUT_ENTROPY = PropertyTypeAssignment(
    code="TOTAL_ENERGY_WITHOUT_ENTROPY",
    data_type="REAL",
    property_label="Total energy without entropy",
    units="eV",
    description="Total free energy minus the electronic entropy term -TS.",
    mandatory=False,
    section="Electronic Structure Results",
)

TOTAL_ENERGY_ZERO_SMEARING = PropertyTypeAssignment(
    code="TOTAL_ENERGY_ZERO_SMEARING",
    data_type="REAL",
    property_label="Total energy extrapolated to zero smearing",
    units="eV",
    description="Total energy extrapolated to zero smearing width.",
    mandatory=False,
    section="Electronic Structure Results",
)

FERMI_ENERGY = PropertyTypeAssignment(
    code="FERMI_ENERGY",
    data_type="REAL",
    property_label="Fermi energy",
    units="eV",
    description="Fermi energy of the final configuration. For systems with a band gap, where in the gap it lies "
    "depends on the occupation scheme and code settings.",
    mandatory=False,
    section="Electronic Structure Results",
)

# Migration: see docs/explanations/computation_schema.md, rule R10.
TOTAL_MAGNETIC_MOMENT = PropertyTypeAssignment(
    code="TOTAL_MAGNETIC_MOMENT",
    data_type="REAL",
    property_label="Total magnetic moment",
    units="bohr_magneton",
    description="Total spin magnetic moment of the cell along the spin quantization axis of a collinear "
    "spin-polarized calculation.",
    mandatory=False,
    section="Electronic Structure Results",
)

N_IONIC_STEPS = PropertyTypeAssignment(
    code="N_IONIC_STEPS",
    data_type="INTEGER",
    property_label="Number of ionic steps",
    description="Number of ionic steps (geometry optimization steps or molecular dynamics time steps) actually "
    "carried out.",
    mandatory=False,
    section="Results",
    iri=["https://purls.helmholtz-metadaten.de/asmo/NumberOfIonicSteps"],
    prev_versions=["ATOMISTIC_IONIC_STEPS:v0", "ATOM_IONIC_STEPS:v0"],
)


class _SimulationResultValues:  # no defs: not an openBIS type
    max_force_norm = MAX_FORCE_NORM
    max_force_component = MAX_FORCE_COMPONENT
    force_vector_norm = FORCE_VECTOR_NORM
    final_pressure = FINAL_PRESSURE
    final_potential_energy = FINAL_POTENTIAL_ENERGY
    scf_converged = SCF_CONVERGED
    n_irreducible_kpoints = N_IRREDUCIBLE_KPOINTS
    total_free_energy = TOTAL_FREE_ENERGY
    total_energy_without_entropy = TOTAL_ENERGY_WITHOUT_ENTROPY
    total_energy_zero_smearing = TOTAL_ENERGY_ZERO_SMEARING
    fermi_energy = FERMI_ENERGY
    total_magnetic_moment = TOTAL_MAGNETIC_MOMENT


class SinglePointResults(_SimulationResultValues, CalculationDatum):
    defs = ObjectTypeDef(
        code="SINGLE_POINT_RESULTS",
        description="A SinglePointResults is a calculation datum holding the results of a single point calculation.",
        generated_code_prefix="SP_RES",
    )


class GeometryOptimizationResults(_SimulationResultValues, CalculationDatum):
    defs = ObjectTypeDef(
        code="GEOMETRY_OPTIMIZATION_RESULTS",
        description="A GeometryOptimizationResults is a calculation datum holding the results of a geometry "
        "optimization.",
        generated_code_prefix="GEO_OPT_RES",
    )

    n_ionic_steps = N_IONIC_STEPS

    geometry_converged = PropertyTypeAssignment(
        code="GEOMETRY_CONVERGED",
        data_type="BOOLEAN",
        property_label="Geometry converged",
        description="Whether the final configuration satisfies the convergence criteria of the optimization.",
        mandatory=False,
        section="Results",
    )

    optimization_stop_reason = PropertyTypeAssignment(
        code="OPTIMIZATION_STOP_REASON",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="OPTIMIZATION_STOP_REASON",
        property_label="Stop reason",
        description="Reason why the optimization stopped, as reported by the code.",
        mandatory=False,
        section="Results",
    )


class MolecularDynamicsResults(_SimulationResultValues, CalculationDatum):
    defs = ObjectTypeDef(
        code="MOLECULAR_DYNAMICS_RESULTS",
        description="A MolecularDynamicsResults is a calculation datum holding the results of a molecular dynamics "
        "run. Averages are over the time steps of the run.",
        generated_code_prefix="MD_RES",
    )

    n_ionic_steps = N_IONIC_STEPS

    average_temperature = PropertyTypeAssignment(
        code="AVERAGE_TEMPERATURE",
        data_type="REAL",
        property_label="Average temperature",
        units="K",
        description="Time average of the instantaneous temperature over the time steps of the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_MD_AVG_TEMP_IN_K:v0"],
    )

    average_pressure = PropertyTypeAssignment(
        code="AVERAGE_PRESSURE",
        data_type="REAL",
        property_label="Average pressure",
        units="GPa",
        description="Time average of the instantaneous pressure over the time steps of the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_AVG_PRESS_IN_GPA:v0"],
    )

    average_volume = PropertyTypeAssignment(
        code="AVERAGE_VOLUME",
        data_type="REAL",
        property_label="Average volume",
        units="angstrom**3",
        description="Time average of the cell volume over the time steps of the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_AVG_VOL_IN_A3:v0"],
    )

    average_potential_energy = PropertyTypeAssignment(
        code="AVERAGE_POTENTIAL_ENERGY",
        data_type="REAL",
        property_label="Average potential energy",
        units="eV",
        description="Time average of the potential energy of the nuclear configuration over the time steps of "
        "the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_AVG_POT_ENG_IN_EV:v0"],
    )

    average_total_energy = PropertyTypeAssignment(
        code="AVERAGE_TOTAL_ENERGY",
        data_type="REAL",
        property_label="Average total energy",
        units="eV",
        description="Time average of potential plus kinetic energy of the nuclei over the time steps of the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_AVG_TOT_ENG_IN_EV:v0"],
    )

    average_force_vector_norm = PropertyTypeAssignment(
        code="AVERAGE_FORCE_VECTOR_NORM",
        data_type="REAL",
        property_label="Average force vector norm",
        units="eV/angstrom",
        description="Time average of the Euclidean norm of the 3N-dimensional force vector over the time steps of "
        "the run.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_AVG_FNORM_IN_EV_A:v0"],
    )

    final_total_energy = PropertyTypeAssignment(
        code="FINAL_TOTAL_ENERGY",
        data_type="REAL",
        property_label="Final total energy",
        units="eV",
        description="Potential plus kinetic energy of the nuclei at the last time step.",
        mandatory=False,
        section="Results",
        iri=["https://purls.helmholtz-metadaten.de/asmo/TotalEnergy"],
    )


class EquationOfStateFitResults(CalculationDatum):
    defs = ObjectTypeDef(
        code="EQUATION_OF_STATE_FIT_RESULTS",
        description="An EquationOfStateFitResults is a calculation datum holding the results of an equation of "
        "state fit. DESCRIBED_SYSTEM is the reference structure whose volume was scaled.",
        generated_code_prefix="EOS_RES",
    )

    equilibrium_volume = PropertyTypeAssignment(
        code="EQUILIBRIUM_VOLUME",
        data_type="REAL",
        property_label="Equilibrium volume",
        units="angstrom**3",
        description="Volume V0 at the minimum of the fitted E(V) curve, for the cell of the described system, "
        "i.e. for its number of particles.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_EQUIL_VOL_IN_A3:v0"],
    )

    equilibrium_energy = PropertyTypeAssignment(
        code="EQUILIBRIUM_ENERGY",
        data_type="REAL",
        property_label="Equilibrium energy",
        units="eV",
        description="Energy E0 at the minimum of the fitted E(V) curve, for the cell of the described system, "
        "i.e. for its number of particles.",
        mandatory=False,
        section="Results",
        prev_versions=["ATOM_EQUIL_TOTENG_IN_EV:v0"],
    )

    bulk_modulus = PropertyTypeAssignment(
        code="BULK_MODULUS",
        data_type="REAL",
        property_label="Bulk modulus",
        units="GPa",
        description="Bulk modulus B0 = V d2E/dV2 at the equilibrium volume, from the fitted curve. This is the "
        "equilibrium (relaxed-ion) hydrostatic bulk modulus only if, at each fixed volume, the energy was minimized "
        "over the cell shape and the internal coordinates.",
        mandatory=False,
        section="Results",
        iri=["https://purls.helmholtz-metadaten.de/asmo/BulkModulus"],
        prev_versions=["ATOM_EQUIL_K_MOD_IN_GPA:v0"],
    )

    bulk_modulus_pressure_derivative = PropertyTypeAssignment(
        code="BULK_MODULUS_PRESSURE_DERIVATIVE",
        data_type="REAL",
        property_label="Pressure derivative of the bulk modulus",
        description="Dimensionless pressure derivative B0' = dB/dP of the bulk modulus at the equilibrium volume, "
        "from the fitted curve.",
        mandatory=False,
        section="Results",
    )
