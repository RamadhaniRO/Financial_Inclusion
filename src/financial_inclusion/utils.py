"""Project utility functions.

Helpers for file system operations and JSON-safe serialization used across
the pipeline. Keep helpers small and well-documented for easy testing.
"""
from pathlib import Path
import json
from typing import Any

from .config import BASE_DIR


def ensure_directory(path: Path) -> None:
    """Create directory if it does not exist.

    Args:
        path: Directory path to create.
    """
    Path(path).mkdir(parents=True, exist_ok=True)


def _convert_numpy(obj: Any) -> Any:
    """Convert numpy types to native Python types for JSON serialization.

    This function is intentionally small to avoid pulling numpy as a hard
    dependency in utility code. If numpy objects are encountered, convert
    using their item() method.
    """
    try:
        # numpy scalar types have item()
        return obj.item()
    except Exception:
        return obj


def save_metadata(obj: Any, path: Path) -> None:
    """Save metadata as JSON, converting numpy types when needed.

    Args:
        obj: JSON-serializable object (may contain numpy scalars)
        path: File path to write JSON to
    """
    ensure_directory(Path(path).parent)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(obj, fh, default=_convert_numpy, indent=2)


def load_metadata(path: Path) -> Any:
    """Load metadata JSON from disk.

    Args:
        path: Path to JSON file

    Returns:
        Parsed JSON object
    """
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


__all__ = ["ensure_directory", "save_metadata", "load_metadata"]
