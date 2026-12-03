from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


class OrganismRiskGroup(VocabularyType):
    defs = VocabularyTypeDef(
        code="ORGANISM_RISK_GROUP",
        description="""Organism Risk Group Assignment//Risikogruppenzuordnung des Organismus""",
    )

    risk_group_0 = VocabularyTerm(
        code="RISK_GROUP_0",
        label="RG_0 - Organism Risk Group Assignment not performed",
        description="""No Risk Group Assignment has been performed// Risikogruppenzuordnung wurde nicht erstellt""",
    )

    risk_group_1 = VocabularyTerm(
        code="RISK_GROUP_1",
        label="RG_1 - Organism Risk Group 1 Assignment",
        description="""Biological agents that are unlikely to cause human disease//Biostoffe, bei denen es unwahrscheinlich ist, dass sie beim Menschen eine Krankheit hervorrufen""",
    )

    risk_group_2 = VocabularyTerm(
        code="RISK_GROUP_2",
        label="RG_2 - Organism Risk Group 2 Assignment",
        description="""Biological agents that can cause disease in humans and could pose a risk to workers; unlikely to spread to the population; effective prevention or treatment is usually possible//Biostoffe, die eine Krankheit beim Menschen hervorrufen können und eine Gefahr für Beschäftigte darstellen könnten; eine Verbreitung in der Bevölkerung ist unwahrscheinlich; eine wirksame Vorbeugung oder Behandlung ist normalerweise möglich""",
    )

    risk_group_3 = VocabularyTerm(
        code="RISK_GROUP_3",
        label="RG_3 - Organism Risk Group 3 Assignment",
        description="""Biological agents that can cause serious disease in humans and pose a serious risk to workers; there may be a risk of spread to the population, but effective prevention or treatment is usually possible//Biostoffe, die eine schwere Krankheit beim Menschen hervorrufen und eine ernste Gefahr für Beschäftigte darstellen können; die Gefahr einer Verbreitung in der Bevölkerung kann bestehen, doch ist normalerweise eine wirksame Vorbeugung oder Behandlung möglich""",
    )

    risk_group_4 = VocabularyTerm(
        code="RISK_GROUP_4",
        label="RG_4 - Organism Risk Group 4 Assignment",
        description="""Biological agents that cause serious disease in humans and pose a serious risk to workers; the risk of spread to the population may be high; effective prevention or treatment is not normally possible//Biostoffe, die eine schwere Krankheit beim Menschen hervorrufen und eine ernste Gefahr für Beschäftigte darstellen; die Gefahr einer Verbreitung in der Bevölkerung ist unter Umständen groß; normalerweise ist eine wirksame Vorbeugung oder Behandlung nicht möglich""",
    )


class PlasmidBacterialAntibioticResistance(VocabularyType):
    defs = VocabularyTypeDef(
        code="PLASMID_BACTERIAL_ANTIBIOTIC_RESISTANCE",
        description="""Bacterial antibiotic resistance""",
        prev_versions=["PLASMID_BACTERIAL_ANTIBIOTIC_RESISTANCE:v0"],
    )

    _5_ala = VocabularyTerm(
        code="5-ALA",
        label="5-ALA",
        description="""conferres resistance to 5-aminolevulinic acid""",
    )

    amp = VocabularyTerm(
        code="AMP",
        label="amp; AmpR",
        description="""conferres resistance to ampicillin, carbenicillin""",
    )

    cam = VocabularyTerm(
        code="CAM",
        label="cam; CmR",
        description="""conferres resistance to chloramphenicol""",
    )

    kan = VocabularyTerm(
        code="KAN",
        label="kan; KanR",
        description="""conferres resistance to kanamycin""",
    )

    nit = VocabularyTerm(
        code="NIT",
        label="nit",
        description="""conferres resistance to nitrofurantoin""",
    )

    spec = VocabularyTerm(
        code="SPEC",
        label="spec",
        description="""conferres resistance to spectinomycin""",
    )

    str = VocabularyTerm(
        code="STR",
        label="str; StrR",
        description="""conferres resistance to streptomycin""",
    )

    tet = VocabularyTerm(
        code="TET",
        label="tet; TetR",
        description="""conferres resistance to tetracycline""",
    )

    other = VocabularyTerm(
        code="OTHER",
        label="other",
        description="""conferres some other resistance marker""",
    )


class PlasmidOrigin(VocabularyType):
    defs = VocabularyTypeDef(
        code="PLASMID_ORIGIN",
        description="""Bacterial Origin of Replication (plasmid copy number)""",
        prev_versions=["PLASMID_ORI:v0"],
    )

    high = VocabularyTerm(
        code="HIGH",
        label="(high)",
        description="""Origin of Replication with high copy number""",
    )

    low = VocabularyTerm(
        code="LOW",
        label="(low)",
        description="""Origin of Replication with low copy number""",
    )

    pbr322 = VocabularyTerm(
        code="PBR322",
        label="pBR322 (low)",
        description="""Origin of Replication derived from pBR322 with low copy number""",
    )

    pmb1 = VocabularyTerm(
        code="PMB1",
        label="pMB1 (mutant)/pBR322 (75-200 copies/cell)",
        description="""pMB1 (mutant)/pBR322 (75-200 copies/cell)""",
    )

    puc = VocabularyTerm(
        code="PUC",
        label="pUC (high)",
        description="""Origin of Replication derived from pUC with high copy number""",
    )

    very_low = VocabularyTerm(
        code="VERY_LOW",
        label="(very low)",
        description="""Origin of Replication with very low copy number""",
    )
