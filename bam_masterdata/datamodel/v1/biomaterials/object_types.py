from bam_masterdata.datamodel.v1.entities import Sample
from bam_masterdata.metadata.definitions import ObjectTypeDef, PropertyTypeAssignment


class GMOSample(Sample):
    defs = ObjectTypeDef(
        code="GMO_SAMPLE",
        description="...",
        generated_code_prefix="GMO_SAM",
        prev_versions=["SAMPLE.GMO"],
    )

    plasmid_vector = PropertyTypeAssignment(
        code="PLASMID_VECTOR",
        data_type="OBJECT",
        object_code="PLASMID_SAMPLE",
        property_label="Vector name",
        description="""A plasmid used as a biological carrier to introduce nucleic acid segments into a new cell//Ein Plasmid, das als biologischer Träger verwendet wird, um Nukleinsäuresegmente in eine neue Zelle einzubringen""",
        mandatory=True,
        section="General Information",
        prev_versions=["VECTOR:v0"],
    )

    gmo_recipient = PropertyTypeAssignment(
        code="GMO_RECIPIENT",
        data_type="OBJECT",
        object_code="GMO_RECIPIENT_SAMPLE",
        property_label="...",
        description="""...""",
        mandatory=True,
        section="General Information",
        prev_versions=["GMO_RECIPIENT:v0"],
    )

    gmo_donor = PropertyTypeAssignment(
        code="GMO_DONOR",
        data_type="OBJECT",
        object_code="GMO_DONOR_SAMPLE",
        property_label="...",
        description="""...""",
        mandatory=True,
        section="General Information",
        prev_versions=["GMO_DONOR:v0"],
    )

    disposal_date = PropertyTypeAssignment(
        code="DISPOSAL_DATE",
        data_type="DATE",
        property_label="...",
        description="""...""",
        mandatory=True,
        section="General Information",
        prev_versions=["GMO_DISPOSAL_DATE:v0"],
    )

    gmo_risk_group = PropertyTypeAssignment(
        code="GMO_RISK_GROUP",
        data_type="CONTROLLEDVOCABULARY",
        vocabulary_code="ORGANISM_RISK_GROUP",
        property_label="GMO Risk Group",
        description="""Organism Risk Group Assignment of GMO according own Risk Assessment//Risikogruppenzuordnung des GVO anhand eigener Risikobewertung""",
        mandatory=True,
        section="General Information",
        prev_versions=["GMO_RISK_GROUP:v0"],
    )

    transferred_genetic_material = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL",
        data_type="MULTILINE_VARCHAR",
        property_label="Transferred genetic material",
        description="""Name of the transferred genetic material (e.g. gene name)//Name der übertragenen Nukleinsäure (z.B. Genname)""",
        mandatory=True,
        section="General Information",
        prev_versions=["GENETIC_MATERIAL:v0"],
    )

    transferred_genetic_material_risk_potential = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL_RISK_POTENTIAL",
        data_type="BOOLEAN",
        property_label="Risk potential of transf. material",
        description="""Risk potential of transferred genetic material: Dangerous? Yes-No//Risikobewertung des übertragenen genetischen Materials: Gefährlich? Ja-Nein""",
        mandatory=True,
        section="General Information",
        prev_versions=["GENETIC_MATERIAL_RISK_POTENTIAL:v0"],
    )

    transferred_genetic_material_justification = PropertyTypeAssignment(
        code="TRANSFERRED_GENETIC_MATERIAL_JUSTIFICATION",
        data_type="MULTILINE_VARCHAR",
        property_label="Risk justification",
        description="""Justification of the risk assessment: A keyword is to be given, e.g: Toxin gene, oncogene, uncharacterised DNA fragment, defined gene, cDNA, genomic DNA, viral genome, replication defects of infectious viruses, etc.//Begründung der Risikobewertung: Es ist ein Stichwort anzugeben, z.B: Toxin-Gen, Onkogen, uncharakterisiertes DNA-Fragment, definiertes Gen, cDNA, genomische DNA, virales Genom, Replikationsdefekte infektiöser Viren usw.""",
        mandatory=True,
        section="General Information",
        prev_versions=["GENETIC_MATERIAL_JUSTIFICATION:v0"],
    )
