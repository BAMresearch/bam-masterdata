import sys
from shutil import copyfile

import pytest
from pydantic import ValidationError

from bam_masterdata.metadata import discovery
from tests import schemas


@pytest.fixture
def version_package(tmp_path, monkeypatch):
    root = tmp_path / "_bam_test_datamodel"
    package = root / "v1"
    package.mkdir(parents=True)
    (root / "__init__.py").touch()
    (package / "__init__.py").touch()

    monkeypatch.syspath_prepend(tmp_path)
    monkeypatch.setattr(discovery, "_DATAMODEL", root.name)

    yield package

    for name in list(sys.modules):
        if name == root.name or name.startswith(f"{root.name}."):
            del sys.modules[name]


class TestDiscovery:
    def test_full_version(self, version_package):
        copyfile(schemas.__file__, version_package / "__init__.py")

        other = version_package.parent / "v0"
        other.mkdir()
        (other / "__init__.py").write_text("raise AssertionError('v0 imported')")

        domain = version_package / "domain"
        domain.mkdir()
        (domain / "__init__.py").touch()
        (domain / "objects.py").write_text(
            """from .. import Sample
from bam_masterdata.metadata.definitions import ObjectTypeDef
from tests.schemas import Root

class LocalSample(Sample):
    pass

class Powder(Sample):
    defs = ObjectTypeDef(code="POWDER", description="Powder", code_prefix="PWD")

Alias = Powder
"""
        )

        registry = discovery.discover_schema("v1")

        assert registry.version == "v1"
        assert [cls.defs.code for cls in registry.object_types] == [
            "ROOT",
            "SAMPLE",
            "POWDER",
        ]
        assert [cls.defs.code for cls in registry.vocabularies] == ["ACTIVITY_STATUS"]

    def test_ignores_unrelated_class(self, version_package):
        (version_package / "helpers.py").write_text(
            "from tests.schemas import Sample\nclass Helper:\n    defs = Sample.defs\n"
        )

        registry = discovery.discover_schema("v1")

        assert registry.object_types == ()
        assert registry.vocabularies == ()

    def test_conflicting_codes(self, version_package):
        copyfile(schemas.__file__, version_package / "first.py")
        copyfile(schemas.__file__, version_package / "second.py")

        with pytest.raises(ValidationError, match="Duplicate code 'ROOT'"):
            discovery.discover_schema("v1")

    def test_invalid_version(self):
        with pytest.raises(ValueError, match="Invalid datamodel version"):
            discovery.discover_schema("../v1")

    def test_unknown_version(self, version_package):
        with pytest.raises(ValueError, match="does not exist"):
            discovery.discover_schema("v2")

    @pytest.mark.parametrize("path", ["__init__.py", "domain/__init__.py", "base.py"])
    def test_broken_import(self, version_package, path):
        module = version_package / path
        module.parent.mkdir(exist_ok=True)
        module.write_text("import missing_dependency_xyz\n")

        with pytest.raises(ModuleNotFoundError, match="missing_dependency_xyz"):
            discovery.discover_schema("v1")
