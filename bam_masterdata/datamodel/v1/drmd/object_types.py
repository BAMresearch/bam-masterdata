# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Document*
# └── Drmd
#
# Organization*
# └── DrmdProducer
#
# Person*
# └── DrmdResponsiblePerson
#
# Context*
# ├── DrmdIdentifier
# ├── DrmdPropertySet
# ├── DrmdResult
# ├── DrmdQuantity
# ├── DrmdMetadata
# ├── DrmdStatement
# └── DrmdFile
#
# Classification*
# └── DrmdMaterialClass
#
# Material*
# └── ReferenceMaterial
#
# Method*
# └── DrmdProcedure
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.base_objects import Root
from bam_masterdata.datamodel.v1.entities import (
    Classification,
    Context,
    Document,
    Material,
    Method,
    Organization,
    Person,
)
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class Drmd(Document):
    defs = ObjectTypeDef(
        code="DRMD",
        description="A Digital Reference Material Document (DRMD) is a document that reports the "
        "properties and conditions of use of a reference material as a certificate "
        "or product information sheet according to ISO 33401:2024.",
        generated_code_prefix="DRMD",
        prev_versions=["DRMD:v0"],
        iri=[
            "http://purl.obolibrary.org/obo/IAO_0000310",
            "https://www.iso.org/standard/84222.html",
        ],
    )

    # global_id corresponds to UUID
    global_id = Root.global_id.model_copy(
        update={"mandatory": True, "show_in_edit_views": True}
    )
    version = Document.version.model_copy(update={"mandatory": True})

    # The two DRMD titles determine the applicable rules. DOCUMENT_TYPE has
    # a wider vocabulary and should not be used to select the DRMD profile.
    document_type = Document.document_type.model_copy(
        update={"show_in_edit_views": False}
    )

    language = PropertyTypeAssignment(
        code="LANGUAGE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="LANGUAGE",
        property_label="Language",
        description="Language used for the text of the document.",
        mandatory=False,
        section="Document Details",
        prev_versions=["LANGUAGE:v0"],
    )

    drmd_document_title = PropertyTypeAssignment(
        code="DRMD_DOCUMENT_TITLE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_DOCUMENT_TITLE",
        property_label="Document title",
        description="Kind of document issued by the producer, either a reference material "
        "certificate or a product information sheet.",
        mandatory=True,
        section="Document Details",
        prev_versions=["DRMD_DOCUMENT_TITLE:v0"],
    )

    drmd_producer = PropertyTypeAssignment(
        code="DRMD_PRODUCER_ORGANIZATION",
        data_type="OBJECT",
        object_code="DRMD_PRODUCER",
        property_label="Reference material producer",
        description="Organization that produced the reference material and issued this "
        "document.",
        mandatory=True,
        section="Document Details",
        prev_versions=["DRMD_PRODUCER:v0"],
    )

    drmd_validity_type = PropertyTypeAssignment(
        code="DRMD_VALIDITY_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_VALIDITY_TYPE",
        property_label="Validity type",
        description="Rule that determines when the stated property values cease to be valid.",
        mandatory=True,
        section="Validity",
        prev_versions=["DRMD_VALIDITY_TYPE:v0"],
    )

    drmd_valid_until = PropertyTypeAssignment(
        code="DRMD_VALID_UNTIL",
        data_type="DATE",
        property_label="Valid until",
        description="Last date on which the document is valid when a fixed end date is "
        "specified.",
        mandatory=False,
        section="Validity",
        prev_versions=["DATE_EXPIRATION:v0"],
    )

    drmd_dispatch_date = PropertyTypeAssignment(
        code="DRMD_DISPATCH_DATE",
        data_type="DATE",
        property_label="Dispatch date",
        description="Date on which the producer dispatched the unit of reference material.",
        mandatory=False,
        section="Validity",
        prev_versions=["DRMD_DISPATCH_DATE:v0"],
    )

    drmd_period = PropertyTypeAssignment(
        code="DRMD_PERIOD",
        data_type="VARCHAR",
        property_label="Period",
        description="Period expressed as an ISO 8601 duration, for example P2Y for two years.",
        mandatory=False,
        section="Validity",
        prev_versions=["DRMD_PERIOD:v0"],
    )

    drmd_intended_use = PropertyTypeAssignment(
        code="DRMD_INTENDED_USE",
        data_type="MULTILINE_VARCHAR",
        property_label="Intended use",
        description="Applications for which the material is suitable and any limitations on "
        "its use.",
        mandatory=True,
        section="Statements",
        prev_versions=["DRMD_INTENDED_USE:v0"],
    )

    drmd_commutability = PropertyTypeAssignment(
        code="DRMD_COMMUTABILITY",
        data_type="MULTILINE_VARCHAR",
        property_label="Commutability",
        description="Assessment of how well the material reproduces the relationship between "
        "measurement procedures observed for routine samples, or a statement that "
        "commutability was not assessed.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_COMMUTABILITY:v0"],
    )

    drmd_storage_information = PropertyTypeAssignment(
        code="DRMD_STORAGE_INFORMATION",
        data_type="MULTILINE_VARCHAR",
        property_label="Storage information",
        description="Storage conditions required to preserve the stated properties of the "
        "material.",
        mandatory=True,
        section="Statements",
        prev_versions=["DRMD_STORAGE_INFORMATION:v0"],
    )

    drmd_handling_instructions = PropertyTypeAssignment(
        code="DRMD_HANDLING_INSTRUCTIONS",
        data_type="MULTILINE_VARCHAR",
        property_label="Instructions for handling and use",
        description="Instructions for preparing, handling and using the material.",
        mandatory=True,
        section="Statements",
        prev_versions=["DRMD_HANDLING_INSTRUCTIONS:v0"],
    )

    drmd_metrological_traceability = PropertyTypeAssignment(
        code="DRMD_METROLOGICAL_TRACEABILITY",
        data_type="MULTILINE_VARCHAR",
        property_label="Metrological traceability",
        description="Statement identifying the measurand and the reference to which the "
        "reported values are metrologically traceable.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_METROLOGICAL_TRACEABILITY:v0"],
    )

    drmd_health_and_safety = PropertyTypeAssignment(
        code="DRMD_HEALTH_AND_SAFETY",
        data_type="MULTILINE_VARCHAR",
        property_label="Health and safety information",
        description="Hazards associated with the material and precautions for its use.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_HEALTH_AND_SAFETY:v0"],
    )

    drmd_subcontractors = PropertyTypeAssignment(
        code="DRMD_SUBCONTRACTORS",
        data_type="MULTILINE_VARCHAR",
        property_label="Subcontractors",
        description="Activities performed by subcontractors and the laboratories that "
        "performed them.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_SUBCONTRACTORS:v0"],
    )

    drmd_legal_notice = PropertyTypeAssignment(
        code="DRMD_LEGAL_NOTICE",
        data_type="MULTILINE_VARCHAR",
        property_label="Legal notice",
        description="Legal conditions, disclaimers or limitations of liability stated by the "
        "producer.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_LEGAL_NOTICE:v0"],
    )

    drmd_certification_report = PropertyTypeAssignment(
        code="DRMD_CERTIFICATION_REPORT",
        data_type="MULTILINE_VARCHAR",
        property_label="Reference to certification report",
        description="Citation or link to the report on certification, characterization, "
        "homogeneity or stability of the material.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_CERTIFICATION_REPORT:v0"],
    )

    drmd_comment = PropertyTypeAssignment(
        code="DRMD_COMMENT",
        data_type="MULTILINE_VARCHAR",
        property_label="Document comment",
        description="Comment published in the document as a whole.",
        mandatory=False,
        section="Statements",
        prev_versions=["DRMD_COMMENT:v0"],
    )


class DrmdProducer(Organization):
    defs = ObjectTypeDef(
        code="DRMD_PRODUCER",
        description="A reference material producer is an organization responsible for "
        "producing a reference material and issuing its accompanying "
        "documentation.",
        generated_code_prefix="DRMD_PROD",
        prev_versions=["PERSON.DRMD_PRODUCER:v0"],
    )

    # v0 stored the organization in AFFILIATION and the contact in $NAME.
    # Use the organization as $NAME here. Keep the published contact details
    # together and reuse this record only while those details are unchanged.
    name = Root.name.model_copy(update={"prev_versions": ["AFFILIATION:v0"]})
    contact_name = Organization.contact_name.model_copy(
        update={"mandatory": True, "prev_versions": ["$NAME:v0"]}
    )

    # ! most of the properties were transfered to Organization


class DrmdResponsiblePerson(Person):
    defs = ObjectTypeDef(
        code="DRMD_RESPONSIBLE_PERSON",
        description="A document responsibility is a person responsible for issuing or approving "
        "one particular reference material document.",
        generated_code_prefix="DRMD_RESP_PER",
        prev_versions=["PERSON.DRMD_RESPONSIBLE_PERSON:v0"],
    )

    role = PropertyTypeAssignment(
        code="ROLE",
        data_type="VARCHAR",
        property_label="Role",
        description="Function of the named person for this document, for example approving "
        "officer or technical reviewer.",
        mandatory=False,
        section="Responsibility",
        prev_versions=["ROLE:v0"],
    )

    drmd_main_signer = PropertyTypeAssignment(
        code="DRMD_MAIN_SIGNER",
        data_type="BOOLEAN",
        property_label="Main signer",
        description="Whether this person is the main signer of this document.",
        mandatory=False,
        section="Responsibility",
        prev_versions=["DRMD_MAIN_SIGNER:v0"],
    )


class DrmdIdentifier(Context):
    defs = ObjectTypeDef(
        code="DRMD_IDENTIFIER",
        description="A DRMD identifier is a context that identifies a document, producer, "
        "material or property by a value within a named scheme.",
        generated_code_prefix="DRMD_ID",
        iri=["http://purl.obolibrary.org/obo/IAO_0020000"],
        prev_versions=["DRMD_IDENTIFIER:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    drmd_scheme = PropertyTypeAssignment(
        code="DRMD_SCHEME",
        data_type="VARCHAR",
        property_label="Scheme",
        description="Registry, naming scheme or classification system that defines the code, "
        "for example DOI, ROR or UNS.",
        mandatory=True,
        section="Identification",
        prev_versions=["DRMD_SCHEME:v0"],
    )

    drmd_identifier_value = PropertyTypeAssignment(
        code="DRMD_IDENTIFIER_VALUE",
        data_type="VARCHAR",
        property_label="Identifier value",
        description="Identifier or class code exactly as assigned within the scheme, including "
        "any leading zeros.",
        mandatory=True,
        section="Identification",
        prev_versions=["DRMD_IDENTIFIER_VALUE:v0"],
    )

    drmd_link = PropertyTypeAssignment(
        code="DRMD_LINK",
        data_type="HYPERLINK",
        property_label="Link",
        description="URL at which the identifier or classification entry can be resolved.",
        mandatory=False,
        section="Identification",
        prev_versions=["DRMD_LINK:v0"],
    )


class DrmdMaterialClass(Classification):
    defs = ObjectTypeDef(
        code="DRMD_MATERIAL_CLASS",
        description="A DRMD material class is a classification that assigns a reference "
        "material to a category in a specified taxonomy or standard.",
        generated_code_prefix="DRMD_MAT_CL",
        prev_versions=["DRMD_IDENTIFIER.DRMD_MATERIAL_CLASS:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    # The same fields describe a class code, but a class does not identify a batch.
    drmd_scheme = DrmdIdentifier.drmd_scheme.model_copy()
    drmd_identifier_value = DrmdIdentifier.drmd_identifier_value.model_copy()
    drmd_link = DrmdIdentifier.drmd_link.model_copy()


class ReferenceMaterial(Material):
    defs = ObjectTypeDef(
        code="REFERENCE_MATERIAL",
        description="A reference material is a material sufficiently homogeneous and stable "
        "for one or more specified properties to be suitable for an intended use "
        "in measurement or examination.",
        generated_code_prefix="REF_MAT",
        prev_versions=["SAMPLE.REFERENCE_MATERIAL:v0"],
    )

    # ! MATERIAL_ID identifies the material.
    # ! LOT_NUMBER identifies the suppliedbatch where applicable.


# TODO check if PropertySet, Result, Quantity, and Procedure can be uplifted to more generic schema defs
class DrmdPropertySet(Context):
    defs = ObjectTypeDef(
        code="DRMD_PROPERTY_SET",
        description="A DRMD property set is a context that groups reported property values "
        "with their procedures, results and supporting metadata for a reference "
        "material.",
        generated_code_prefix="DRMD_PROP_SET",
        iri=["http://purl.obolibrary.org/obo/IAO_0000100"],
        prev_versions=["DRMD_PROPERTY_SET:v0"],
    )

    drmd_is_certified = PropertyTypeAssignment(
        code="DRMD_IS_CERTIFIED",
        data_type="BOOLEAN",
        property_label="Certified values",
        description="Whether the producer certifies the values in this set. Omit this flag for "
        "a product information sheet.",
        mandatory=False,
        section="Property Set Details",
        prev_versions=["DRMD_IS_CERTIFIED:v0"],
    )


class DrmdResult(Context):
    defs = ObjectTypeDef(
        code="DRMD_RESULT",
        description="A DRMD result is a context that presents a reported value or a group of "
        "related values within a property set.",
        generated_code_prefix="DRMD_RES",
        prev_versions=["DRMD_RESULT:v0"],
    )

    drmd_data_as_list = PropertyTypeAssignment(
        code="DRMD_DATA_AS_LIST",
        data_type="BOOLEAN",
        property_label="Reported as a list",
        description="Whether the result is reported as a list, including a list containing "
        "only one quantity.",
        mandatory=False,
        section="Result Details",
        prev_versions=["DRMD_DATA_AS_LIST:v0"],
    )


class DrmdQuantity(Context):
    defs = ObjectTypeDef(
        code="DRMD_QUANTITY",
        description="A DRMD quantity is a context that records a value or a collection of "
        "values for a specified quantity, or a statement explaining the absence of "
        "a numeric value.",
        generated_code_prefix="DRMD_QTY",
        iri=["http://purl.obolibrary.org/obo/IAO_0000109"],
        prev_versions=["DRMD_QUANTITY:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    drmd_value_type = PropertyTypeAssignment(
        code="DRMD_VALUE_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_VALUE_TYPE",
        property_label="Value type",
        description="Representation used for the value or for a statement supplied in its "
        "place.",
        mandatory=True,
        section="Quantity Details",
        prev_versions=["DRMD_VALUE_TYPE:v0"],
    )

    drmd_quantity_role = PropertyTypeAssignment(
        code="DRMD_QUANTITY_ROLE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_QUANTITY_ROLE",
        property_label="Quantity role",
        description="Purpose of the quantity in its containing result, material or procedure.",
        mandatory=False,
        section="Quantity Details",
        prev_versions=["DRMD_QUANTITY_ROLE:v0"],
    )

    drmd_si_label = PropertyTypeAssignment(
        code="DRMD_SI_LABEL",
        data_type="VARCHAR",
        property_label="Value label",
        description="Short label supplied with the value.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_SI_LABEL:v0"],
    )

    drmd_quantity_kind = PropertyTypeAssignment(
        code="DRMD_QUANTITY_KIND",
        data_type="VARCHAR",
        property_label="Quantity kind (QUDT)",
        description="Local name of the QUDT quantity kind, for example MassFraction or Density.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_QUANTITY_KIND:v0"],
        iri=["http://qudt.org/schema/qudt/QuantityKind"],
    )

    drmd_si_value = PropertyTypeAssignment(
        code="DRMD_SI_VALUE",
        data_type="REAL",
        property_label="Value",
        description="Numeric value expressed in the accompanying D-SI unit.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_SI_VALUE:v0"],
    )

    drmd_si_unit = PropertyTypeAssignment(
        code="DRMD_SI_UNIT",
        data_type="VARCHAR",
        property_label="Unit (D-SI)",
        description="Unit in D-SI notation, for example \\gram or "
        "\\milli\\gram\\kilo\\gram\\tothe{-1}.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_SI_UNIT:v0"],
    )

    drmd_significant_digit = PropertyTypeAssignment(
        code="DRMD_SIGNIFICANT_DIGIT",
        data_type="INTEGER",
        property_label="Last significant place",
        description="Exponent of the last significant decimal place, for example -2 for 6.42.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_SIGNIFICANT_DIGIT:v0"],
    )

    drmd_si_date_time = PropertyTypeAssignment(
        code="DRMD_SI_DATE_TIME",
        data_type="TIMESTAMP",
        property_label="Value date and time",
        description="Date and time to which the reported value refers.",
        mandatory=False,
        section="SI Value",
        prev_versions=["DRMD_SI_DATE_TIME:v0"],
    )

    drmd_uncertainty_type = PropertyTypeAssignment(
        code="DRMD_UNCERTAINTY_TYPE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_UNCERTAINTY_TYPE",
        property_label="Uncertainty type",
        description="Form in which the univariate measurement uncertainty is reported.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_UNCERTAINTY_TYPE:v0"],
    )

    drmd_standard_uncertainty = PropertyTypeAssignment(
        code="DRMD_STANDARD_UNCERTAINTY",
        data_type="REAL",
        property_label="Standard uncertainty",
        description="Standard uncertainty expressed in the unit of the reported value.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_STANDARD_UNCERTAINTY:v0"],
    )

    drmd_expanded_uncertainty = PropertyTypeAssignment(
        code="DRMD_EXPANDED_UNCERTAINTY",
        data_type="REAL",
        property_label="Expanded uncertainty",
        description="Expanded uncertainty expressed in the unit of the reported value.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_EXPANDED_UNCERTAINTY:v0"],
    )

    drmd_coverage_factor = PropertyTypeAssignment(
        code="DRMD_COVERAGE_FACTOR",
        data_type="REAL",
        property_label="Coverage factor",
        description="Factor by which the standard uncertainty is multiplied to obtain the "
        "expanded uncertainty.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_COVERAGE_FACTOR:v0"],
    )

    drmd_coverage_probability = PropertyTypeAssignment(
        code="DRMD_COVERAGE_PROBABILITY",
        data_type="REAL",
        property_label="Coverage probability",
        description="Probability associated with the coverage interval, expressed as a "
        "fraction between 0 and 1.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_COVERAGE_PROBABILITY:v0"],
    )

    drmd_interval_min = PropertyTypeAssignment(
        code="DRMD_INTERVAL_MIN",
        data_type="REAL",
        property_label="Coverage interval minimum",
        description="Lower limit of the coverage interval in the unit of the reported value.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_INTERVAL_MIN:v0"],
    )

    drmd_interval_max = PropertyTypeAssignment(
        code="DRMD_INTERVAL_MAX",
        data_type="REAL",
        property_label="Coverage interval maximum",
        description="Upper limit of the coverage interval in the unit of the reported value.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_INTERVAL_MAX:v0"],
    )

    drmd_distribution = PropertyTypeAssignment(
        code="DRMD_DISTRIBUTION",
        data_type="VARCHAR",
        property_label="Distribution",
        description="Probability distribution used to describe the measurement uncertainty.",
        mandatory=False,
        section="Measurement Uncertainty",
        prev_versions=["DRMD_DISTRIBUTION:v0"],
    )

    drmd_no_quantity_text = PropertyTypeAssignment(
        code="DRMD_NO_QUANTITY_TEXT",
        data_type="MULTILINE_VARCHAR",
        property_label="Non-numeric value",
        description="Statement supplied in place of a numeric quantity, for example why no "
        "value was determined.",
        mandatory=False,
        section="Non-numeric Values",
        prev_versions=["DRMD_NO_QUANTITY_TEXT:v0"],
    )

    drmd_chars_list = PropertyTypeAssignment(
        code="DRMD_CHARS_LIST",
        data_type="VARCHAR",
        property_label="Token list",
        description="Whitespace-separated tokens representing codes or categories.",
        mandatory=False,
        section="Non-numeric Values",
        prev_versions=["DRMD_CHARS_LIST:v0"],
    )


class DrmdProcedure(Method):
    defs = ObjectTypeDef(
        code="DRMD_PROCEDURE",
        description="A DRMD procedure is a method used to establish a reported property value "
        "or a method for which the reference material is intended.",
        generated_code_prefix="DRMD_PROC",
        iri=["http://purl.obolibrary.org/obo/OBI_0000272"],
        prev_versions=["DRMD_PROCEDURE:v0"],
    )

    drmd_norms = PropertyTypeAssignment(
        code="DRMD_NORMS",
        data_type="MULTILINE_VARCHAR",
        property_label="Normative documents",
        description="Standards and other normative documents cited, one per line.",
        mandatory=False,
        section="References",
        prev_versions=["DRMD_NORMS:v0"],
    )

    drmd_references = PropertyTypeAssignment(
        code="DRMD_REFERENCES",
        data_type="MULTILINE_VARCHAR",
        property_label="References",
        description="Citations reported in the document, one per line.",
        mandatory=False,
        section="References",
        prev_versions=["REFERENCE:v0"],
    )

    drmd_links = PropertyTypeAssignment(
        code="DRMD_LINKS",
        data_type="MULTILINE_VARCHAR",
        property_label="Links",
        description="Web addresses given as additional information, one per line.",
        mandatory=False,
        section="References",
        prev_versions=["DRMD_LINKS:v0"],
    )


class DrmdMetadata(Context):
    defs = ObjectTypeDef(
        code="DRMD_METADATA",
        description="A DRMD metadata record is a context that qualifies a property set with "
        "information about traceability, conventions, conformity or the definition "
        "of a unit.",
        generated_code_prefix="DRMD_META",
        prev_versions=["DRMD_METADATA:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    drmd_convention = PropertyTypeAssignment(
        code="DRMD_CONVENTION",
        data_type="VARCHAR",
        property_label="Convention",
        description="Convention applied when determining or reporting the values, for example "
        "a rounding rule.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_CONVENTION:v0"],
    )

    drmd_traceable = PropertyTypeAssignment(
        code="DRMD_TRACEABLE",
        data_type="BOOLEAN",
        property_label="Traceable",
        description="Whether the reported values are declared to be metrologically traceable.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_TRACEABLE:v0"],
    )

    drmd_declaration = PropertyTypeAssignment(
        code="DRMD_DECLARATION",
        data_type="MULTILINE_VARCHAR",
        property_label="Declaration",
        description="Declaration made about the reported values.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_DECLARATION:v0"],
    )

    drmd_valid = PropertyTypeAssignment(
        code="DRMD_VALID",
        data_type="BOOLEAN",
        property_label="Valid",
        description="Whether the declaration is stated to be valid.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_VALID:v0"],
    )

    drmd_metadata_date = PropertyTypeAssignment(
        code="DRMD_METADATA_DATE",
        data_type="DATE",
        property_label="Statement date",
        description="Date of the metadata statement.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_METADATA_DATE:v0"],
    )

    drmd_period = Drmd.drmd_period.model_copy(
        update={"section": "Measurement Metadata"}
    )

    drmd_conformity = PropertyTypeAssignment(
        code="DRMD_CONFORMITY",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="DRMD_CONFORMITY",
        property_label="Conformity",
        description="Conformity status stated for the reported values.",
        mandatory=False,
        section="Measurement Metadata",
        prev_versions=["DRMD_CONFORMITY:v0"],
    )

    drmd_non_si_unit = PropertyTypeAssignment(
        code="DRMD_NON_SI_UNIT",
        data_type="VARCHAR",
        property_label="Non-SI unit",
        description="Non-SI unit used in an alternative representation of a reported value.",
        mandatory=False,
        section="Unit Definition",
        prev_versions=["DRMD_NON_SI_UNIT:v0"],
    )

    drmd_non_si_definition = PropertyTypeAssignment(
        code="DRMD_NON_SI_DEFINITION",
        data_type="MULTILINE_VARCHAR",
        property_label="Non-SI unit definition",
        description="Definition of the non-SI unit and its relation to the corresponding SI "
        "unit.",
        mandatory=False,
        section="Unit Definition",
        prev_versions=["DRMD_NON_SI_DEFINITION:v0"],
    )

    drmd_norms = DrmdProcedure.drmd_norms.model_copy()
    drmd_references = DrmdProcedure.drmd_references.model_copy()
    drmd_links = DrmdProcedure.drmd_links.model_copy()


class DrmdStatement(Context):
    defs = ObjectTypeDef(
        code="DRMD_STATEMENT",
        description="A DRMD statement is a context that provides additional information about "
        "a reference material or its use beyond the predefined document sections.",
        generated_code_prefix="DRMD_STMT",
        iri=["http://purl.obolibrary.org/obo/IAO_0000300"],
        prev_versions=["DRMD_STATEMENT:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    drmd_statement_text = PropertyTypeAssignment(
        code="DRMD_STATEMENT_TEXT",
        data_type="MULTILINE_VARCHAR",
        property_label="Statement text",
        description="Text of the additional statement.",
        mandatory=False,
        section="Statement Details",
        prev_versions=["DRMD_STATEMENT_TEXT:v0"],
    )

    drmd_formula_latex = PropertyTypeAssignment(
        code="DRMD_FORMULA_LATEX",
        data_type="MULTILINE_VARCHAR",
        property_label="Formula (LaTeX)",
        description="Formula accompanying the statement, expressed in LaTeX.",
        mandatory=False,
        section="Statement Details",
        prev_versions=["DRMD_FORMULA_LATEX:v0"],
    )


class DrmdFile(Context):
    defs = ObjectTypeDef(
        code="DRMD_FILE",
        description="A DRMD file record is a context that describes a file embedded in a "
        "document or one of its statements. The file itself is attached as a "
        "dataset.",
        generated_code_prefix="DRMD_FILE",
        prev_versions=["DRMD_FILE:v0"],
    )

    name = Root.name.model_copy(update={"mandatory": False})

    drmd_file_name = PropertyTypeAssignment(
        code="DRMD_FILE_NAME",
        data_type="VARCHAR",
        property_label="File name",
        description="Name of the embedded file, including its extension.",
        mandatory=True,
        section="File Details",
        prev_versions=["DRMD_FILE_NAME:v0"],
    )

    drmd_mime_type = PropertyTypeAssignment(
        code="DRMD_MIME_TYPE",
        data_type="VARCHAR",
        property_label="Media type",
        description="Media type of the embedded file, for example application/pdf.",
        mandatory=True,
        section="File Details",
        prev_versions=["DRMD_MIME_TYPE:v0"],
    )
