from bam_masterdata.metadata.definitions import VocabularyTerm, VocabularyTypeDef
from bam_masterdata.metadata.entities import VocabularyType


class CaseCrimp(VocabularyType):
    defs = VocabularyTypeDef(
        code="CASE_CRIMP",
        description="""Case crimping method""",
    )

    manual = VocabularyTerm(
        code="MANUAL",
        label="Manual",
        description="""Manual crimping method""",
    )

    automatic = VocabularyTerm(
        code="AUTOMATIC",
        label="Automatic",
        description="Automatic crimping method",
    )


class ElectrodeShape(VocabularyType):
    defs = VocabularyTypeDef(
        code="ELECTRODE_SHAPE",
        description="""Shape of the electrode sample""",
    )

    circular = VocabularyTerm(
        code="CIRCULAR",
        label="Circular",
        description="""Circular shape""",
    )

    rectangular = VocabularyTerm(
        code="RECTANGULAR",
        label="Rectangular",
        description="Rectangular shape",
    )


class SeparatorShape(VocabularyType):
    defs = VocabularyTypeDef(
        code="SEPARATOR_SHAPE",
        description="""Shape of the separator sample""",
    )

    circular = VocabularyTerm(
        code="CIRCULAR",
        label="Circular",
        description="""Circular shape""",
    )

    rectangular = VocabularyTerm(
        code="RECTANGULAR",
        label="Rectangular",
        description="Rectangular shape",
    )
