import pytest

from bam_masterdata import datamodel
from bam_masterdata.datamodel import Sample, Synthesis, ThermographySetup
from bam_masterdata.metadata.discovery import discover_schema
from bam_masterdata.metadata.validation import InstanceIssue, InstanceValidationError


@pytest.fixture(scope="module")
def registry():
    """Discover the complete v1 package once, including domain subpackages."""
    return discover_schema("v1")


def test_public_object_types(registry):
    """Expose each registered v1 object type once under its original class name."""
    names = [cls.__name__ for cls in registry.object_types]

    assert datamodel.__all__ == sorted(names)

    for cls in registry.object_types:
        assert getattr(datamodel, cls.__name__) is cls


def test_domain_discovery(registry):
    """Catch missing subpackages even if no other type references them."""
    expected = {
        "GMO_SAMPLE",
        "BUILDING_MATERIALS_SAMPLE",
        "CREEP_TEST_PIECE",
        "THERMOGRAPHY_SETUP",
        "WELDING_WIRE",
    }

    assert expected <= {cls.defs.code for cls in registry.object_types}


def test_v1_schema(registry):
    """Report all unresolved targets and inconsistent property definitions."""
    registry.validate_schema()


def test_synthesis(registry):
    """Use a Sample as an Entity input and preserve both inherited arrays."""
    powder = Sample(
        name="Aluminium powder",
        sample_id="P-01",
        external_identifiers=["ID-1", "ID-2"],
        external_references=["https://example.org/P-01"],
    )

    synthesis = Synthesis(
        name="Sintering",
        activity_status="PLANNED",
        inputs=[powder],
    )

    registry.validate_instance(powder)
    registry.validate_instance(synthesis)

    assert powder.external_identifiers == ["ID-1", "ID-2"]
    assert powder.external_references == ["https://example.org/P-01"]


def test_synthesis_rejects_activity_input(registry):
    """An activity can be a predecessor, but it is outside the ENTITY hierarchy."""
    first = Synthesis(name="First")
    second = Synthesis(name="Second", inputs=[first])

    with pytest.raises(InstanceValidationError) as exc:
        registry.validate_instance(second)

    assert exc.value.errors == (
        InstanceIssue("incompatible_object", "SYNTHESIS", "INPUT", "ENTITY", 0),
    )


def test_thermography_configuration(registry):
    """Accept an exact term code and reject its display label."""
    setup = ThermographySetup(
        name="Reflection setup",
        camera_sample_distance_mm=500.0,
        thermography_setup_configuration="REFLECTION",
    )

    registry.validate_instance(setup)

    setup.thermography_setup_configuration = "Reflection"

    with pytest.raises(InstanceValidationError) as exc:
        registry.validate_instance(setup)

    assert exc.value.errors == (
        InstanceIssue(
            "unknown_term",
            "THERMOGRAPHY_SETUP",
            "THERMOGRAPHY_SETUP_CONFIGURATION",
            "THERMOGRAPHIC_SETUP_CONFIG",
        ),
    )
