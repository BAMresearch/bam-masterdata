# AUTO-GENERATED CLASS HIERARCHY — DO NOT EDIT
#
# Sample*
# ├── GMODonorSample
# ├── GMORecipientSample
# ├── PlasmidSample
# └── GMOSample
#
# END AUTO-GENERATED CLASS HIERARCHY

from bam_masterdata.datamodel.v1.entities import Sample
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class GMODonorSample(Sample):
    defs = ObjectTypeDef(
        code="GMO_DONOR_SAMPLE",
        description="A GMO donor sample is a sample representing an organism from which "
        "genetic material is obtained for producing a genetically modified organism.",
        generated_code_prefix="GMO_DON",
        prev_versions=["SAMPLE.GMO_DONOR:v0"],
    )

    donor = PropertyTypeAssignment(
        code="DONOR",
        data_type="OBJECT",
        object_code="ORGANISM",
        property_label="Donor organism",
        description="Organism represented by this donor sample.",
        mandatory=False,
        section="Biological Sources",
        prev_versions=["DONOR:v0"],
    )

    donor_risk_group = PropertyTypeAssignment(
        code="DONOR_RISK_GROUP",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ORGANISM_RISK_GROUP",
        property_label="Donor organism risk group",
        description="Risk group assigned to the donor organism on the basis of its "
        "risk assessment.",
        mandatory=True,
        section="Risk Assessment",
        prev_versions=["DONOR_RISK_GROUP:v0"],
    )

    gentech_facility = PropertyTypeAssignment(
        code="GENTECH_FACILITY",
        data_type="OBJECT",
        object_code="GENTECH_FACILITY",
        property_label="Genetic engineering facility",
        description="Facility in which the genetic engineering sample is handled or stored",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_FACILITY:v0"],
    )


class GMORecipientSample(Sample):
    defs = ObjectTypeDef(
        code="GMO_RECIPIENT_SAMPLE",
        description=(
            "A GMO recipient sample is a sample representing an organism "
            "selected to receive a genetic modification in the production "
            "of a genetically modified organism."
        ),
        generated_code_prefix="GMO_REC",
        prev_versions=["SAMPLE.GMO_RECIPIENT:v0"],
    )

    recipient = PropertyTypeAssignment(
        code="RECIPIENT",
        data_type="OBJECT",
        object_code="ORGANISM",
        property_label="Recipient organism",
        description="Organism represented by this recipient sample.",
        mandatory=False,
        section="Biological Sources",
        prev_versions=["RECIPIENT:v0"],
    )

    recipient_risk_group = PropertyTypeAssignment(
        code="RECIPIENT_RISK_GROUP",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ORGANISM_RISK_GROUP",
        property_label="Recipient organism risk group",
        description="Risk group assigned to the recipient organism on the basis of its "
        "risk assessment.",
        mandatory=True,
        section="Risk Assessment",
        prev_versions=["RECIPIENT_RISK_GROUP:v0"],
    )

    gentech_facility = PropertyTypeAssignment(
        code="GENTECH_FACILITY",
        data_type="OBJECT",
        object_code="GENTECH_FACILITY",
        property_label="Genetic engineering facility",
        description="Facility in which the genetic engineering sample is handled or stored",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_FACILITY:v0"],
    )


class PlasmidSample(Sample):
    defs = ObjectTypeDef(
        code="PLASMID_SAMPLE",
        description="A plasmid sample is a sample containing a plasmid, a typically "
        "circular nucleic acid construct that can serve as a vector "
        "for genetic material.",
        generated_code_prefix="PLASMID",
        prev_versions=["SAMPLE.PLASMID:v0"],
    )

    plasmid_origin = PropertyTypeAssignment(
        code="PLASMID_ORIGIN",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PLASMID_ORIGIN",
        property_label="Origin of replication",
        description="Origin of replication present in the plasmid",
        mandatory=True,
        section="Sample Details",
        prev_versions=["PLASMID_ORI:v0"],
    )

    plasmid_bacterial_antibiotic_resistance = PropertyTypeAssignment(
        code="PLASMID_BACTERIAL_ANTIBIOTIC_RESISTANCE",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="PLASMID_BACTERIAL_ANTIBIOTIC_RESISTANCE",
        property_label="Plasmid antibiotic resistance",
        description="Antibiotic resistance marker carried by the plasmid and used "
        "for bacterial selection.",
        mandatory=True,
        section="Selection Markers",
        prev_versions=["PLASMID_BACTERIAL_ANTIBIOTIC_RESISTANCE:v0"],
    )

    plasmid_marker = PropertyTypeAssignment(
        code="PLASMID_MARKER",
        data_type="VARCHAR",
        property_label="Plasmid selection marker",
        description="Marker carried by the plasmid and used to select cells "
        "following transformation or transfection.",
        mandatory=False,
        section="Selection Markers",
        prev_versions=["PLASMID_MARKER:v0"],
    )

    plasmid_other_marker = PropertyTypeAssignment(
        code="PLASMID_OTHER_MARKER",
        data_type="VARCHAR",
        property_label="Other plasmid marker",
        description="Additional marker carried by the plasmid and used for selection.",
        mandatory=False,
        section="Selection Markers",
        prev_versions=["PLASMID_OTHER_MARKER:v0"],
    )

    gentech_facility = PropertyTypeAssignment(
        code="GENTECH_FACILITY",
        data_type="OBJECT",
        object_code="GENTECH_FACILITY",
        property_label="Genetic engineering facility",
        description="Facility in which the genetic engineering sample is handled or stored",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_FACILITY:v0"],
    )


class GMOSample(Sample):
    defs = ObjectTypeDef(
        code="GMO_SAMPLE",
        description="A GMO sample is a sample that contains a genetically modified organism "
        "and is identified and managed as a discrete unit.",
        generated_code_prefix="GMO_SAM",
        prev_versions=["SAMPLE.GMO:v0"],
    )

    disposal_date = PropertyTypeAssignment(
        code="DISPOSAL_DATE",
        data_type="DATE",
        property_label="Disposal date",
        description="Date on which this GMO sample was disposed of.",
        mandatory=False,
        section="Sample Details",
        prev_versions=["GMO_DISPOSAL_DATE:v0"],
    )

    gmo_recipient = PropertyTypeAssignment(
        code="GMO_RECIPIENT",
        data_type="OBJECT",
        object_code="GMO_RECIPIENT_SAMPLE",
        property_label="Recipient sample",
        description="Sample representing the recipient organism from which this GMO was produced",
        mandatory=True,
        section="Biological Sources",
        prev_versions=["GMO_RECIPIENT:v0"],
    )

    gmo_donor = PropertyTypeAssignment(
        code="GMO_DONOR",
        data_type="OBJECT",
        object_code="GMO_DONOR_SAMPLE",
        property_label="Donor sample",
        description="Sample representing the organism from which genetic material used to produce this GMO originated",
        mandatory=True,
        section="Biological Sources",
        prev_versions=["GMO_DONOR:v0"],
    )

    plasmid_vector = PropertyTypeAssignment(
        code="PLASMID_VECTOR",
        data_type="OBJECT",
        object_code="PLASMID_SAMPLE",
        property_label="Plasmid vector",
        description="Plasmid sample used as a vector to introduce genetic material into the recipient organism",
        mandatory=True,
        section="Genetic Modification",
        prev_versions=["VECTOR:v0"],
    )

    transferred_genetic_material = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL",
        data_type="MULTILINE_VARCHAR",
        property_label="Transferred genetic material",
        description="Genetic material introduced into the recipient organism, such as a gene or nucleic acid sequence",
        mandatory=True,
        section="Genetic Modification",
        prev_versions=["GENETIC_MATERIAL:v0"],
    )

    gmo_risk_group = PropertyTypeAssignment(
        code="GMO_RISK_GROUP",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ORGANISM_RISK_GROUP",
        property_label="GMO risk group",
        description="Risk group assigned to the genetically modified organism on the basis of its risk assessment",
        mandatory=True,
        section="Risk Assessment",
        prev_versions=["GMO_RISK_GROUP:v0"],
    )

    transferred_genetic_material_risk_potential = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL_RISK_POTENTIAL",
        data_type="BOOLEAN",
        property_label="Transferred material poses a risk?",
        description="Indicates whether the transferred genetic material is assessed as having a hazardous potential",
        mandatory=True,
        section="Risk Assessment",
        prev_versions=["GENETIC_MATERIAL_RISK_POTENTIAL:v0"],
    )

    transferred_genetic_material_justification = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL_JUSTIFICATION",
        data_type="MULTILINE_VARCHAR",
        property_label="Risk assessment justification",
        description="Reason for the assessment of the transferred genetic material, including relevant characteristics such as toxin coding or oncogenic potential",
        mandatory=True,
        section="Risk Assessment",
        prev_versions=["GENETIC_MATERIAL_JUSTIFICATION:v0"],
    )

    gentech_facility = PropertyTypeAssignment(
        code="GENTECH_FACILITY",
        data_type="OBJECT",
        object_code="GENTECH_FACILITY",
        property_label="Genetic engineering facility",
        description="Facility in which the genetic engineering sample is handled or stored",
        mandatory=True,
        section="Location Details",
        prev_versions=["GENTECH_FACILITY:v0"],
    )
