from __future__ import annotations

import re
from typing import Optional


class PhoneNormalizer:
    """
    Normalize phone numbers to E.164 format.

    Assumptions:
    - Indian numbers default to country code +91 when no country code exists.
    - Existing international numbers beginning with '+' are preserved.
    """

    DEFAULT_COUNTRY_CODE = "+91"

    def normalize(self, phone: str) -> Optional[str]:
        if not phone:
            return None

        value = phone.strip()

        # Keep only digits and leading +
        if value.startswith("+"):
            digits = "+" + re.sub(r"\D", "", value[1:])
        else:
            digits = re.sub(r"\D", "", value)

        if not digits:
            return None

        # Already E.164-like
        if digits.startswith("+"):
            if 8 <= len(digits[1:]) <= 15:
                return digits
            return None

        # Indian mobile number
        if len(digits) == 10:
            return f"{self.DEFAULT_COUNTRY_CODE}{digits}"

        # Indian number with leading 0
        if len(digits) == 11 and digits.startswith("0"):
            return f"{self.DEFAULT_COUNTRY_CODE}{digits[1:]}"

        # Indian number with country code but missing +
        if len(digits) == 12 and digits.startswith("91"):
            return f"+{digits}"

        # Generic international length
        if 8 <= len(digits) <= 15:
            return f"+{digits}"

        return None