import pytest
from pydantic import ValidationError

from bam_masterdata.metadata.definitions import VocabularyDef
from bam_masterdata.metadata.entities import ObjectType, Vocabulary
from bam_masterdata.metadata.registry import SchemaRegistry
from tests.schemas import ActivityStatus, Root, Sample


class TestSchemaRegistry:
    def test_empty_registry(self):
        registry = SchemaRegistry()

        assert registry.version is None
        assert registry.object_types == ()
        assert registry.vocabularies == ()

    def test_registration(self):
        registry = SchemaRegistry(
            version="v1",
            object_types=[Root, Sample],
            vocabularies=[ActivityStatus],
        )

        assert registry.version == "v1"
        assert registry.object_types == (Root, Sample)
        assert registry.vocabularies == (ActivityStatus,)
        assert registry.has_object_type("SAMPLE")
        assert registry.get_object_type("SAMPLE") is Sample
        assert registry.has_vocabulary("ACTIVITY_STATUS")
        assert registry.get_vocabulary("ACTIVITY_STATUS") is ActivityStatus

    def test_exact_lookup(self):
        registry = SchemaRegistry(object_types=[Sample], vocabularies=[ActivityStatus])

        assert not registry.has_object_type("sample")
        assert not registry.has_vocabulary("activity_status")

        with pytest.raises(KeyError):
            registry.get_object_type("sample")

        with pytest.raises(KeyError):
            registry.get_vocabulary("activity_status")

    def test_separate_indexes(self):
        class SampleVocabulary(Vocabulary):
            defs = VocabularyDef(code="SAMPLE", description="Sample types")

        registry = SchemaRegistry(
            object_types=[Sample], vocabularies=[SampleVocabulary]
        )

        assert registry.get_object_type("SAMPLE") is Sample
        assert registry.get_vocabulary("SAMPLE") is SampleVocabulary

    def test_duplicate_object_type(self):
        class OtherSample(Root):
            defs = Sample.defs

        with pytest.raises(ValidationError, match="Duplicate code 'SAMPLE'"):
            SchemaRegistry(object_types=[Sample, OtherSample])

    def test_vocabulary_versions(self):
        class LegacyStatus(Vocabulary):
            defs = ActivityStatus.defs

        v0 = SchemaRegistry(version="v0", vocabularies=[LegacyStatus])
        v1 = SchemaRegistry(version="v1", vocabularies=[ActivityStatus])

        assert v0.get_vocabulary("ACTIVITY_STATUS") is LegacyStatus
        assert v1.get_vocabulary("ACTIVITY_STATUS") is ActivityStatus

        with pytest.raises(ValidationError, match="Duplicate code 'ACTIVITY_STATUS'"):
            SchemaRegistry(vocabularies=[LegacyStatus, ActivityStatus])

    @pytest.mark.parametrize(
        "field, value",
        [
            ("object_types", [Sample()]),
            ("vocabularies", [ActivityStatus()]),
            ("object_types", [ActivityStatus]),
            ("vocabularies", [Sample]),
            ("object_types", [ObjectType]),
            ("vocabularies", [Vocabulary]),
            ("unknown", []),
        ],
    )
    def test_invalid_registration(self, field, value):
        with pytest.raises(ValidationError):
            SchemaRegistry(**{field: value})

    def test_inherited_definition(self):
        class LocalSample(Sample):
            pass

        with pytest.raises(ValidationError, match="must declare its own defs"):
            SchemaRegistry(object_types=[LocalSample])

    def test_read_only(self):
        registry = SchemaRegistry(object_types=[Root])

        with pytest.raises(ValidationError):
            registry.object_types = ()

        with pytest.raises(TypeError):
            registry._object_types_by_code["SAMPLE"] = Sample

    def test_private_indexes_excluded(self):
        registry = SchemaRegistry(object_types=[Sample], vocabularies=[ActivityStatus])

        assert set(registry.model_dump()) == {"version", "object_types", "vocabularies"}

    @pytest.mark.parametrize(
        "field, schema",
        [
            ("object_types", Root),
            ("vocabularies", ActivityStatus),
        ],
    )
    def test_repeated_registration(self, field, schema):
        """The same class cannot be registered twice."""
        with pytest.raises(ValidationError, match="is registered more than once"):
            SchemaRegistry(**{field: [schema, schema]})
