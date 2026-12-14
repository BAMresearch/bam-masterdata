import datetime
import io
import json
from unittest.mock import MagicMock, patch

import h5py
import pytest

from bam_masterdata.metadata import Destination
from bam_masterdata.metadata.definitions import (
    ObjectTypeDef,
    PropertyTypeAssignment,
)
from bam_masterdata.metadata.entities import (
    CollectionType,
    ObjectType,
    generate_object_id,
    generate_object_relationship_id,
)
from bam_masterdata.openbis import SyncAction, SyncResult, SyncTarget
from tests.conftest import (
    InstrumentObjectType,
    PersonObjectType,
    generate_base_entity,
    generate_object_type,
    generate_object_type_longer,
    generate_object_type_miss_mandatory,
    generate_vocabulary_type,
)


class TestBaseEntity:
    def test_setattr(self):
        """Test the method `__setattr__` from the class `BaseEntity`."""
        entity = generate_base_entity()
        assert "name" in entity._property_metadata
        assert isinstance(entity._property_metadata["name"], PropertyTypeAssignment)
        assert isinstance(entity.name, PropertyTypeAssignment)

        # Valid type (VARCHAR is str in Python)
        entity.name = "Test"
        assert entity.name == "Test" and isinstance(entity.name, str)

        # Invalid types
        with pytest.raises(
            TypeError, match="Invalid type for 'name': Expected str, got int"
        ):
            entity.name = 42
        with pytest.raises(
            TypeError, match="Invalid type for 'name': Expected str, got bool"
        ):
            entity.name = True

    def test_repr(self):
        """Test the method `__repr__` from the class `BaseEntity`."""
        entity = generate_base_entity()
        assert repr(entity) == "MockedEntity()"
        entity.name = "Test"
        assert repr(entity) == "Test:MockedEntity(name='Test')"

    def test_to_json(self):
        """Test the method `to_json` from the class `BaseEntity`."""
        entity = generate_base_entity()
        entity.name = "Test"
        data = entity.to_json()
        assert data == '{"name": "Test"}'

    def test_to_dict(self):
        """Test the method `to_dict` from the class `BaseEntity`."""
        entity = generate_base_entity()
        entity.name = "Test"
        data = entity.to_dict()
        assert data == {"name": "Test"}

    def test_to_hdf5(self):
        """Test the method `to_hdf5` from the class `BaseEntity`."""
        entity = generate_base_entity()
        entity.name = "Test"
        # mocking the HDF5 file
        with h5py.File(io.BytesIO(), "w") as hdf_file:
            entity.to_hdf5(hdf_file=hdf_file)
            data = hdf_file
            assert isinstance(data, h5py.File)
            assert isinstance(data["MockedEntity"], h5py.Group)
            assert data["MockedEntity"]["name"][()] == b"Test"
            assert data["MockedEntity"]["name"][()].decode() == "Test"

    @pytest.mark.parametrize(
        "value, data_type",
        [
            (0, "INTEGER"),
            (0.0, "REAL"),
            (False, "BOOLEAN"),
            ("", "VARCHAR"),
            (42, "INTEGER"),
            (3.14, "REAL"),
            (True, "BOOLEAN"),
            ("Hello", "VARCHAR"),
        ],
    )
    def test_to_hdf5_preserves_values(self, value, data_type):
        class TestResult(ObjectType):
            defs = ObjectTypeDef(
                code="TEST_RESULT",
                description="Test result",
            )

            result = PropertyTypeAssignment(
                code="RESULT",
                data_type=data_type,
                property_label="Result",
                description="Test result value",
                mandatory=False,
                section="General",
            )

        entity = TestResult(result=value)

        with h5py.File(io.BytesIO(), "w") as hdf_file:
            entity.to_hdf5(hdf_file)

            group = hdf_file["TestResult"]

            assert "result" in group

            stored_value = group["result"][()]

            if isinstance(value, str):
                assert stored_value.decode("utf-8") == value
            else:
                assert stored_value == value

    def test_to_hdf5_skips_uninitialized_properties(self):
        class TestResult(ObjectType):
            defs = ObjectTypeDef(
                code="TEST_RESULT",
                description="Test result",
            )

            result = PropertyTypeAssignment(
                code="RESULT",
                data_type="REAL",
                property_label="Result",
                description="Test result value",
                mandatory=False,
                section="General",
            )

        entity = TestResult()

        with h5py.File(io.BytesIO(), "w") as hdf_file:
            entity.to_hdf5(hdf_file)
            group = hdf_file["TestResult"]
            assert "result" not in group

    def test_model_to_json(self):
        """Test the method `model_to_json` from the class `BaseEntity`."""
        entity = generate_base_entity()
        assert json.loads(entity.model_to_json()) == entity.model_to_dict()

    def test_model_to_dict(self):
        """Test the method `model_to_dict` from the class `BaseEntity`."""
        entity = generate_base_entity()
        assert entity.model_to_dict() == {
            "code": None,
            "defs": {
                "code": "MOCKED_ENTITY",
                "description": "Mockup for an entity definition//Mockup für eine Entitätsdefinition",
                "description_de": None,
                "prev_versions": None,
                "iri": None,
                "id": "MockedEntity",
                "row_location": None,
                "validation_script": None,
                "generated_code_prefix": "MOCKENT",
                "auto_generate_codes": True,
                "external_annotations": None,
            },
        }

    def test_get_property_metadata_includes_inherited_assignments(self):
        entity = generate_object_type_longer()
        assert list(entity._property_metadata.keys()) == [
            "settings",
            "name",
            "alias",
            "storage_storage_validation_level",
        ]

    def test_base_attrs_only_includes_direct_class_assignments(self):
        entity = generate_object_type_longer()
        assert [prop.code for prop in entity._base_attrs] == ["SETTINGS"]


class TestObjectType:
    @pytest.mark.parametrize("copy_assignment", [False, True])
    def test_subtype_can_override_required_field_without_changing_parent(
        self, copy_assignment
    ):
        parent = type(generate_object_type())
        optional = (
            parent.name.model_copy(update={"mandatory": False})
            if copy_assignment
            else PropertyTypeAssignment(
                code="$NAME",
                data_type="VARCHAR",
                property_label="Name",
                description="Name",
                mandatory=False,
                section="General information",
            )
        )

        class OptionalName(parent):
            name = optional

        record = OptionalName()
        assert not record.get_property_metadata()["name"].mandatory
        assert CollectionType().add(record)
        assert [p.code for p in record.properties].count("$NAME") == 1
        assert not next(p for p in record.properties if p.code == "$NAME").mandatory
        assert [p.code for p in record.properties].index("$NAME") == [
            p.code for p in parent().properties
        ].index("$NAME")
        assert parent.name.mandatory
        with pytest.raises(ValueError, match="name"):
            CollectionType().add(parent())

        class RequiredAgain(OptionalName):
            name = optional.model_copy(update={"mandatory": True})

        with pytest.raises(ValueError, match="name"):
            CollectionType().add(RequiredAgain())
        assert RequiredAgain().get_property_metadata()["name"].mandatory
        assert CollectionType().add(RequiredAgain(name="Restored requirement"))
        assert [p.code for p in RequiredAgain().properties].count("$NAME") == 1

    @pytest.mark.parametrize("left_first", [False, True])
    def test_override_follows_python_multiple_inheritance_order(self, left_first):
        parent = type(generate_object_type())

        class OptionalName(parent):
            name = parent.name.model_copy(update={"mandatory": False})

        class RequiredName(parent):
            name = parent.name.model_copy(update={"mandatory": True})

        bases = (
            (OptionalName, RequiredName) if left_first else (RequiredName, OptionalName)
        )
        child = type("CombinedType", bases, {})
        record = child()
        prop = next(p for p in record.properties if p.code == "$NAME")
        assert prop.mandatory is (not left_first)
        assert record.get_property_metadata()["name"].mandatory == prop.mandatory
        assert [p.code for p in record.properties].count("$NAME") == 1
        assert [p.code for p in record.properties].index("$NAME") == [
            p.code for p in parent().properties
        ].index("$NAME")

    def test_model_validator_after_init(self):
        """Test the method `model_validator_after_init` from the class `ObjectType`."""
        object_type = generate_object_type()
        assert len(object_type.properties) == 3
        prop_names = [prop.code for prop in object_type.properties]
        assert prop_names == ["$NAME", "ALIAS", "$STORAGE.STORAGE_VALIDATION_LEVEL"]

        # 3 properties in this `ObjectType`
        object_type = generate_object_type_longer()
        assert len(object_type.properties) == 4
        prop_names = [prop.code for prop in object_type.properties]
        assert prop_names == [
            "$NAME",
            "ALIAS",
            "SETTINGS",
            "$STORAGE.STORAGE_VALIDATION_LEVEL",
        ]

    def test_setattr(self):
        """Test the method `__setattr__` from the class `ObjectType`."""
        object_type = generate_object_type()
        assert "name" in object_type._property_metadata
        assert isinstance(
            object_type._property_metadata["name"], PropertyTypeAssignment
        )
        assert object_type.name == "Mandatory name"

        # Valid type
        object_type.name = "Test Object"
        assert object_type.name == "Test Object" and isinstance(object_type.name, str)

        object_type.storage_storage_validation_level = "BOX"
        assert object_type.storage_storage_validation_level == "BOX" and isinstance(
            object_type.storage_storage_validation_level, str
        )

        # Invalid types
        with pytest.raises(
            TypeError, match="Invalid type for 'name': Expected str, got int"
        ):
            object_type.name = 42
        with pytest.raises(
            TypeError, match="Invalid type for 'name': Expected str, got bool"
        ):
            object_type.name = True

        with pytest.raises(
            ValueError,
            match="42 for storage_storage_validation_level is not in the list of allowed terms for vocabulary.",
        ):
            object_type.storage_storage_validation_level = 42
        with pytest.raises(
            ValueError,
            match="Test Storage for storage_storage_validation_level is not in the list of allowed terms for vocabulary.",
        ):
            object_type.storage_storage_validation_level = "Test Storage"

    @pytest.mark.parametrize(
        "code, result",
        [
            ("$DEFAULT_COLLECTION_VIEWS", True),
            ("VOCABULARY_NOT_FOUND", False),
        ],
    )
    def test_get_vocabulary_class(self, code, result):
        """Test the name conversion for `VocabularyType`."""
        vocab_path = "tests/data/metadata/example_vocabulary.py"
        object_type = generate_object_type()

        vocabulary_class = object_type.get_vocabulary_class(code, vocab_path)
        assert (vocabulary_class is not None) is result

    def test_setattr_timestamp_accepts_datetime_and_iso_string(self):
        class TimestampedObjectType(ObjectType):
            defs = ObjectTypeDef(
                code="TIMESTAMPED_OBJECT",
                description="Timestamped object",
                generated_code_prefix="TIM",
            )

            name = PropertyTypeAssignment(
                code="$NAME",
                data_type="VARCHAR",
                property_label="Name",
                description="Name",
                mandatory=True,
                show_in_edit_views=True,
                section="General",
            )

            measured_at = PropertyTypeAssignment(
                code="MEASURED_AT",
                data_type="TIMESTAMP",
                property_label="Measured at",
                description="Measurement timestamp",
                mandatory=False,
                show_in_edit_views=True,
                section="General",
            )

        entity = TimestampedObjectType(name="Test")
        entity.measured_at = datetime.datetime(2025, 1, 2, 3, 4, 5)
        assert entity.measured_at == "2025-01-02 03:04:05"

        entity.measured_at = "2025-01-02T03:04:05"
        assert entity.measured_at == "2025-01-02T03:04:05"

        with pytest.raises(
            ValueError,
            match="Invalid datetime format for 'measured_at'",
        ):
            entity.measured_at = "not-a-timestamp"

    def test_object_property_accepts_object_instance_and_path(self):
        person = PersonObjectType(name="John Doe", code="PERSON_001")
        instrument = InstrumentObjectType(name="Instrument 1")

        instrument.responsible_person = person
        assert instrument.responsible_person is person

        instrument.responsible_person = (
            "/TEST_SPACE/TEST_PROJECT/TEST_COLLECTION/PERSON_001"
        )
        assert (
            instrument.responsible_person
            == "/TEST_SPACE/TEST_PROJECT/TEST_COLLECTION/PERSON_001"
        )

    def test_object_property_rejects_invalid_values(self):
        instrument = InstrumentObjectType(name="Instrument 1")

        with pytest.raises(
            ValueError,
            match="Path must start with '/'",
        ):
            instrument.responsible_person = "TEST_SPACE/TEST_PROJECT/PERSON_001"

        with pytest.raises(
            TypeError,
            match="Invalid type for OBJECT property 'responsible_person'",
        ):
            instrument.responsible_person = 42

        person_without_code = PersonObjectType(name="John Doe")
        with pytest.raises(
            ValueError,
            match="must have a 'code' attribute set",
        ):
            instrument.responsible_person = person_without_code

    def test_controlled_vocabulary_without_code_raises(self):
        class InvalidVocabularyObjectType(ObjectType):
            defs = ObjectTypeDef(
                code="INVALID_VOCAB_OBJECT",
                description="Object with invalid vocabulary property",
                generated_code_prefix="IVO",
            )

            name = PropertyTypeAssignment(
                code="$NAME",
                data_type="VARCHAR",
                property_label="Name",
                description="Name",
                mandatory=True,
                show_in_edit_views=True,
                section="General",
            )

            category = PropertyTypeAssignment(
                code="CATEGORY",
                data_type="CONTROLLEDVOCABULARY",
                property_label="Category",
                description="Category",
                mandatory=False,
                show_in_edit_views=True,
                section="General",
            )

        entity = InvalidVocabularyObjectType(name="Test")
        with pytest.raises(
            ValueError,
            match="must have a vocabulary_code defined",
        ):
            entity.category = "ANY_VALUE"

    def test_institutional_controlled_vocabulary_warns_and_skips_validation(self):
        class InstitutionalVocabularyObjectType(ObjectType):
            defs = ObjectTypeDef(
                code="INSTITUTIONAL_VOCAB_OBJECT",
                description="Object with institutional vocabulary",
                generated_code_prefix="IVO",
            )

            name = PropertyTypeAssignment(
                code="$NAME",
                data_type="VARCHAR",
                property_label="Name",
                description="Name",
                mandatory=True,
                show_in_edit_views=True,
                section="General",
            )

            location = PropertyTypeAssignment(
                code="LOCATION",
                data_type="CONTROLLEDVOCABULARY",
                vocabulary_code="BAM_HOUSE",
                property_label="Location",
                description="Location",
                mandatory=False,
                show_in_edit_views=True,
                section="General",
            )

        entity = InstitutionalVocabularyObjectType(name="Test")
        with pytest.warns(UserWarning, match="institutional vocabulary 'BAM_HOUSE'"):
            entity.location = "WHATEVER"
        assert entity.location == "WHATEVER"


class TestVocabularyType:
    def test_model_validator_after_init(self):
        """Test the method `model_validator_after_init` from the class `VocabularyType`."""
        vocabulary_type = generate_vocabulary_type()
        assert len(vocabulary_type.terms) == 2
        term_names = [term.code for term in vocabulary_type.terms]
        assert term_names == ["OPTION_A", "OPTION_B"]

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_to_openbis_creates_new_vocabulary(
        self, mocked_openbis_entities: MagicMock
    ):
        mocked_openbis_entities.return_value.get_vocabulary_dict.return_value = {}
        logger = MagicMock()
        openbis = MagicMock()
        openbis.url = "https://example.openbis"
        new_vocabulary = MagicMock()
        openbis.new_vocabulary.return_value = new_vocabulary

        entity = generate_vocabulary_type().to_openbis(logger=logger, openbis=openbis)

        openbis.new_vocabulary.assert_called_once()
        new_vocabulary.save.assert_called_once()
        assert entity is new_vocabulary

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_to_openbis_adds_only_missing_terms(
        self, mocked_openbis_entities: MagicMock
    ):
        mocked_openbis_entities.return_value.get_vocabulary_dict.return_value = {
            "MOCKED_VOCABULARY_TYPE": True
        }
        logger = MagicMock()
        openbis = MagicMock()
        openbis.url = "https://example.openbis"
        existing_vocabulary = MagicMock()
        existing_vocabulary.get_terms.return_value.df.code = ["OPTION_A"]
        openbis.get_vocabulary.return_value = existing_vocabulary
        new_term = MagicMock()
        openbis.new_term.return_value = new_term

        entity = generate_vocabulary_type().to_openbis(logger=logger, openbis=openbis)

        openbis.new_term.assert_called_once_with(
            code="OPTION_B",
            vocabularyCode="MOCKED_VOCABULARY_TYPE",
            label="Option B",
            description="Option B from two possible options in the vocabulary",
        )
        new_term.save.assert_called_once()
        existing_vocabulary.save.assert_called_once()
        assert entity is existing_vocabulary


def test_generate_object_id():
    """Test the function `generate_object_id`."""
    object_type = generate_object_type()
    object_id = generate_object_id(object_type=object_type)
    assert object_id.startswith("MOCKOBJTYPE")
    assert len(object_id) == 19  # 11 characters for prefix + 8 uuid digits


def test_generate_object_relationship_id():
    object_1 = generate_object_type()
    object_2 = generate_object_type()
    relationship_id = generate_object_relationship_id(
        parent_id=generate_object_id(object_type=object_1),
        child_id=generate_object_id(object_type=object_2),
    )
    ids = relationship_id.split(">>")
    assert len(ids) == 2
    for id in ids:
        assert id.startswith("MOCKOBJTYPE")
        assert len(id) == 19


class TestCollectionType:
    def test_repr(self):
        """Test the method `__repr__` from the class `CollectionType`."""
        collection = CollectionType()
        assert (
            repr(collection)
            == "CollectionType(attached_objects={}, destinations={}, relationships={})"
        )

        obj_id = collection.add(generate_object_type())
        assert (
            repr(collection)
            == f"CollectionType(attached_objects={{'{obj_id}': Mandatory name:MockedObjectType(name='Mandatory name')}}, "
            f"destinations={{}}, relationships={{}})"
        )

        obj_id_2 = collection.add(generate_object_type())
        relation_id = collection.add_relationship(obj_id, obj_id_2)
        assert (
            repr(collection)
            == f"CollectionType(attached_objects={{'{obj_id}': Mandatory name:MockedObjectType(name='Mandatory name'), "
            f"'{obj_id_2}': Mandatory name:MockedObjectType(name='Mandatory name')}}, "
            f"destinations={{}}, "
            f"relationships={{'{relation_id}': ('{obj_id}', '{obj_id_2}')}})"
        )

    def test_repr_with_destination(self):
        collection = CollectionType()

        destination = Destination(
            project="PROJECT_A",
            collection="COLLECTION_A",
        )

        obj_id = collection.add(
            generate_object_type(),
            destination=destination,
        )

        assert (
            repr(collection)
            == f"CollectionType(attached_objects={{'{obj_id}': Mandatory name:MockedObjectType(name='Mandatory name')}}, "
            f"destinations={{'{obj_id}': Destination(space=None, project='PROJECT_A', collection='COLLECTION_A')}}, "
            f"relationships={{}})"
        )

    def test_add(self):
        """Test the method `add` from the class `CollectionType`."""
        collection = CollectionType()

        with pytest.raises(
            TypeError,
            match="Expected an ObjectType instance, got `MockedVocabularyType`",
        ):
            entity_id = collection.add(generate_vocabulary_type())

        with pytest.raises(
            ValueError,
            match="The following mandatory fields are missing for ObjectType 'MockedObjectType': name",
        ):
            entity_id = collection.add(generate_object_type_miss_mandatory())

        entity_id = collection.add(generate_object_type())
        assert entity_id.startswith("MOCKOBJTYPE")
        assert entity_id in collection.attached_objects.keys()
        assert entity_id not in collection.destinations

        destination = Destination(
            project="PROJECT_A",
        )
        entity_with_destination = generate_object_type()
        entity_with_destination_id = collection.add(
            entity_with_destination,
            destination=destination,
        )
        assert entity_with_destination_id in collection.attached_objects
        assert entity_with_destination_id in collection.destinations
        assert collection.destinations[entity_with_destination_id] == destination

    def test_remove(self):
        """Test the method `remove` from the class `CollectionType`."""
        collection = CollectionType()
        entity_type = generate_object_type()

        destination = Destination(
            project="PROJECT_A",
        )

        entity_id = collection.add(
            entity_type,
            destination=destination,
        )

        with pytest.raises(
            ValueError,
            match="You must provide an `object_id` to remove the object type from the collection.",
        ):
            collection.remove("")

        with pytest.raises(
            ValueError,
            match="Object with ID 'NOT_AN_ENTITY_ID' does not exist in the collection.",
        ):
            collection.remove("NOT_AN_ENTITY_ID")

        assert entity_id in collection.attached_objects
        assert entity_id in collection.destinations

        collection.remove(entity_id)
        assert entity_id not in collection.attached_objects
        assert entity_id not in collection.destinations

    def test_add_relationship(self):
        collection = CollectionType()
        parent = generate_object_type()
        child = generate_object_type()

        with pytest.raises(
            ValueError,
            match="Both `parent` and `child` must be provided to add a relationship.",
        ):
            collection.add_relationship("", "")

        parent_id = collection.add(parent)
        child_id = collection.add(child)

        with pytest.raises(
            ValueError,
            match="Both `parent` and `child` must be assigned to objects attached to the collection.",
        ):
            collection.add_relationship(parent_id, "NOT_A_CHILD_ID")

        relationship_id = collection.add_relationship(parent_id, child_id)
        assert relationship_id.startswith("MOCKOBJTYPE")
        ids = relationship_id.split(">>")
        assert len(ids) == 2
        assert ids[0] == parent_id
        assert ids[1] == child_id


class TestObjectTypeSync:
    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_creates_missing_object_type(
        self,
        mocked_openbis_entities,
        mock_openbis_sync,
    ):
        openbis, obj_type = mock_openbis_sync

        mocked_openbis_entities.return_value.get_object_dict.return_value = {}

        openbis.get_property_type.side_effect = ValueError

        property_type = MagicMock()
        openbis.new_property_type.return_value = property_type

        entity = generate_object_type()

        result = entity.to_openbis_sync(openbis=openbis)

        openbis.new_object_type.assert_called_once()
        obj_type.save.assert_called()

        assert any(
            change.action == SyncAction.CREATED
            and change.target == SyncTarget.OBJECT_TYPE
            for change in result.changes
        )

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_updates_object_description(
        self,
        mocked_openbis_entities,
        mock_openbis_sync,
    ):
        openbis, obj_type = mock_openbis_sync

        mocked_openbis_entities.return_value.get_object_dict.return_value = {
            "MOCKED_OBJECT_TYPE": True
        }

        obj_type.description = "Old description"

        entity = generate_object_type()
        entity.properties = []

        result = entity.to_openbis_sync(openbis=openbis)

        assert obj_type.description == entity.defs.description

        change = result.changes[0]
        assert change.action == SyncAction.MODIFIED
        assert change.target == SyncTarget.OBJECT_TYPE
        assert change.field == "description"
        assert change.old_value == "Old description"

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_rejects_generated_code_prefix_change(
        self,
        mocked_openbis_entities,
        mock_openbis_sync,
    ):
        openbis, obj_type = mock_openbis_sync

        mocked_openbis_entities.return_value.get_object_dict.return_value = {
            "MOCKED_OBJECT_TYPE": True
        }

        obj_type.generatedCodePrefix = "OLD_PREFIX"

        entity = generate_object_type()
        entity.properties = []

        result = entity.to_openbis_sync(openbis=openbis)

        change = result.changes[0]

        assert change.action == SyncAction.REJECTED
        assert change.target == SyncTarget.OBJECT_TYPE
        assert change.field == "generated_code_prefix"
        assert change.old_value == "OLD_PREFIX"
        assert change.new_value == "MOCKOBJTYPE"

    def test_update_existing_property_rejects_data_type_change(self):
        entity = generate_object_type()

        prop = next(prop for prop in entity.properties if prop.code == "ALIAS")

        property_type = MagicMock()
        property_type.dataType = "INTEGER"

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        property_type.save.assert_not_called()

        change = result.changes[0]

        assert change.action == SyncAction.REJECTED
        assert change.target == SyncTarget.PROPERTY_TYPE
        assert change.field == "data_type"

    @pytest.mark.parametrize(
        "current_target",
        ["INSTRUMENT", {"code": "INSTRUMENT"}],
    )
    def test_update_object_property_rejects_target_change(self, current_target):
        entity = generate_object_type()

        prop = PropertyTypeAssignment(
            code="OPERATOR",
            data_type="OBJECT",
            object_code="PERSON",
            property_label="Operator",
            description="Person performing the activity",
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.dataType = "SAMPLE"
        property_type.sampleType = current_target

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        property_type.save.assert_not_called()
        obj_type.assign_property.assert_not_called()

        assert len(result.changes) == 1

        change = result.changes[0]

        assert change.action == SyncAction.REJECTED
        assert change.target == SyncTarget.PROPERTY_TYPE
        assert change.code == "OPERATOR"
        assert change.field == "object_code"
        assert change.old_value == "INSTRUMENT"
        assert change.new_value == "PERSON"

    def test_update_object_property_accepts_matching_target(self):
        entity = generate_object_type()

        prop = PropertyTypeAssignment(
            code="OPERATOR",
            data_type="OBJECT",
            object_code="PERSON",
            property_label="Operator",
            description="Person performing the activity",
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.dataType = "SAMPLE"
        property_type.sampleType = "PERSON"
        property_type.label = prop.openbis_property_label
        property_type.description = prop.openbis_description

        assignment = MagicMock()
        assignment.code = prop.code
        assignment.section = prop.section
        assignment.mandatory = prop.mandatory
        assignment.showInEditView = prop.show_in_edit_views
        assignment.ordinal = prop.ordinal

        obj_type = MagicMock()
        obj_type.get_property_assignments.return_value = [assignment]

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        assert not any(
            change.action == SyncAction.REJECTED for change in result.changes
        )

        property_type.save.assert_not_called()
        obj_type.assign_property.assert_not_called()

    @pytest.mark.parametrize("object_code", [None, "(ALL)"])
    def test_update_unrestricted_object_property(self, object_code):
        entity = generate_object_type()

        prop = PropertyTypeAssignment(
            code="INPUTS",
            data_type="OBJECT",
            object_code=object_code,
            property_label="Inputs",
            description="Input objects",
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.dataType = "SAMPLE"
        property_type.sampleType = None
        property_type.label = prop.openbis_property_label
        property_type.description = prop.openbis_description

        assignment = MagicMock()
        assignment.code = prop.code
        assignment.section = prop.section
        assignment.mandatory = prop.mandatory
        assignment.showInEditView = prop.show_in_edit_views
        assignment.ordinal = prop.ordinal

        obj_type = MagicMock()
        obj_type.get_property_assignments.return_value = [assignment]

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        assert not any(
            change.action == SyncAction.REJECTED for change in result.changes
        )

        property_type.save.assert_not_called()
        obj_type.assign_property.assert_not_called()

    def test_update_existing_property_modifies_label(self):
        entity = generate_object_type()

        prop = next(prop for prop in entity.properties if prop.code == "ALIAS")

        property_type = MagicMock()
        property_type.dataType = "VARCHAR"
        property_type.label = "Old alias"
        property_type.description = prop.description

        assignment = MagicMock()
        assignment.code = "ALIAS"
        assignment.section = prop.section
        assignment.mandatory = prop.mandatory
        assignment.showInEditView = prop.show_in_edit_views
        assignment.ordinal = prop.ordinal

        obj_type = MagicMock()
        obj_type.get_property_assignments.return_value = [assignment]

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        assert property_type.label == prop.property_label
        property_type.save.assert_called_once()

        assert any(
            change.action == SyncAction.MODIFIED
            and change.target == SyncTarget.PROPERTY_TYPE
            and change.field == "property_label"
            for change in result.changes
        )

    def test_update_internal_property_is_unchanged(self):
        entity = generate_object_type()

        prop = next(prop for prop in entity.properties if prop.code.startswith("$"))

        openbis = MagicMock()
        obj_type = MagicMock()
        result = SyncResult()

        entity._update_existing_property(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        openbis.get_property_type.assert_not_called()

        change = result.changes[0]

        assert change.action == SyncAction.UNCHANGED
        assert change.target == SyncTarget.PROPERTY_ASSIGNMENT

    def test_create_property_assignment_creates_missing_property_type(self):
        entity = generate_object_type()

        prop = next(prop for prop in entity.properties if prop.code == "ALIAS")

        openbis = MagicMock()
        openbis.get_property_type.side_effect = ValueError

        property_type = MagicMock()
        openbis.new_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        openbis.new_property_type.assert_called_once()
        property_type.save.assert_called_once()

        obj_type.assign_property.assert_called_once_with(
            prop="ALIAS",
            section=prop.section,
            mandatory=prop.mandatory,
            showInEditView=prop.show_in_edit_views,
            ordinal=prop.ordinal,
        )

        assert any(
            change.action == SyncAction.CREATED
            and change.target == SyncTarget.PROPERTY_TYPE
            for change in result.changes
        )

        assert any(
            change.action == SyncAction.CREATED
            and change.target == SyncTarget.PROPERTY_ASSIGNMENT
            for change in result.changes
        )

    @pytest.mark.parametrize(
        "object_code",
        ["DATA_TRANSFER_PACKAGE", "(ALL)", None],
    )
    def test_create_object_property_preserves_target_type(self, object_code):
        entity = generate_object_type()
        prop = PropertyTypeAssignment(
            code="INPUT_DATA_PACKAGE",
            data_type="OBJECT",
            object_code=object_code,
            property_label="Input data package",
            description="Optional input package",
            mandatory=False,
            section="Transfer Details",
        )
        openbis = MagicMock()
        openbis.get_property_type.side_effect = ValueError

        entity._create_property_assignment(
            prop=prop,
            obj_type=MagicMock(),
            openbis=openbis,
            result=SyncResult(),
        )

        kwargs = openbis.new_property_type.call_args.kwargs
        assert kwargs["dataType"] == "SAMPLE"
        if object_code in (None, "(ALL)"):
            assert "sampleType" not in kwargs
        else:
            assert kwargs["sampleType"] == object_code

    def test_create_property_assignment_reuses_existing_property_type(self):
        entity = generate_object_type()
        prop = next(p for p in entity.properties if p.code == "ALIAS")

        property_type = MagicMock()
        property_type.dataType = "VARCHAR"
        property_type.label = prop.openbis_property_label
        property_type.description = prop.openbis_description

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        openbis.new_property_type.assert_not_called()
        property_type.save.assert_not_called()
        obj_type.assign_property.assert_called_once()

        assert len(result.changes) == 1
        assert result.changes[0].action == SyncAction.CREATED
        assert result.changes[0].target == SyncTarget.PROPERTY_ASSIGNMENT

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_uses_overridden_property_requirement(
        self,
        mocked_openbis_entities,
        mock_openbis_sync,
    ):
        """Synchronize a child override without duplicating parent assignments."""
        openbis, obj_type = mock_openbis_sync

        parent = type(generate_object_type())

        class RequiredAlias(parent):
            alias = parent.alias.model_copy(update={"mandatory": True})

        class OptionalAlias(RequiredAlias):
            alias = RequiredAlias.alias.model_copy(update={"mandatory": False})

        entity = OptionalAlias()

        # Verify Python inheritance resolves to the child definition.
        assert RequiredAlias.alias.mandatory is True
        assert OptionalAlias.alias.mandatory is False
        assert parent.alias.mandatory is False
        assert [p.code for p in entity.properties].count("ALIAS") == 1

        # Simulate an existing object type and its property assignments.
        mocked_openbis_entities.return_value.get_object_dict.return_value = {
            entity.defs.code: True
        }

        obj_type.description = entity.defs.openbis_description
        obj_type.generatedCodePrefix = entity.defs.generated_code_prefix

        assignment = MagicMock()
        assignment.code = "ALIAS"
        assignment.section = OptionalAlias.alias.section
        assignment.mandatory = True  # Current openBIS state
        assignment.showInEditView = OptionalAlias.alias.show_in_edit_views
        assignment.ordinal = OptionalAlias.alias.ordinal

        assignments = MagicMock()
        assignments.df = {"code": [prop.code for prop in entity.properties]}
        assignments.__iter__.return_value = iter([assignment])

        obj_type.get_property_assignments.return_value = assignments

        property_type = MagicMock()
        property_type.dataType = "VARCHAR"
        property_type.label = OptionalAlias.alias.openbis_property_label
        property_type.description = OptionalAlias.alias.openbis_description
        openbis.get_property_type.return_value = property_type

        # Run the actual synchronization.
        result = entity.to_openbis_sync(openbis=openbis)

        # The child override must be sent to openBIS exactly once.
        obj_type.assign_property.assert_called_once_with(
            prop="ALIAS",
            section=OptionalAlias.alias.section,
            mandatory=False,
            showInEditView=OptionalAlias.alias.show_in_edit_views,
            ordinal=OptionalAlias.alias.ordinal,
        )

        # The synchronization result must report the requirement change.
        assert any(
            change.action == SyncAction.MODIFIED
            and change.target == SyncTarget.PROPERTY_ASSIGNMENT
            and change.code == "ALIAS"
            and change.field == "mandatory"
            and change.old_value is True
            and change.new_value is False
            for change in result.changes
        )

        # No new property type should be created.
        openbis.new_property_type.assert_not_called()

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_uses_simple_code_for_inherited_object_type(
        self,
        mocked_openbis_entities,
        mock_openbis_sync,
    ):
        openbis, obj_type = mock_openbis_sync

        class Root(ObjectType):
            defs = ObjectTypeDef(
                code="ROOT",
                description="Root object type",
            )

        class Entity(Root):
            defs = ObjectTypeDef(
                code="ENTITY",
                description="Entity object type",
            )

        class Person(Entity):
            defs = ObjectTypeDef(
                code="PERSON",
                description="Person object type",
                generated_code_prefix="PER",
            )

        # Confirm Python inheritance is independent of the openBIS code.
        assert Person.get_hierarchy() == [
            "ROOT",
            "ENTITY",
            "PERSON",
        ]
        assert Person.defs.code == "PERSON"

        # Simulate an openBIS instance where PERSON does not exist.
        mocked_openbis_entities.return_value.get_object_dict.return_value = {}

        person = Person()
        person.to_openbis_sync(openbis=openbis)

        openbis.new_object_type.assert_called_once_with(
            code="PERSON",
            description=Person.defs.openbis_description,
            validationPlugin=Person.defs.validation_script,
            generatedCodePrefix="PER",
            autoGeneratedCode=Person.defs.auto_generate_codes,
        )

        obj_type.save.assert_called_once()

        # Now simulate an existing PERSON type.
        mocked_openbis_entities.return_value.get_object_dict.return_value = {
            "PERSON": True,
        }

        openbis.reset_mock()
        obj_type.description = Person.defs.openbis_description
        obj_type.generatedCodePrefix = Person.defs.generated_code_prefix

        person.to_openbis_sync(openbis=openbis)

        # The existing type should be retrieved using its simple code.
        openbis.get_object_type.assert_called_with("PERSON")
        openbis.new_object_type.assert_not_called()

    @pytest.mark.parametrize(
        "data_type, expected_field",
        [
            ("INTEGER", "data_type"),
            ("BOOLEAN", "data_type"),
        ],
    )
    def test_create_assignment_rejects_incompatible_data_type(
        self, data_type, expected_field
    ):
        entity = generate_object_type()
        prop = next(p for p in entity.properties if p.code == "ALIAS")

        property_type = MagicMock()
        property_type.dataType = data_type

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        openbis.new_property_type.assert_not_called()
        property_type.save.assert_not_called()
        obj_type.assign_property.assert_not_called()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.REJECTED
        assert change.target == SyncTarget.PROPERTY_TYPE
        assert change.field == expected_field

    @pytest.mark.parametrize(
        "current_target",
        ["INSTRUMENT", {"code": "INSTRUMENT"}, None],
    )
    def test_create_assignment_rejects_incompatible_object_target(self, current_target):
        entity = generate_object_type()

        prop = PropertyTypeAssignment(
            code="OPERATOR",
            data_type="OBJECT",
            object_code="PERSON",
            property_label="Operator",
            description="Person performing the activity",
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.dataType = "SAMPLE"
        property_type.sampleType = current_target

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        obj_type.assign_property.assert_not_called()
        property_type.save.assert_not_called()

        assert len(result.changes) == 1
        assert result.changes[0].action == SyncAction.REJECTED
        assert result.changes[0].field == "object_code"

    def test_create_assignment_rejects_incompatible_vocabulary(self):
        entity = generate_object_type()

        prop = PropertyTypeAssignment(
            code="CATEGORY",
            data_type="CONTROLLEDVOCABULARY",
            vocabulary_code="EXPECTED_VOCAB",
            property_label="Category",
            description="Category",
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.dataType = "CONTROLLEDVOCABULARY"
        property_type.vocabulary = "OTHER_VOCAB"

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        obj_type.assign_property.assert_not_called()
        property_type.save.assert_not_called()

        assert len(result.changes) == 1
        assert result.changes[0].action == SyncAction.REJECTED
        assert result.changes[0].field == "vocabulary_code"

    def test_create_assignment_updates_existing_property_metadata(self):
        entity = generate_object_type()
        prop = next(p for p in entity.properties if p.code == "ALIAS")

        property_type = MagicMock()
        property_type.dataType = "VARCHAR"
        property_type.label = "Old label"
        property_type.description = "Old description"

        openbis = MagicMock()
        openbis.get_property_type.return_value = property_type

        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        assert property_type.label == prop.openbis_property_label
        assert property_type.description == prop.openbis_description

        property_type.save.assert_called_once()
        obj_type.assign_property.assert_called_once()

        assert {
            change.field
            for change in result.changes
            if change.action == SyncAction.MODIFIED
        } == {"property_label", "description"}

    @pytest.mark.parametrize(
        "data_type, metadata",
        [
            ("VARCHAR", None),
            ("VARCHAR", {}),
            ("VARCHAR", {"other_setting": "keep"}),
            (
                "MULTILINE_VARCHAR",
                {"custom_widget": "Word Processor", "other_setting": "keep"},
            ),
            ("XML", {"custom_widget": "Spreadsheet"}),
        ],
    )
    def test_create_property_type_passes_metadata(self, data_type, metadata):
        entity = generate_object_type()
        prop = PropertyTypeAssignment(
            code="CONTENT",
            property_label="Content",
            description="Content",
            data_type=data_type,
            metadata=metadata,
            mandatory=False,
            section="General Information",
        )

        openbis = MagicMock()
        openbis.get_property_type.side_effect = ValueError("Property not found")
        obj_type = MagicMock()
        result = SyncResult()

        entity._create_property_assignment(
            prop=prop,
            obj_type=obj_type,
            openbis=openbis,
            result=result,
        )

        openbis.new_property_type.assert_called_once()
        creation_kwargs = openbis.new_property_type.call_args.kwargs

        if metadata:
            assert creation_kwargs["metaData"] == metadata
        else:
            assert "metaData" not in creation_kwargs

        openbis.new_property_type.return_value.save.assert_called_once()
        obj_type.assign_property.assert_called_once_with(
            prop=prop.code,
            section=prop.section,
            mandatory=prop.mandatory,
            showInEditView=prop.show_in_edit_views,
            ordinal=prop.ordinal,
        )

    @pytest.mark.parametrize(
        "current_metadata, desired_metadata, expected_metadata, changed",
        [
            (
                None,
                {"custom_widget": "Word Processor"},
                {"custom_widget": "Word Processor"},
                True,
            ),
            (
                {"other_setting": "keep"},
                {"custom_widget": "Word Processor"},
                {"other_setting": "keep", "custom_widget": "Word Processor"},
                True,
            ),
            (
                {"custom_widget": "Word Processor", "other_setting": "old"},
                {"other_setting": "new"},
                {"custom_widget": "Word Processor", "other_setting": "new"},
                True,
            ),
            (
                {"custom_widget": "Word Processor", "other_setting": "keep"},
                {"custom_widget": "Word Processor"},
                {"custom_widget": "Word Processor", "other_setting": "keep"},
                False,
            ),
            (
                {"custom_widget": "Word Processor"},
                None,
                {"custom_widget": "Word Processor"},
                False,
            ),
            (
                {"custom_widget": "Word Processor"},
                {},
                {"custom_widget": "Word Processor"},
                False,
            ),
        ],
    )
    def test_sync_property_metadata_preserves_unrelated_keys(
        self, current_metadata, desired_metadata, expected_metadata, changed
    ):
        entity = generate_object_type()
        prop = PropertyTypeAssignment(
            code="CONTENT",
            property_label="Content",
            description="Content",
            data_type="MULTILINE_VARCHAR",
            metadata=desired_metadata,
            mandatory=False,
            section="General Information",
        )

        property_type = MagicMock()
        property_type.label = prop.openbis_property_label
        property_type.description = prop.openbis_description
        property_type.metaData = current_metadata
        result = SyncResult()

        entity._sync_property_type_metadata(
            prop=prop,
            property_type=property_type,
            result=result,
        )

        assert property_type.metaData == expected_metadata

        if changed:
            property_type.save.assert_called_once()
            assert len(result.changes) == 1
            change = result.changes[0]
            assert change.action == SyncAction.MODIFIED
            assert change.target == SyncTarget.PROPERTY_TYPE
            assert change.code == prop.code
            assert change.field == "metadata"
            assert change.old_value == (current_metadata or {})
            assert change.new_value == expected_metadata
        else:
            property_type.save.assert_not_called()
            assert not result.changes


class TestVocabularyTypeSync:
    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_creates_missing_vocabulary(
        self,
        mocked_openbis_entities,
    ):
        mocked_openbis_entities.return_value.get_vocabulary_dict.return_value = {}

        openbis = MagicMock()
        vocabulary = MagicMock()
        openbis.new_vocabulary.return_value = vocabulary

        entity = generate_vocabulary_type()

        result = entity.to_openbis_sync(openbis=openbis)

        openbis.new_vocabulary.assert_called_once_with(
            code="MOCKED_VOCABULARY_TYPE",
            description=entity.defs.description,
            terms=[
                {
                    "code": "OPTION_A",
                    "label": "Option A",
                    "description": "Option A from two possible options in the vocabulary",
                },
                {
                    "code": "OPTION_B",
                    "label": "Option B",
                    "description": "Option B from two possible options in the vocabulary",
                },
            ],
        )

        vocabulary.save.assert_called_once()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.CREATED
        assert change.target == SyncTarget.VOCABULARY
        assert change.code == "MOCKED_VOCABULARY_TYPE"

    def test_sync_vocabulary_definition_updates_description(self):
        entity = generate_vocabulary_type()

        vocabulary = MagicMock()
        vocabulary.description = "Old description"

        result = SyncResult()

        entity._sync_vocabulary_definition(
            vocabulary=vocabulary,
            result=result,
        )

        assert vocabulary.description == entity.defs.description
        vocabulary.save.assert_called_once()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.MODIFIED
        assert change.target == SyncTarget.VOCABULARY
        assert change.code == entity.defs.code
        assert change.field == "description"
        assert change.old_value == "Old description"
        assert change.new_value == entity.defs.description

    def test_sync_vocabulary_definition_does_nothing_when_unchanged(self):
        entity = generate_vocabulary_type()

        vocabulary = MagicMock()
        vocabulary.description = entity.defs.description

        result = SyncResult()

        entity._sync_vocabulary_definition(
            vocabulary=vocabulary,
            result=result,
        )

        vocabulary.save.assert_not_called()
        assert result.changes == []

    def test_update_existing_vocabulary_term_modifies_label(self):
        entity = generate_vocabulary_type()
        term = next(term for term in entity.terms if term.code == "OPTION_A")

        openbis_term = MagicMock()
        openbis_term.label = "Old label"
        openbis_term.description = term.description
        openbis_term.official = term.official

        result = SyncResult()

        entity._update_existing_vocabulary_term(
            term=term,
            openbis_term=openbis_term,
            result=result,
        )

        assert openbis_term.label == term.label
        openbis_term.save.assert_called_once()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.MODIFIED
        assert change.target == SyncTarget.VOCABULARY_TERM
        assert change.code == "OPTION_A"
        assert change.parent_code == entity.defs.code
        assert change.field == "label"
        assert change.old_value == "Old label"
        assert change.new_value == term.label

    def test_update_existing_vocabulary_term_modifies_description(self):
        entity = generate_vocabulary_type()
        term = next(term for term in entity.terms if term.code == "OPTION_A")

        openbis_term = MagicMock()
        openbis_term.label = term.label
        openbis_term.description = "Old description"
        openbis_term.official = term.official

        result = SyncResult()

        entity._update_existing_vocabulary_term(
            term=term,
            openbis_term=openbis_term,
            result=result,
        )

        assert openbis_term.description == term.description
        openbis_term.save.assert_called_once()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.MODIFIED
        assert change.target == SyncTarget.VOCABULARY_TERM
        assert change.field == "description"
        assert change.old_value == "Old description"
        assert change.new_value == term.description

    def test_update_existing_vocabulary_term_modifies_label_and_description(self):
        entity = generate_vocabulary_type()
        term = next(term for term in entity.terms if term.code == "OPTION_A")

        openbis_term = MagicMock()
        openbis_term.label = "Old label"
        openbis_term.description = "Old description"
        openbis_term.official = term.official

        result = SyncResult()

        entity._update_existing_vocabulary_term(
            term=term,
            openbis_term=openbis_term,
            result=result,
        )

        openbis_term.save.assert_called_once()

        assert len(result.changes) == 2

        fields = {change.field for change in result.changes}
        assert fields == {"label", "description"}

        assert all(
            change.action == SyncAction.MODIFIED
            and change.target == SyncTarget.VOCABULARY_TERM
            and change.code == "OPTION_A"
            for change in result.changes
        )

    def test_update_existing_vocabulary_term_rejects_official_change(self):
        entity = generate_vocabulary_type()
        term = next(term for term in entity.terms if term.code == "OPTION_A")

        openbis_term = MagicMock()
        openbis_term.label = term.label
        openbis_term.description = term.description
        openbis_term.official = not term.official

        result = SyncResult()

        entity._update_existing_vocabulary_term(
            term=term,
            openbis_term=openbis_term,
            result=result,
        )

        # `official` is forbidden, so the term must not be saved.
        openbis_term.save.assert_not_called()

        assert len(result.changes) == 1

        change = result.changes[0]
        assert change.action == SyncAction.REJECTED
        assert change.target == SyncTarget.VOCABULARY_TERM
        assert change.code == "OPTION_A"
        assert change.parent_code == entity.defs.code
        assert change.field == "official"
        assert change.old_value == openbis_term.official
        assert change.new_value == term.official

    def test_update_existing_vocabulary_term_does_nothing_when_unchanged(self):
        entity = generate_vocabulary_type()
        term = next(term for term in entity.terms if term.code == "OPTION_A")

        openbis_term = MagicMock()
        openbis_term.label = term.label
        openbis_term.description = term.description
        openbis_term.official = term.official

        result = SyncResult()

        entity._update_existing_vocabulary_term(
            term=term,
            openbis_term=openbis_term,
            result=result,
        )

        openbis_term.save.assert_not_called()
        assert result.changes == []

    def test_sync_vocabulary_terms_creates_missing_term(self):
        entity = generate_vocabulary_type()

        # Only OPTION_A exists in openBIS.
        openbis_term_a = MagicMock()
        openbis_term_a.label = entity.terms[0].label
        openbis_term_a.description = entity.terms[0].description
        openbis_term_a.official = entity.terms[0].official

        openbis_terms = MagicMock()
        openbis_terms.df.__getitem__.return_value = ["OPTION_A"]
        openbis_terms.__getitem__.return_value = openbis_term_a

        vocabulary = MagicMock()
        vocabulary.get_terms.return_value = openbis_terms

        openbis = MagicMock()
        created_term = MagicMock()
        openbis.new_term.return_value = created_term

        result = SyncResult()

        entity._sync_vocabulary_terms(
            vocabulary=vocabulary,
            openbis=openbis,
            result=result,
        )

        openbis.new_term.assert_called_once_with(
            code="OPTION_B",
            vocabularyCode="MOCKED_VOCABULARY_TYPE",
            label="Option B",
            description="Option B from two possible options in the vocabulary",
        )
        created_term.save.assert_called_once()

        assert any(
            change.action == SyncAction.CREATED
            and change.target == SyncTarget.VOCABULARY_TERM
            and change.code == "OPTION_B"
            and change.parent_code == entity.defs.code
            for change in result.changes
        )

    def test_sync_vocabulary_terms_rejects_deletion(self):
        entity = generate_vocabulary_type()

        openbis_term_a = MagicMock()
        openbis_term_a.label = entity.terms[0].label
        openbis_term_a.description = entity.terms[0].description
        openbis_term_a.official = entity.terms[0].official

        openbis_term_b = MagicMock()
        openbis_term_b.label = entity.terms[1].label
        openbis_term_b.description = entity.terms[1].description
        openbis_term_b.official = entity.terms[1].official

        extra_term = MagicMock()

        openbis_terms = MagicMock()
        openbis_terms.df.__getitem__.return_value = [
            "OPTION_A",
            "OPTION_B",
            "OPTION_C",
        ]

        openbis_terms.__getitem__.side_effect = lambda code: {
            "OPTION_A": openbis_term_a,
            "OPTION_B": openbis_term_b,
            "OPTION_C": extra_term,
        }[code]

        vocabulary = MagicMock()
        vocabulary.get_terms.return_value = openbis_terms

        openbis = MagicMock()
        result = SyncResult()

        entity._sync_vocabulary_terms(
            vocabulary=vocabulary,
            openbis=openbis,
            result=result,
        )

        openbis.new_term.assert_not_called()

        rejected = [
            change for change in result.changes if change.action == SyncAction.REJECTED
        ]

        assert len(rejected) == 1

        change = rejected[0]
        assert change.target == SyncTarget.VOCABULARY_TERM
        assert change.code == "OPTION_C"
        assert change.parent_code == entity.defs.code
        assert change.field == "code"
        assert change.old_value == "OPTION_C"
        assert change.new_value is None

    @patch("bam_masterdata.metadata.entities.OpenbisEntities")
    def test_sync_existing_vocabulary(
        self,
        mocked_openbis_entities,
    ):
        mocked_openbis_entities.return_value.get_vocabulary_dict.return_value = {
            "MOCKED_VOCABULARY_TYPE": True
        }

        entity = generate_vocabulary_type()

        openbis = MagicMock()
        vocabulary = MagicMock()
        openbis.get_vocabulary.return_value = vocabulary

        with (
            patch.object(entity, "_sync_vocabulary_definition") as sync_definition,
            patch.object(entity, "_sync_vocabulary_terms") as sync_terms,
        ):
            result = entity.to_openbis_sync(openbis=openbis)

        openbis.get_vocabulary.assert_called_once_with("MOCKED_VOCABULARY_TYPE")

        sync_definition.assert_called_once_with(
            vocabulary=vocabulary,
            result=result,
        )

        sync_terms.assert_called_once_with(
            vocabulary=vocabulary,
            openbis=openbis,
            result=result,
        )


class TestObjectTypeHierarchy:
    class Root(ObjectType):
        defs = ObjectTypeDef(
            code="ROOT",
            description="Root",
        )

    class Entity(Root):
        defs = ObjectTypeDef(
            code="ENTITY",
            description="Entity",
        )

    class MaterialEntity(Entity):
        defs = ObjectTypeDef(
            code="MATERIAL_ENTITY",
            description="Material entity",
        )

    class Organism(MaterialEntity):
        defs = ObjectTypeDef(
            code="ORGANISM",
            description="Organism",
        )

    class Person(Organism):
        defs = ObjectTypeDef(
            code="PERSON",
            description="Person",
        )

    class Activity(Root):
        defs = ObjectTypeDef(
            code="ACTIVITY",
            description="Activity",
        )

    def test_root_hierarchy(self):
        assert self.Root.get_hierarchy() == ["ROOT"]

    def test_direct_inheritance(self):
        assert self.Entity.get_hierarchy() == ["ROOT", "ENTITY"]

    def test_deep_inheritance(self):
        assert self.Person.get_hierarchy() == [
            "ROOT",
            "ENTITY",
            "MATERIAL_ENTITY",
            "ORGANISM",
            "PERSON",
        ]

    def test_hierarchy_path(self):
        assert (
            self.Person.get_hierarchy_path()
            == "ROOT.ENTITY.MATERIAL_ENTITY.ORGANISM.PERSON"
        )

    def test_is_subtype_of(self):
        assert self.Person.is_subtype_of(self.Entity)
        assert self.Person.is_subtype_of(self.Root)
        assert self.Person.is_subtype_of(self.Person)

    def test_unrelated_types(self):
        assert not self.Person.is_subtype_of(self.Activity)
        assert not self.Activity.is_subtype_of(self.Entity)

    def test_invalid_subtype(self):
        assert not self.Person.is_subtype_of(str)
        assert not self.Person.is_subtype_of("ENTITY")

    def test_framework_class_excluded(self):
        assert ObjectType.get_hierarchy() == []
        assert self.Root.get_hierarchy() == ["ROOT"]

    def test_inherited_definition_not_duplicated(self):
        class PersonChild(self.Person):
            pass

        assert PersonChild.get_hierarchy() == self.Person.get_hierarchy()

    def test_explicit_codes_used_in_hierarchy(self):
        class CustomPerson(self.Organism):
            defs = ObjectTypeDef(
                code="BAM_PERSON",
                description="Custom person",
            )

        assert CustomPerson.get_hierarchy()[-1] == "BAM_PERSON"

    def test_multiple_inheritance(self):
        class AnotherEntity(self.Root):
            defs = ObjectTypeDef(
                code="ANOTHER_ENTITY",
                description="Another entity",
            )

        class Combined(self.Entity, AnotherEntity):
            defs = ObjectTypeDef(
                code="COMBINED",
                description="Combined entity",
            )

        with pytest.raises(ValueError, match="multiple ObjectType parents"):
            Combined.get_hierarchy()

        # Python can still determine subtype relationships.
        assert Combined.is_subtype_of(self.Entity)
        assert Combined.is_subtype_of(AnotherEntity)


@patch("bam_masterdata.metadata.entities.OpenbisEntities")
def test_sync_rejects_incompatible_unassigned_global_property(
    mocked_openbis_entities,
    mock_openbis_sync,
):
    openbis, obj_type = mock_openbis_sync
    entity = generate_object_type()

    # Limit the test to the ALIAS property.
    prop = next(p for p in entity.properties if p.code == "ALIAS")
    entity.properties = [prop]

    # The object type exists, but ALIAS is not assigned to it.
    mocked_openbis_entities.return_value.get_object_dict.return_value = {
        entity.defs.code: True,
    }

    obj_type.description = entity.defs.openbis_description
    obj_type.generatedCodePrefix = entity.defs.generated_code_prefix

    # ALIAS exists globally with an incompatible data type.
    property_type = MagicMock()
    property_type.dataType = "INTEGER"
    openbis.get_property_type.return_value = property_type

    result = entity.to_openbis_sync(openbis=openbis)

    obj_type.assign_property.assert_not_called()
    openbis.new_property_type.assert_not_called()
    property_type.save.assert_not_called()

    assert any(
        change.action == SyncAction.REJECTED
        and change.target == SyncTarget.PROPERTY_TYPE
        and change.code == "ALIAS"
        and change.field == "data_type"
        for change in result.changes
    )

    assert not any(
        change.action == SyncAction.CREATED
        and change.target == SyncTarget.PROPERTY_ASSIGNMENT
        for change in result.changes
    )
