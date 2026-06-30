from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


class CandidateValidator:
    """
    Validates the transformed candidate JSON against the JSON Schema.
    """

    def __init__(
        self,
        schema_path: str = "schema/candidate_schema.json",
    ) -> None:
        self.schema_path = Path(schema_path)

        if not self.schema_path.exists():
            raise FileNotFoundError(
                f"Schema file not found: {self.schema_path}"
            )

        with self.schema_path.open(
            "r",
            encoding="utf-8",
        ) as file:
            self.schema: dict[str, Any] = json.load(file)

        self.validator = Draft202012Validator(self.schema)

    def validate(self, candidate: dict[str, Any]) -> None:
        """
        Raises ValueError if validation fails.
        """

        errors = sorted(
            self.validator.iter_errors(candidate),
            key=lambda error: list(error.path),
        )

        if not errors:
            return

        messages = []

        for error in errors:
            location = ".".join(map(str, error.path))

            if location:
                messages.append(f"{location}: {error.message}")
            else:
                messages.append(error.message)

        raise ValueError(
            "Candidate validation failed:\n"
            + "\n".join(messages)
        )