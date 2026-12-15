import sys
from datetime import UTC, datetime

import pytest
import structlog

from bam_masterdata.logger import logger


@pytest.mark.parametrize(
    "level",
    ["debug", "info", "warning", "error", "critical"],
)
def test_logger_records_message(cleared_log_storage, level):
    """Log messages include the expected event, level and UTC timestamp."""
    getattr(logger, level)("Test message")

    assert len(cleared_log_storage) == 1

    event = cleared_log_storage[0]

    assert event["event"] == "Test message"
    assert event["level"] == level
    assert datetime.fromisoformat(event["timestamp"]).tzinfo == UTC


def test_logger_is_independent_of_global_configuration(cleared_log_storage):
    """Messages from unrelated structlog loggers are not captured."""
    external_logger = structlog.get_logger()

    external_logger.info("Unrelated application message")

    assert cleared_log_storage == []


def test_logger_records_structured_metadata(cleared_log_storage):
    """Additional structured metadata is preserved."""
    logger.info("Object synchronized", object_code="SAMPLE", object_count=10)

    event = cleared_log_storage[0]

    assert event["object_code"] == "SAMPLE"
    assert event["object_count"] == 10


def test_logger_preserves_event_order(cleared_log_storage):
    """Messages are stored in the order in which they are emitted."""
    logger.info("Starting synchronization")
    logger.warning("Missing property")
    logger.error("Synchronization failed")

    assert [event["level"] for event in cleared_log_storage] == [
        "info",
        "warning",
        "error",
    ]


def test_logger_handles_explicit_traceback(capsys):
    """Logging an exception must preserve the original error."""
    try:
        raise ValueError("Invalid sample")
    except ValueError:
        logger.exception("Parsing failed", exc_info=sys.exc_info())

    output = capsys.readouterr().out

    assert "Parsing failed" in output
    assert "ValueError" in output
    assert "Invalid sample" in output


def test_logger_preserves_bound_context(cleared_log_storage):
    """Bound context is included without modifying the original logger."""
    bound_logger = logger.bind(object_code="SAMPLE")

    bound_logger.info("Synchronizing object")
    logger.info("Synchronization completed")

    assert cleared_log_storage[0]["object_code"] == "SAMPLE"
    assert "object_code" not in cleared_log_storage[1]
