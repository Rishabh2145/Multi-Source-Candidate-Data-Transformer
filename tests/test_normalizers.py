from normalizers.date import DateNormalizer
from normalizers.phone import PhoneNormalizer
from normalizers.skills import SkillNormalizer


def test_phone_normalizer() -> None:
    normalizer = PhoneNormalizer()

    assert normalizer.normalize("9876543210") == "+919876543210"
    assert normalizer.normalize("+919876543210") == "+919876543210"
    assert normalizer.normalize("0919876543210") is None


def test_skill_normalizer() -> None:
    normalizer = SkillNormalizer()

    skills = normalizer.normalize(
        [
            "python",
            "PYTHON",
            "reactjs",
            "node",
            "docker",
        ]
    )

    assert skills == [
        "Docker",
        "Node.js",
        "Python",
        "React",
    ]


def test_date_normalizer() -> None:
    normalizer = DateNormalizer()

    assert normalizer.normalize("Jan 2024") == "2024-01"
    assert normalizer.normalize("2023-08") == "2023-08"
    assert normalizer.normalize("2025") == "2025-01"


def test_date_normalizer_text() -> None:
    normalizer = DateNormalizer()

    text = "Worked from Jan 2022 to Mar 2023"

    result = normalizer.normalize_text(text)

    assert "2022-01" in result
    assert "2023-03" in result