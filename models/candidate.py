from __future__ import annotations

from dataclasses import dataclass, field

from .confidence import Confidence
from .provenance import Provenance


@dataclass(slots=True)
class Candidate:
    full_name: str | None = None
    emails: list[str] = field(default_factory=list)
    phones: list[str] = field(default_factory=list)
    skills: list[str] = field(default_factory=list)
    education: list[str] = field(default_factory=list)
    experience: list[str] = field(default_factory=list)
    confidence: Confidence = field(default_factory=Confidence)
    overall_confidence: float = 0.0
    provenance: list[Provenance] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "full_name": self.full_name,
            "emails": self.emails,
            "phones": self.phones,
            "skills": self.skills,
            "education": self.education,
            "experience": self.experience,
            "confidence": self.confidence.to_dict(),
            "overall_confidence": self.overall_confidence,
            "provenance": [item.to_dict() for item in self.provenance],
        }