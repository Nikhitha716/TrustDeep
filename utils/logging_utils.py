from __future__ import annotations

from pathlib import Path
from typing import Optional

from loguru import logger


def configure_logging(log_dir: Optional[str] = None, level: str = "INFO") -> None:
    """Configure project-wide Loguru logging.

    Args:
        log_dir: Optional directory for log files. Defaults to outputs/logs.
        level: Logging level to use.
    """
    log_directory = Path(log_dir or "outputs/logs")
    log_directory.mkdir(parents=True, exist_ok=True)

    logger.remove()
    logger.add(log_directory / "trustdeep.log", rotation="10 MB", retention="7 days")
    logger.add(lambda message: None, level=level)


__all__ = ["configure_logging"]
