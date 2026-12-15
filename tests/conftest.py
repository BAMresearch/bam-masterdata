import os

import pytest
from structlog.testing import LogCapture

from bam_masterdata.logger import _processors

collect_ignore = ["OLD"]

if os.getenv("_PYTEST_RAISE", "0") != "0":

    @pytest.hookimpl(tryfirst=True)
    def pytest_exception_interact(call):
        raise call.excinfo.value

    @pytest.hookimpl(tryfirst=True)
    def pytest_internalerror(excinfo):
        raise excinfo.value


@pytest.fixture
def cleared_log_storage():
    """Capture BAM log events for testing only."""
    capture = LogCapture()
    _processors.insert(-1, capture)

    try:
        yield capture.entries
    finally:
        _processors.remove(capture)
