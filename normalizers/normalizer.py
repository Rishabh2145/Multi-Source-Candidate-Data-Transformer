from __future__ import annotations

from copy import deepcopy
from typing import Any

from .date import DateNormalizer
from .phone import PhoneNormalizer
from .skills import SkillNormalizer


class CandidateNormalizer:
    """
    Applies all normalization steps to candidate data.
    """

    def __init__(self) -> None:
        self.phone_normalizer = PhoneNormalizer()
        self.date_normalizer = DateNormalizer()
        self.skill_normalizer = SkillNormalizer()

    def normalize(self, candidate: dict[str, Any]) -> dict[str, Any]:
        data = deepcopy(candidate)

        # Normalize phones
        phones = []
        for phone in data.get("phones", []):
            normalized = self.phone_normalizer.normalize(phone)
            if normalized and normalized not in phones:
                phones.append(normalized)
        data["phones"] = phones

        # Normalize skills
        data["skills"] = self.skill_normalizer.normalize(
            data.get("skills", [])
        )

        # Normalize education dates
        education = []
        for item in data.get("education", []):
            education.append(
                self.date_normalizer.normalize_text(item)
            )
        data["education"] = education

        # Normalize experience dates
        experience = []
        for item in data.get("experience", []):
            experience.append(
                self.date_normalizer.normalize_text(item)
            )
        data["experience"] = experience

        # Remove duplicate emails while preserving order
        emails = []
        for email in data.get("emails", []):
            email = email.strip().lower()
            if email and email not in emails:
                emails.append(email)
        data["emails"] = emails

        # Normalize full name
        if data.get("full_name"):
            data["full_name"] = " ".join(
                word.capitalize()
                for word in data["full_name"].split()
            )

        return data