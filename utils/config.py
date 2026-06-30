from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class ConfigLoader:
    """
    Loads and validates the projection configuration.
    """

    DEFAULT_CONFIG: dict[str, Any] = {
        "select_fields": [
            "full_name",
            "emails",
            "phones",
            "skills",
            "education",
            "experience",
            "overall_confidence",
            "confidence",
            "provenance",
        ],
        "rename_fields": {},
        "include_confidence": True,
        "include_provenance": True,
        "missing_policy": "null",
    }

    @classmethod
    def load(cls, config_path: str) -> dict[str, Any]:
        path = Path(config_path)

        if not path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {config_path}"
            )

        with path.open("r", encoding="utf-8") as file:
            user_config = json.load(file)

        config = cls.DEFAULT_CONFIG.copy()
        config.update(user_config)

        cls._validate(config)

        return config

    @staticmethod
    def _validate(config: dict[str, Any]) -> None:
        required = {
            "select_fields",
            "rename_fields",
            "include_confidence",
            "include_provenance",
            "missing_policy",
        }

        missing = required - set(config.keys())

        if missing:
            raise ValueError(
                f"Missing configuration keys: {', '.join(sorted(missing))}"
            )

        if config["missing_policy"] not in {
            "null",
            "omit",
            "error",
        }:
            raise ValueError(
                "missing_policy must be one of: "
                "null, omit, error"
            )