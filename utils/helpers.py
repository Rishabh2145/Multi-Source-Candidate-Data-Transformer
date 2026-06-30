from __future__ import annotations

import re
from typing import Any, Iterable


def unique_preserve_order(values: Iterable[Any]) -> list[Any]:
    """
    Remove duplicates while preserving insertion order.
    """
    seen: set[Any] = set()
    result: list[Any] = []

    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)

    return result


def clean_string(value: str | None) -> str | None:
    """
    Trim whitespace and collapse multiple spaces.
    """
    if value is None:
        return None

    cleaned = re.sub(r"\s+", " ", value).strip()
    return cleaned or None


def is_empty(value: Any) -> bool:
    """
    Return True if a value should be considered empty.
    """
    if value is None:
        return True

    if isinstance(value, str):
        return value.strip() == ""

    if isinstance(value, (list, tuple, set, dict)):
        return len(value) == 0

    return False


def average(values: Iterable[float]) -> float:
    """
    Compute the arithmetic mean of numeric values.
    """
    values = list(values)

    if not values:
        return 0.0

    return sum(values) / len(values)