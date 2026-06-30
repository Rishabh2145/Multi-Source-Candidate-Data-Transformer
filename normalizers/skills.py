from __future__ import annotations

from typing import Dict, List


class SkillNormalizer:
    """
    Normalizes skill names to canonical representations.
    """

    _CANONICAL_MAP: Dict[str, str] = {
        "py": "Python",
        "python": "Python",
        "python3": "Python",
        "core python": "Python",

        "cpp": "C++",
        "c++": "C++",

        "js": "JavaScript",
        "javascript": "JavaScript",
        "ecmascript": "JavaScript",

        "ts": "TypeScript",
        "typescript": "TypeScript",

        "node": "Node.js",
        "nodejs": "Node.js",
        "node.js": "Node.js",

        "react": "React",
        "reactjs": "React",
        "react.js": "React",

        "express": "Express",
        "expressjs": "Express",
        "express.js": "Express",

        "html": "HTML",
        "html5": "HTML",

        "css": "CSS",
        "css3": "CSS",

        "sql": "SQL",
        "mysql": "MySQL",
        "postgres": "PostgreSQL",
        "postgresql": "PostgreSQL",
        "mongodb": "MongoDB",
        "mongo": "MongoDB",

        "git": "Git",
        "github": "Git",

        "docker": "Docker",
        "k8s": "Kubernetes",
        "kubernetes": "Kubernetes",

        "aws": "AWS",
        "amazon web services": "AWS",

        "azure": "Azure",
        "gcp": "GCP",
        "google cloud": "GCP",

        "ml": "Machine Learning",
        "machine learning": "Machine Learning",

        "dl": "Deep Learning",
        "deep learning": "Deep Learning",

        "tensorflow": "TensorFlow",
        "pytorch": "PyTorch",

        "pandas": "Pandas",
        "numpy": "NumPy",

        "django": "Django",
        "flask": "Flask",
        "fastapi": "FastAPI",

        "java": "Java",
        "c": "C",
    }

    def normalize(self, skills: List[str]) -> List[str]:
        normalized = []

        for skill in skills:
            if not skill:
                continue

            key = skill.strip().lower()

            canonical = self._CANONICAL_MAP.get(
                key,
                skill.strip().title(),
            )

            if canonical not in normalized:
                normalized.append(canonical)

        return sorted(normalized)