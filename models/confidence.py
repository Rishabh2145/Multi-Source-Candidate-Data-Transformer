from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass(slots=True)
class Confidence:
    full_name: float = 0.0
    emails: float = 0.0
    phones: float = 0.0
    skills: float = 0.0
    education: float = 0.0
    experience: float = 0.0
    overall_confidence: float = 0.0

    def to_dict(self) -> dict[str, float]:
        return asdict(self)