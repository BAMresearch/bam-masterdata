from bam_masterdata.datamodel import Root
from bam_masterdata.exporters import export
from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
    VocabularyDef,
    VocabularyTerm,
)
from bam_masterdata.metadata.entities import ObjectType, Vocabulary
from bam_masterdata.metadata.registry import SchemaRegistry


def _prop(code: str, data_type: str, **options) -> PropertyTypeAssignment:
    """Give each test property a distinct code and a readable label."""
    label = code.replace("_", " ").capitalize()
    return PropertyTypeAssignment(
        code=f"BMD_TEST_{code}",
        data_type=data_type,
        property_label=label,
        description=f"Test property for {label.lower()}.",
        section="Compatibility",
        mandatory=False,
        **options,
    )


class Status(Vocabulary):
    defs = VocabularyDef(code="BMD_TEST_STATUS", description="Test status")

    ready = VocabularyTerm(code="READY", label="Ready", description="Ready to start.")
    done = VocabularyTerm(code="DONE", label="Done", description="Completed.")


class Target(ObjectType):
    defs = ObjectTypeDef(
        code="BMD_TEST_TARGET", description="Target", code_prefix="BMDT"
    )

    title = _prop("TITLE", "VARCHAR")


class Example(ObjectType):
    defs = ObjectTypeDef(
        code="BMD_TEST_OBJECT", description="Example", code_prefix="BMDO"
    )

    count = _prop("COUNT", "INTEGER")
    length = _prop("LENGTH", "REAL", units="mm", property_label_de="Länge")
    active = _prop("ACTIVE", "BOOLEAN")
    link = _prop("LINK", "HYPERLINK")
    date = _prop("DATE", "DATE")
    timestamp = _prop("TIMESTAMP", "TIMESTAMP")

    notes = _prop(
        "NOTES", "MULTILINE_VARCHAR", metadata={"custom_widget": "Word Processor"}
    )
    table = _prop("TABLE", "XML", metadata={"custom_widget": "Spreadsheet"})

    data = _prop("DATA", "JSON")
    strings = _prop("STRINGS", "ARRAY_STRING")
    integers = _prop("INTEGERS", "ARRAY_INTEGER")
    reals = _prop("REALS", "ARRAY_REAL")
    timestamps = _prop("TIMESTAMPS", "ARRAY_TIMESTAMP")

    statuses = _prop(
        "STATUSES",
        "CONTROLLEDVOCABULARY",
        vocabulary_code=Status.defs.code,
        multivalued=True,
    )

    targets = _prop("TARGETS", "OBJECT", object_code=Target.defs.code, multivalued=True)

    related = _prop("RELATED", "OBJECT", object_code="(ALL)")


class NameCheck(ObjectType):
    defs = ObjectTypeDef(
        code="BMD_TEST_NAME_CHECK", description="Name check", code_prefix="BMDN"
    )

    name = Root.name


if __name__ == "__main__":
    registry = SchemaRegistry(
        object_types=[Target, Example, NameCheck], vocabularies=[Status]
    )
    registry.validate_schema()

    for cls in (Example, NameCheck):
        export(
            registry.select_schema(object_types=[cls]),
            format="openbis_excel",
            output=f"output/{cls.defs.code}.xlsx",
        )
