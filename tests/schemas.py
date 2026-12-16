from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
    VocabularyDef,
    VocabularyTerm,
)
from bam_masterdata.metadata.entities import ObjectType, Vocabulary


class ActivityStatus(Vocabulary):
    defs = VocabularyDef(
        code="ACTIVITY_STATUS",
        description="Activity status",
    )

    planned = VocabularyTerm(
        code="PLANNED",
        label="Planned",
        description="The activity is planned.",
    )

    completed = VocabularyTerm(
        code="COMPLETED",
        label="Completed",
        description="The activity has finished.",
    )


class Root(ObjectType):
    defs = ObjectTypeDef(
        code="ROOT",
        description="Root object",
        code_prefix="ROOT",
    )

    name = PropertyTypeAssignment(
        code="$NAME",
        data_type="VARCHAR",
        property_label="Name",
        description="Name of the object.",
        mandatory=True,
        section="General",
    )


class Sample(Root):
    defs = ObjectTypeDef(
        code="SAMPLE",
        description="Sample",
        code_prefix="SAMP",
    )

    sample_id = PropertyTypeAssignment(
        code="SAMPLE_ID",
        data_type="VARCHAR",
        property_label="Sample ID",
        description="Identifier of the sample.",
        mandatory=True,
        section="Sample Details",
    )
