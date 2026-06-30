from __future__ import annotations

from dataclasses import dataclass, asdict


@dataclass(slots=True)
class Provenance:
    field: str
    source: str
    method: str

    def to_dict(self) -> dict[str, str]:
        return asdict(self)