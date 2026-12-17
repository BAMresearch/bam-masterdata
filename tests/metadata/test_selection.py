from pathlib import Path

import pytest

from bam_masterdata.datamodel import ThermographySetup
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.registry import SchemaRegistry
from bam_masterdata.metadata.selection import select_schema
from tests.schemas import ActivityStatus, Root, Sample


@pytest.fixture
def registry():
    """Use a deliberate registration order independent of inheritance."""
    return SchemaRegistry(object_types=[Sample, Root], vocabularies=[ActivityStatus])


@pytest.fixture(scope="module")
def v1():
    """Exercise source selection against the real nested package."""
    return discover_schema("v1")


def test_full_selection(registry):
    """Keep the original registry and both namespaces."""
    result = select_schema(registry)
    assert result.registry is registry
    assert result.object_types == (Sample, Root)
    assert result.vocabularies == (ActivityStatus,)


@pytest.mark.parametrize("field", ["object_types", "vocabularies", "modules", "paths"])
def test_empty_selector(registry, field):
    """An empty request must never expand to the full schema."""
    result = registry.select_schema(**{field: []})
    assert result.object_types == result.vocabularies == ()


def test_combined_selectors(registry):
    """Mix classes and codes without changing order or repeating definitions."""
    result = registry.select_schema(
        object_types=[Root, "SAMPLE", Sample],
        vocabularies=["ACTIVITY_STATUS", ActivityStatus],
    )
    assert result.object_types == (Sample, Root)
    assert result.vocabularies == (ActivityStatus,)


def test_descendants(registry):
    """Only expand the hierarchy when requested."""
    assert registry.select_schema(object_types=[Root]).object_types == (Root,)
    result = registry.select_schema(object_types=["ROOT"], include_descendants=True)
    assert result.object_types == (Sample, Root)
    assert result.vocabularies == ()


def test_unregistered_class(registry):
    """An inherited code cannot substitute for registration."""

    class LocalSample(Sample):
        pass

    with pytest.raises(ValueError, match="Unregistered"):
        registry.select_schema(object_types=[LocalSample])


def test_invalid_selectors(registry):
    """Reject wrong namespaces, bare strings and missing source information."""
    with pytest.raises(KeyError, match="SAMPLE"):
        registry.select_schema(vocabularies=["SAMPLE"])
    with pytest.raises(TypeError, match="collections"):
        registry.select_schema(object_types="SAMPLE")
    with pytest.raises(ValueError, match="source root"):
        registry.select_schema(paths=["domain/"])


def test_domain(v1):
    """A directory includes object types and vocabularies from nested modules."""
    result = v1.select_schema(paths=["thermography/"])
    assert result == v1.select_schema(modules=["thermography"])
    assert ThermographySetup in result.object_types
    assert v1.get_vocabulary("THERMOGRAPHIC_SETUP_CONFIG") in result.vocabularies


def test_source_file(v1):
    """Use defining files, ignoring imports and implicit dependencies."""
    path = Path("thermography/object_types.py")
    result = v1.select_schema(modules=["thermography.object_types"])
    assert result == v1.select_schema(paths=[path])
    assert result == v1.select_schema(paths=[v1.source_root / path])
    assert ThermographySetup in result.object_types
    assert v1.get_object_type("PARAMETER_SET") not in result.object_types
    assert result.vocabularies == ()


def test_overlapping_sources(v1):
    """Combine independent requests and keep each matching class exactly once."""
    result = v1.select_schema(
        object_types=["SAMPLE", ThermographySetup],
        modules=["thermography.object_types"],
        paths=["thermography/object_types.py"],
    )
    objects = v1.select_schema(modules=["thermography.object_types"])
    assert result.object_types == (v1.get_object_type("SAMPLE"), *objects.object_types)
    assert result.vocabularies == ()


@pytest.mark.parametrize(
    "filters",
    [
        {"modules": ["thermo"]},
        {"paths": ["missing.py"]},
        {"paths": ["../"]},
        {"paths": [Path("")]},
        {"paths": ["missing/.."]},
        {"paths": ["thermography/object_types.py/.."]},
    ],
)
def test_invalid_source(v1, filters):
    """Reject partial names, unknown files and paths outside this version."""
    with pytest.raises(ValueError):
        v1.select_schema(**filters)
