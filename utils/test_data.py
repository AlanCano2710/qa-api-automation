"""JSON-backed test data utilities.

This keeps request payloads and expected values out of test code.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "test_data"


@lru_cache(maxsize=128)
def load_json(filename: str) -> Any:
    """Load a JSON file from the repository-level `test_data/` folder."""
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Test data file not found: {path}")

    with path.open("r", encoding="utf-8") as f:
        return json.load(f)

