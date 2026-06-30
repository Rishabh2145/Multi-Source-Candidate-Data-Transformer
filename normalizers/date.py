from __future__ import annotations

import re
from datetime import datetime
from typing import Optional


class DateNormalizer:
    """
    Normalize date strings to YYYY-MM format.
    """

    _FORMATS = (
        "%Y-%m",
        "%Y/%m",
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%m-%Y",
        "%m/%Y",
        "%b %Y",
        "%B %Y",
        "%Y",
    )

    _MONTH_MAP = {
        "jan": "Jan",
        "feb": "Feb",
        "mar": "Mar",
        "apr": "Apr",
        "may": "May",
        "jun": "Jun",
        "jul": "Jul",
        "aug": "Aug",
        "sep": "Sep",
        "sept": "Sep",
        "oct": "Oct",
        "nov": "Nov",
        "dec": "Dec",
    }

    def normalize(self, value: str) -> Optional[str]:
        if not value:
            return None

        text = value.strip()

        if not text:
            return None

        text = self._normalize_month_name(text)

        for fmt in self._FORMATS:
            try:
                dt = datetime.strptime(text, fmt)

                if fmt == "%Y":
                    return dt.strftime("%Y-01")

                return dt.strftime("%Y-%m")
            except ValueError:
                continue

        match = re.search(r"(19|20)\d{2}", text)
        if match:
            return f"{match.group()}-01"

        return None

    def normalize_text(self, text: str) -> str:
        """
        Replace all recognizable dates inside free text with YYYY-MM.
        """

        if not text:
            return text

        patterns = [
            r"\b\d{4}-\d{2}-\d{2}\b",
            r"\b\d{2}/\d{2}/\d{4}\b",
            r"\b\d{2}-\d{2}-\d{4}\b",
            r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\s+\d{4}\b",
            r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{4}\b",
            r"\b\d{4}-\d{2}\b",
            r"\b\d{4}/\d{2}\b",
        ]

        result = text

        for pattern in patterns:
            for match in re.findall(pattern, result, flags=re.IGNORECASE):
                normalized = self.normalize(match)
                if normalized:
                    result = result.replace(match, normalized)

        return result

    def _normalize_month_name(self, text: str) -> str:
        words = text.split()

        normalized = []

        for word in words:
            key = word.lower()

            if key in self._MONTH_MAP:
                normalized.append(self._MONTH_MAP[key])
            else:
                normalized.append(word)

        return " ".join(normalized)