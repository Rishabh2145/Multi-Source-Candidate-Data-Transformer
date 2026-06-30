from __future__ import annotations

import csv
from pathlib import Path
from typing import Any, Dict, List

from .parser_interface import BaseParser


class CSVParser(BaseParser):
    """
    Parses recruiter CSV data into a standardized candidate dictionary.
    """

    _LIST_FIELDS = {"skills", "education", "experience", "emails", "phones"}

    def parse(self, file_path: str) -> Dict[str, Any]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"CSV file not found: {file_path}")

        with path.open("r", encoding="utf-8-sig", newline="") as csv_file:
            reader = csv.DictReader(csv_file)
            rows = list(reader)

        if not rows:
            raise ValueError("Recruiter CSV is empty.")

        row = rows[0]

        candidate: Dict[str, Any] = {
            "full_name": self._clean(row.get("full_name")),
            "emails": self._parse_list(
                row.get("emails") or row.get("email")
            ),
            "phones": self._parse_list(
                row.get("phones") or row.get("phone")
            ),
            "skills": self._parse_list(row.get("skills")),
            "education": self._parse_list(row.get("education")),
            "experience": self._parse_list(row.get("experience")),
            "_metadata": {
                "source": "recruiter_csv",
                "method": "structured_parser",
            },
        }

        return candidate

    @staticmethod
    def _clean(value: Any) -> str | None:
        if value is None:
            return None

        value = str(value).strip()

        if not value:
            return None

        return value

    @staticmethod
    def _parse_list(value: Any) -> List[str]:
        if value is None:
            return []

        if isinstance(value, list):
            return [str(v).strip() for v in value if str(v).strip()]

        text = str(value).strip()

        if not text:
            return []

        separators = [";", "|", ","]

        values = [text]

        for separator in separators:
            temp: List[str] = []

            for item in values:
                temp.extend(item.split(separator))

            values = temp

        return list(
            dict.fromkeys(
                item.strip()
                for item in values
                if item.strip()
            )
        )