import structlog
from structlog.typing import Processor

_processors: list[Processor] = [
    structlog.processors.TimeStamper(fmt="iso"),
    structlog.processors.add_log_level,
    structlog.dev.ConsoleRenderer(),
]

logger = structlog.wrap_logger(None, processors=_processors)
