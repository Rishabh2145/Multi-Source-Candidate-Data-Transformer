from __future__ import annotations

from typing import Any


class ConfidenceCalculator:
    """
    Calculates confidence scores for candidate fields and overall confidence.
    """

    SOURCE_WEIGHTS = {
        "recruiter_csv": 0.95,
        "resume_pdf": 0.85,
    }

    DEFAULT_WEIGHT = 0.50

    def field_confidence(
        self,
        value: Any,
        source: str | list[str] | set[str] | tuple[str, ...],
    ) -> float:
        """
        Calculate confidence for a single field.
        """

        if value is None:
            return 0.0

        if isinstance(value, str) and not value.strip():
            return 0.0

        if isinstance(value, list) and len(value) == 0:
            return 0.0

        if isinstance(source, (list, set, tuple)):
            weights = [
                self.SOURCE_WEIGHTS.get(item, self.DEFAULT_WEIGHT)
                for item in source
            ]

            if not weights:
                return 0.0

            return round(max(weights), 2)

        return round(
            self.SOURCE_WEIGHTS.get(
                source,
                self.DEFAULT_WEIGHT,
            ),
            2,
        )

    def calculate(
        self,
        candidate: dict[str, Any],
        field_sources: dict[str, str | list[str] | set[str] | tuple[str, ...]],
    ) -> dict[str, float]:
        """
        Calculate confidence for every field and overall confidence.
        """

        confidence: dict[str, float] = {}

        total = 0.0
        count = 0

        for field, source in field_sources.items():
            score = self.field_confidence(
                candidate.get(field),
                source,
            )

            confidence[field] = score

            if score > 0:
                total += score
                count += 1

        confidence["overall_confidence"] = (
            round(total / count, 2)
            if count
            else 0.0
        )

        return confidence