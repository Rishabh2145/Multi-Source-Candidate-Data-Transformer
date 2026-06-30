from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def read_json(file_path: str | Path) -> dict[str, Any]:
    """
    Read a JSON file and return its contents.
    """
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"JSON file not found: {path}")

    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def write_json(
    data: dict[str, Any],
    file_path: str | Path,
    indent: int = 4,
) -> None:
    """
    Write a dictionary to a JSON file.
    """
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=indent,
            ensure_ascii=False,
        )