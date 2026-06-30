from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from pypdf import PdfReader

from .parser_interface import BaseParser


class ResumeParser(BaseParser):
    EMAIL_PATTERN = re.compile(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )

    PHONE_PATTERN = re.compile(
        r"(?:\+?\d[\d\-\s().]{8,}\d)"
    )

    SKILL_SET = {
        "python",
        "java",
        "c++",
        "c",
        "javascript",
        "typescript",
        "react",
        "node.js",
        "node",
        "express",
        "django",
        "flask",
        "fastapi",
        "spring",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",
        "redis",
        "docker",
        "kubernetes",
        "aws",
        "azure",
        "gcp",
        "git",
        "html",
        "css",
        "bootstrap",
        "tailwind",
        "pandas",
        "numpy",
        "tensorflow",
        "pytorch",
        "machine learning",
        "deep learning",
    }

    EDUCATION_KEYWORDS = (
        "b.tech",
        "btech",
        "b.e",
        "be",
        "m.tech",
        "mtech",
        "m.e",
        "msc",
        "m.sc",
        "b.sc",
        "bsc",
        "phd",
        "doctorate",
        "bachelor",
        "master",
        "university",
        "college",
    )

    EXPERIENCE_KEYWORDS = (
        "intern",
        "engineer",
        "developer",
        "analyst",
        "consultant",
        "manager",
        "lead",
        "software",
        "worked",
        "experience",
    )

    SECTION_HEADERS = (
        "experience",
        "work experience",
        "professional experience",
        "employment history",
        "career history",
        "employment",
        "professional summary",
    )

    SECTION_BREAK_HEADERS = (
        "education",
        "skills",
        "projects",
        "certifications",
        "awards",
        "honors",
        "publications",
        "summary",
        "objective",
        "profile",
        "contact",
        "languages",
        "interests",
    )

    DATE_PATTERN = re.compile(
        r"\b(?:\d{4}(?:[-/]\d{2})?|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*\d{4})\b",
        re.IGNORECASE,
    )

    def parse(self, file_path: str) -> dict[str, Any]:
        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"Resume not found: {file_path}")

        text = self._extract_text(path)

        lines = [
            line.strip()
            for line in text.splitlines()
            if line.strip()
        ]

        return {
            "full_name": self._extract_name(lines),
            "emails": self._extract_emails(text),
            "phones": self._extract_phones(text),
            "skills": self._extract_skills(text),
            "education": self._extract_education(lines),
            "experience": self._extract_experience(lines),
            "_metadata": {
                "source": "resume_pdf",
                "method": "regex_pdf_parser",
            },
        }

    def _extract_text(self, path: Path) -> str:
        reader = PdfReader(str(path))
        pages = []

        for page in reader.pages:
            pages.append(page.extract_text() or "")

        return "\n".join(pages)

    def _extract_name(self, lines: list[str]) -> str | None:
        for line in lines[:10]:
            if (
                len(line.split()) >= 2
                and len(line) <= 60
                and "@" not in line
                and not any(ch.isdigit() for ch in line)
            ):
                return line.strip()

        return None

    def _extract_emails(self, text: str) -> list[str]:
        return sorted(set(self.EMAIL_PATTERN.findall(text)))

    def _extract_phones(self, text: str) -> list[str]:
        phones = []

        for phone in self.PHONE_PATTERN.findall(text):
            cleaned = phone.strip()

            if cleaned not in phones:
                phones.append(cleaned)

        return phones

    def _extract_skills(self, text: str) -> list[str]:
        lower = text.lower()
        skills = []

        for skill in sorted(self.SKILL_SET):
            if skill in lower:
                skills.append(skill)

        return skills

    def _extract_education(self, lines: list[str]) -> list[str]:
        education = []

        for line in lines:
            lower = line.lower()

            if any(keyword in lower for keyword in self.EDUCATION_KEYWORDS):
                if line not in education:
                    education.append(line)

        return education

    def _extract_experience(self, lines: list[str]) -> list[str]:
        experience = []

        for line in lines:
            lower = line.lower()

            if any(keyword in lower for keyword in self.EXPERIENCE_KEYWORDS):
                if line not in experience:
                    experience.append(line)

        return experience