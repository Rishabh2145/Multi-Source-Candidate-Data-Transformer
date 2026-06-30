from __future__ import annotations

from copy import deepcopy
from typing import Any

from .confidence import ConfidenceCalculator
from .provenance import ProvenanceTracker


class CandidateMerger:
    """
    Merges recruiter CSV data and resume data into a single candidate record.
    Preference:
        1. Recruiter CSV (structured)
        2. Resume PDF
    """

    LIST_FIELDS = (
        "emails",
        "phones",
        "skills",
        "education",
        "experience",
    )

    SCALAR_FIELDS = (
        "full_name",
    )

    def __init__(self) -> None:
        self.confidence_calculator = ConfidenceCalculator()
        self.provenance_tracker = ProvenanceTracker()

    def merge(
        self,
        recruiter: dict[str, Any],
        resume: dict[str, Any],
    ) -> dict[str, Any]:

        merged: dict[str, Any] = {}

        field_sources: dict[str, set[str]] = {}
        methods: dict[str, dict[str, str]] = {}

        recruiter_meta = recruiter.get("_metadata", {})
        resume_meta = resume.get("_metadata", {})

        recruiter_source = recruiter_meta.get("source", "recruiter_csv")
        recruiter_method = recruiter_meta.get("method", "structured_parser")

        resume_source = resume_meta.get("source", "resume_pdf")
        resume_method = resume_meta.get("method", "regex_pdf_parser")

        # Merge scalar fields
        for field in self.SCALAR_FIELDS:
            if recruiter.get(field):
                merged[field] = recruiter[field]
                field_sources[field] = {recruiter_source}
                methods[field] = {recruiter_source: recruiter_method}
            elif resume.get(field):
                merged[field] = resume[field]
                field_sources[field] = {resume_source}
                methods[field] = {resume_source: resume_method}
            else:
                merged[field] = None
                field_sources[field] = set()
                methods[field] = {}

        # Merge list fields
        for field in self.LIST_FIELDS:
            values = []
            sources: set[str] = set()
            method_map: dict[str, str] = {}

            for item in recruiter.get(field, []):
                if item not in values:
                    values.append(item)

            if recruiter.get(field):
                sources.add(recruiter_source)
                method_map[recruiter_source] = recruiter_method

            for item in resume.get(field, []):
                if item not in values:
                    values.append(item)

            if resume.get(field):
                sources.add(resume_source)
                method_map[resume_source] = resume_method

            merged[field] = values
            field_sources[field] = sources
            methods[field] = method_map

        merged["confidence"] = self.confidence_calculator.calculate(
            merged,
            field_sources,
        )

        merged["overall_confidence"] = merged["confidence"][
            "overall_confidence"
        ]

        merged["provenance"] = self.provenance_tracker.build(
            merged,
            field_sources,
            methods,
        )

        return deepcopy(merged)