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
