import json
from pathlib import Path

import pytest

from validator.validator import CandidateValidator


def test_validator_accepts_valid_candidate(tmp_path: Path) -> None:
    schema_dir = tmp_path / "schema"
    schema_dir.mkdir()

    schema_file = schema_dir / "candidate_schema.json"

    schema = {
        "type": "object",
        "required": [
            "full_name",
            "emails",
            "phones",
            "skills",
            "education",
            "experience",
            "confidence",
            "overall_confidence",
            "provenance",
        ],
        "properties": {
            "full_name": {"type": ["string", "null"]},
            "emails": {"type": "array"},
            "phones": {"type": "array"},
            "skills": {"type": "array"},
            "education": {"type": "array"},
            "experience": {"type": "array"},
            "confidence": {"type": "object"},
            "overall_confidence": {"type": "number"},
            "provenance": {"type": "array"},
        },
    }

    schema_file.write_text(
        json.dumps(schema),
        encoding="utf-8",
    )

    validator = CandidateValidator(str(schema_file))

    candidate = {
        "full_name": "John Doe",
        "emails": ["john@example.com"],
        "phones": ["+919876543210"],
        "skills": ["Python"],
        "education": ["B.Tech"],
        "experience": ["Software Engineer"],
        "confidence": {"full_name": 0.95},
        "overall_confidence": 0.95,
        "provenance": [],
    }

    validator.validate(candidate)


def test_validator_rejects_invalid_candidate(tmp_path: Path) -> None:
    schema_dir = tmp_path / "schema"
    schema_dir.mkdir()

    schema_file = schema_dir / "candidate_schema.json"

    schema = {
        "type": "object",
        "required": ["full_name"],
        "properties": {
            "full_name": {
                "type": "string",
            }
        },
    }

    schema_file.write_text(
        json.dumps(schema),
        encoding="utf-8",
    )

    validator = CandidateValidator(str(schema_file))

    with pytest.raises(ValueError):
        validator.validate({})