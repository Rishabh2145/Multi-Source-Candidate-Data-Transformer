from utils.projection import Projector


def test_projection_with_rename() -> None:
    candidate = {
        "full_name": "John Doe",
        "emails": ["john@example.com"],
        "phones": ["+919876543210"],
        "skills": ["Python"],
        "education": ["B.Tech"],
        "experience": ["Software Engineer"],
        "confidence": {
            "full_name": 0.95,
        },
        "overall_confidence": 0.95,
        "provenance": [
            {
                "field": "full_name",
                "source": "recruiter_csv",
                "method": "structured_parser",
            }
        ],
    }

    config = {
        "select_fields": [
            "full_name",
            "emails",
        ],
        "rename_fields": {
            "full_name": "name",
        },
        "include_confidence": True,
        "include_provenance": True,
        "missing_policy": "null",
    }

    projector = Projector(config)
    result = projector.project(candidate)

    assert "name" in result
    assert result["name"] == "John Doe"

    assert "full_name" not in result

    assert "confidence" in result
    assert "overall_confidence" in result
    assert "provenance" in result


def test_projection_omit_policy() -> None:
    candidate = {
        "full_name": "John Doe",
    }

    config = {
        "select_fields": [
            "full_name",
            "skills",
        ],
        "rename_fields": {},
        "include_confidence": False,
        "include_provenance": False,
        "missing_policy": "omit",
    }

    projector = Projector(config)
    result = projector.project(candidate)

    assert result == {
        "full_name": "John Doe",
    }


def test_projection_null_policy() -> None:
    candidate = {
        "full_name": "John Doe",
    }

    config = {
        "select_fields": [
            "full_name",
            "skills",
        ],
        "rename_fields": {},
        "include_confidence": False,
        "include_provenance": False,
        "missing_policy": "null",
    }

    projector = Projector(config)
    result = projector.project(candidate)

    assert result["skills"] is None