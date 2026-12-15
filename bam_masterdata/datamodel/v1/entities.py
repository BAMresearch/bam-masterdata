# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Entity*
# ├── Context
# │   ├── Software
# │   ├── ParameterSet
# │   ├── Classification
# │   ├── Document
# │   ├── Method
# │   └── DFGDeviceCode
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
#         │   └── Equipment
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
        description="Link to the repository or publication relevant for the software.",
        mandatory=False,
        section="Software Details",
        prev_versions=["SOURCE_LINK:v0"],
    )

    # Properties from v0 that need to be migrated to v1 (from SOFTWARE_CODE:v0):
    # SOFTWARE_NAME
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
        iri=["http://purl.obolibrary.org/obo/IAO_0000104"],
        prev_versions=["TEST_METHOD:v0"],
    )

    # Properties from v0 not migrated (from MEASURING_INSTRUMENT:v0)
    # INSTRUMENT_CLASSIFICATION
    # TEST_METHOD_KIND


class DFGDeviceCode(Context):
    defs = ObjectTypeDef(
        code="DFG_DEVICE_CODE",
        description="A DFGDeviceCode is a context that specifies a device group code used by the "
        "Deutsche Forschungsgemeinschaft (DFG) to classify devices. Read more in https://www.dfg.de/de/foerderung/foerdermoeglichkeiten/programme/infrastruktur/wgi/geraetegruppenschluessel.",
        generated_code_prefix="DFG_DEV_CODE",
        prev_versions=["DFG_DEVICE_CODE:v0"],
    )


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

    contact_name = PropertyTypeAssignment(
        code="CONTACT_NAME",
        data_type="VARCHAR",
        property_label="Contact name",
        description="Name of the person or department designated as the contact point.",
        mandatory=False,
        section="Contact Information",
    )

    contact_email = PropertyTypeAssignment(
        code="CONTACT_EMAIL",
        data_type="VARCHAR",
        property_label="Contact email",
        description="Email address of the published contact point.",
        mandatory=False,
        section="Contact Information",
        prev_versions=["EMAIL:v0"],
    )

    contact_telephone = PropertyTypeAssignment(
        code="CONTACT_TELEPHONE",
        data_type="VARCHAR",
        property_label="Contact telephone",
        description="Telephone number of the published contact point.",
        mandatory=False,
        section="Contact Information",
        prev_versions=["TELEPHONE:v0"],
    )

    homepage = PropertyTypeAssignment(
        code="HOMEPAGE",
        data_type="HYPERLINK",
        property_label="Homepage",
        description="Website of the organization or its contact point.",
        mandatory=False,
        section="Contact Information",
        prev_versions=["HOMEPAGE:v0"],
    )

    street = PropertyTypeAssignment(
        code="STREET",
        data_type="VARCHAR",
        property_label="Street",
        description="Street name in the postal address.",
        mandatory=False,
        section="Postal Address",
        prev_versions=["STREET:v0"],
    )

    street_number = PropertyTypeAssignment(
        code="STREET_NUMBER",
        data_type="VARCHAR",
        property_label="Street number",
        description="Building number, including any suffix, in the postal address.",
        mandatory=False,
        section="Postal Address",
        prev_versions=["STREET_NUMBER:v0"],
    )

    postal_code = PropertyTypeAssignment(
        code="POSTAL_CODE",
        data_type="VARCHAR",
        property_label="Postal code",
        description="Postal code as written in the address, including any leading zeros.",
        mandatory=False,
        section="Postal Address",
        prev_versions=["POSTAL_CODE:v0"],
    )

    city = PropertyTypeAssignment(
        code="CITY",
        data_type="VARCHAR",
        property_label="City",
        description="City or locality in the postal address.",
        mandatory=False,
        section="Postal Address",
        prev_versions=["CITY:v0"],
    )

    country_code = PropertyTypeAssignment(
        code="COUNTRY_CODE",
        data_type="VARCHAR",
        property_label="Country code",
        description="Two-letter ISO 3166-1 country code of the postal address, for example DE.",
        mandatory=False,
        section="Postal Address",
        prev_versions=["COUNTRY_CODE:v0"],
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
        prev_versions=["PERSON_ROLE:v0"],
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
    # v0 BAM_HOUSE, BAM_FLOOR, BAM_ROOM, BAM_LOCATION and BAM_LOCATION_COMPLETE (e.g. on
    # INSTRUMENT:v0) are represented by the LOCATION object; migration maps them to a Location.

    responsible_persons = PropertyTypeAssignment(
        code="RESPONSIBLE_PERSON",
        data_type="OBJECT",
        object_code="PERSON",
        property_label="Responsible persons",
        description="Responsible persons.",
        mandatory=False,
        multivalued=True,
        section="Inventory Details",
        prev_versions=["RESPONSIBLE_PERSON:v0", "CO_RESPONSIBLE_PERSON:v0"],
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

    # ! INVENTORY_NO:v0 was an INTEGER; its values convert to text without loss.
    inventory_number = PropertyTypeAssignment(
        code="INVENTORY_NUMBER",
        data_type="VARCHAR",
        property_label="Inventory number",
        description="Inventory number.",
        mandatory=False,
        section="Device Details",
        prev_versions=["BAM_INVENTORY_NUMBER:v0", "INVENTORY_NO:v0"],
    )

    inventory_number_addition = PropertyTypeAssignment(
        code="INVENTORY_NUMBER_ADDITION",
        data_type="INTEGER",
        property_label="Inventory number addition",
        description="Extra addition to the inventory number of the device (e.g., PARFIS number in BAM).",
        mandatory=False,
        section="Extra Information",
        prev_versions=["INVENTORY_NO_ADD:v0"],
    )

    # ! BAM_OE:v0 was a vocabulary of BAM units; migration maps each v0 term to an Organization object (e.g. a BAMOrganization).
    responsible_organization = PropertyTypeAssignment(
        code="RESPONSIBLE_ORGANIZATION",
        data_type="OBJECT",
        object_code="ORGANIZATION",
        property_label="Responsible organization",
        description="Responsible organization of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["BAM_OE:v0"],
    )

    firmware_version = PropertyTypeAssignment(
        code="FIRMWARE_VERSION",
        data_type="VARCHAR",
        property_label="Firmware version",
        description="Firmware version currently installed on the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["FIRMWARE_VERSION:v0"],
    )

    last_system_check = PropertyTypeAssignment(
        code="LAST_SYSTEM_CHECK",
        data_type="DATE",
        property_label="Last system check",
        description="Date of the last system check of the device.",
        mandatory=False,
        section="Device Details",
        prev_versions=["LAST_SYSTEMCHECK:v0"],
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
        prev_versions=[
            "LAST_CALIBRATION:v0",
            "CALIBRATION_DATE:v0",
            "TENSILE_TEST_CALIBRATION_DATE:v0",
        ],
    )

    # ! Migration mapping:
    # 1) CREEP_TEST_CALIBRATION_STATUS terms:
    #     - Calibrated -> VALID,
    #     - Not calibrated -> NOT_CALIBRATED,
    #     - Expired -> EXPIRED,
    #     - Unknown -> UNKNOWN,
    #     - Not applicable -> NOT_REQUIRED.
    # 2) TENSILE_TEST_CALIBRATION_STATUS (BOOLEAN):
    #     - true -> VALID,
    #     - false -> NOT_CALIBRATED.
    calibration_status = PropertyTypeAssignment(
        code="CALIBRATION_STATUS",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CALIBRATION_STATUS",
        property_label="Calibration status",
        description="Current calibration status of the device.",
        mandatory=False,
        section="Calibration Details",
        prev_versions=[
            "CREEP_TEST_CALIBRATION_STATUS:v0",
            "TENSILE_TEST_CALIBRATION_STATUS:v0",
        ],
    )

    # ! Migration note:
    # - CALIBRATION_INTERVAL:v0 is in months (INTEGER).
    # - CREEP_TEST_CALIBRATION_VALIDITY_TIME_PERIOD:v0 is a REAL without unit (OPEN: confirm it is months).
    # - TENSILE_TEST_CALIBRATION_VALIDITY_TIME_PERIOD:v0 is free text and must be converted to a number of months.
    calibration_interval_month = PropertyTypeAssignment(
        code="CALIBRATION_INTERVAL_MONTH",
        data_type="REAL",
        property_label="Calibration interval",
        units="month",
        description="Time for which a calibration of the instrument stays valid.",
        mandatory=False,
        section="Calibration Details",
        prev_versions=[
            "CALIBRATION_INTERVAL:v0",
            "CREEP_TEST_CALIBRATION_VALIDITY_TIME_PERIOD:v0",
            "TENSILE_TEST_CALIBRATION_VALIDITY_TIME_PERIOD:v0",
        ],
    )

    # ! Substituting DGUV centrifuge-specific properties and making them more generic
    requires_safety_inspection = PropertyTypeAssignment(
        code="REQUIRES_SAFETY_INSPECTION",
        data_type="BOOLEAN",
        property_label="Requires safety inspection",
        description="Indicates whether the instrument is subject to mandatory safety inspections in "
        "accordance with applicable regulations or safety requirements (e.g., DGUV Pargraph 3, Rule 100-500).",
        mandatory=False,
        section="Instrument Specifications",
        prev_versions=["CENTRIFUGE.REQUIRES_DGUV_CHECKING:v0"],
    )

    applicable_safety_requirements = PropertyTypeAssignment(
        code="APPLICABLE_SAFETY_REQUIREMENTS",
        data_type="MULTILINE_VARCHAR",
        property_label="Applicable safety requirements",
        description="Regulations, standards, or other safety requirements applicable to the safe "
        "operation and inspection of the instrument.",
        mandatory=False,
        section="Instrument Specifications",
    )

    last_safety_inspection = PropertyTypeAssignment(
        code="LAST_SAFETY_INSPECTION",
        data_type="DATE",
        property_label="Last safety inspection",
        description="Date of the last safety inspection of the instrument.",
        mandatory=False,
        section="Instrument Specifications",
        prev_versions=["CENTRIFUGE.DATE_LAST_DGUV_CHECKING:v0"],
    )

    control_interface = PropertyTypeAssignment(
        code="CONTROL_INTERFACE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="CONTROL_INTERFACE",
        property_label="Control interface",
        description="The specific control interface of the instrument, if applicable. E.g., GPIB, "
        "RS232, USB, or Ethernet.",
        mandatory=False,
        multivalued=True,
        section="Command Interfaces",
        prev_versions=["GPIB:v0", "RS232:v0", "ETHERNET:v0", "USB:v0"],
    )

    dfg_device_code = PropertyTypeAssignment(
        code="DFG_DEVICE_CODE",
        data_type="OBJECT",
        object_code="DFG_DEVICE_CODE",
        property_label="DFG device code",
        description="DFG device group code of the instrument.",
        mandatory=False,
        section="Extra Information",
        prev_versions=["DFG_DEVICE_CODE:v0"],
    )

    # Not migrated from v0:
    # - TENSILE_TEST_CALIBRATION_CERTIFICATE (from TensileTest specific sub-classes) --> these are datasets attached to the instruments directly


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
        prev_versions=[
            "SAMPLE_ID:v0",
            "SAMPLE_ID_NUMBER:v0",
            "CREEP_TEST_TEST_PIECE_ID:v0",
        ],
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
        description="Human-readable representation of the chemical composition.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_reduced = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_REDUCED",
        data_type="VARCHAR",
        property_label="Reduced formula",
        description="Chemical formula with reduced stoichiometric proportions.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_iupac = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_IUPAC",
        data_type="VARCHAR",
        property_label="IUPAC formula",
        description="Chemical formula following IUPAC conventions.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_hill = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_HILL",
        data_type="VARCHAR",
        property_label="Hill formula",
        description="Chemical formula using Hill notation.",
        mandatory=False,
        section="Chemical Identity",
    )

    chemical_formula_anonymous = PropertyTypeAssignment(
        code="CHEMICAL_FORMULA_ANONYMOUS",
        data_type="VARCHAR",
        property_label="Anonymous formula",
        description="Formula describing stoichiometry without chemical element identities.",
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
