from __future__ import annotations

from copy import deepcopy
from typing import Any


class Projector:
    """
    Applies configurable projection rules to the merged candidate output.

    Supported configuration:
    - select_fields
    - rename_fields
    - include_confidence
    - include_provenance
    - missing_policy (null | omit | error)
    """

    def __init__(self, config: dict[str, Any]) -> None:
        self.select_fields: list[str] = config["select_fields"]
        self.rename_fields: dict[str, str] = config["rename_fields"]
        self.include_confidence: bool = config["include_confidence"]
        self.include_provenance: bool = config["include_provenance"]
        self.missing_policy: str = config["missing_policy"]

    def project(self, candidate: dict[str, Any]) -> dict[str, Any]:
        candidate = deepcopy(candidate)

        output: dict[str, Any] = {}

        for field in self.select_fields:

            if field not in candidate:

                if self.missing_policy == "omit":
                    continue

                if self.missing_policy == "null":
                    value = None

                elif self.missing_policy == "error":
                    raise KeyError(f"Missing field '{field}'")

                else:
                    value = None

            else:
                value = candidate[field]

            output[self.rename_fields.get(field, field)] = value

        if self.include_confidence:
            output["confidence"] = candidate.get("confidence")
            output["overall_confidence"] = candidate.get(
                "overall_confidence"
            )

        if self.include_provenance:
            output["provenance"] = candidate.get("provenance")

        return output