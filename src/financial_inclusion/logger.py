"""Simple logger factory for the project.

Provides get_logger(name) which configures console and file handlers and
returns a module-level logger ready for use by other modules.
"""
import logging
from pathlib import Path
from typing import Optional

from .config import LOGS_DIR


def _ensure_log_dir() -> None:
    Path(LOGS_DIR).mkdir(parents=True, exist_ok=True)


def get_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """Return a configured logger that writes to console and a rotating file.

    Args:
        name: Logger name (usually __name__ from calling module).
        level: Logging level.

    Returns:
        logging.Logger
    """
    _ensure_log_dir()
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(level)

    fmt = logging.Formatter("%(asctime)s %(levelname)s [%(name)s] %(message)s")

    # Console handler
    ch = logging.StreamHandler()
    ch.setLevel(level)
    ch.setFormatter(fmt)
    logger.addHandler(ch)

    # File handler
    fh_path = Path(LOGS_DIR) / "pipeline.log"
    fh = logging.FileHandler(fh_path, mode="a", encoding="utf-8")
    fh.setLevel(level)
    fh.setFormatter(fmt)
    logger.addHandler(fh)

    # Avoid propagation to root logger double-printing
    logger.propagate = False
    return logger


__all__ = ["get_logger"]
