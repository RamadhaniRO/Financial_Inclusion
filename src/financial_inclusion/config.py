"""Project configuration constants.

Minimal, importable configuration used across modules. Keep this file simple
and deterministic so it can be safely imported by tests.
"""
from pathlib import Path
from typing import Dict

# Reproducibility
RANDOM_STATE: int = 42

# Cross-validated folds
N_FOLDS: int = 5

# Project directories (relative to repo root)
BASE_DIR: Path = Path(__file__).resolve().parents[2]
DATA_DIR: Path = BASE_DIR / "Files" / "Data"
ARTIFACTS_DIR: Path = BASE_DIR / "Files" / "artifacts"
EXPERIMENTS_DIR: Path = BASE_DIR / "Files" / "experiments"
LOGS_DIR: Path = BASE_DIR / "Files" / "logs"
SUBMISSIONS_DIR: Path = BASE_DIR / "Files" / "submissions"

DATA_PATHS: Dict[str, Path] = {
    "train": DATA_DIR / "Train.csv",
    "test": DATA_DIR / "Test.csv",
    "sample_submission": DATA_DIR / "SampleSubmission.csv",
    "variable_definitions": DATA_DIR / "VariableDefinitions.csv",
}

MODEL_PATHS: Dict[str, Path] = {
    "artifacts": ARTIFACTS_DIR,
    "experiments": EXPERIMENTS_DIR,
    "logs": LOGS_DIR,
    "submissions": SUBMISSIONS_DIR,
}

__all__ = [
    "RANDOM_STATE",
    "N_FOLDS",
    "BASE_DIR",
    "DATA_DIR",
    "ARTIFACTS_DIR",
    "EXPERIMENTS_DIR",
    "LOGS_DIR",
    "SUBMISSIONS_DIR",
    "DATA_PATHS",
    "MODEL_PATHS",
]
