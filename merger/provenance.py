from __future__ import annotations

from typing import Any


class ProvenanceTracker:
    """
    Tracks the origin and extraction method for every candidate field.
    """

    DERIVED_FIELDS = {"confidence", "overall_confidence", "_metadata"}

    def build(
        self,
        candidate: dict[str, Any],
        field_sources: dict[str, str | list[str] | set[str] | tuple[str, ...]],
        methods: dict[str, dict[str, str] | str],
    ) -> list[dict[str, Any]]:
        provenance: list[dict[str, Any]] = []

        for field, value in candidate.items():
            if field in self.DERIVED_FIELDS:
                continue

            if field.startswith("_"):
                continue

            if value is None:
                continue

            if isinstance(value, list) and not value:
                continue

            sources = field_sources.get(field, [])
            if isinstance(sources, str):
                sources = [sources]

            methods_for_field = methods.get(field, {})

            for source in sources:
                method = "unknown"

                if isinstance(methods_for_field, dict):
                    method = methods_for_field.get(source, "unknown")
                elif isinstance(methods_for_field, str):
                    method = methods_for_field

                provenance.append(
                    {
                        "field": field,
                        "source": source,
                        "method": method,
                    }
                )

        return provenance