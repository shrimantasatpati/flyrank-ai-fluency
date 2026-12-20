"""Safe local JSON storage helper for all 3 personal agents.

Runtime state lives under `agents/data/` (gitignored). When a file does not yet
exist, clean public-safe seed data is copied from `agents/fixtures/` so every
demo and CLI command works out of the box without leaking private state.
"""

from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

PKG_DIR = Path(__file__).resolve().parent
DATA_DIR = PKG_DIR / "data"
FIXTURES_DIR = PKG_DIR / "fixtures"


def resolve_data_path(filename: str, base_dir: Path | None = None) -> Path:
    target_dir = base_dir if base_dir is not None else DATA_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / filename


def load_json(filename: str, default: Any, base_dir: Path | None = None, seed: bool = True) -> Any:
    path = resolve_data_path(filename, base_dir)
    if not path.exists():
        fixture = FIXTURES_DIR / filename
        if seed and fixture.exists():
            data = json.loads(fixture.read_text(encoding="utf-8"))
            save_json(filename, data, base_dir)
            return data
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def save_json(filename: str, data: Any, base_dir: Path | None = None) -> Path:
    path = resolve_data_path(filename, base_dir)
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", suffix=".json", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            try:
                os.remove(tmp_name)
            except OSError:
                pass
    return path
