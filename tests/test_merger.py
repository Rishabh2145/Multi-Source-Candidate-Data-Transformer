from merger.merge import CandidateMerger


def test_candidate_merger() -> None:
    recruiter = {
        "full_name": "John Doe",
        "emails": ["john@example.com"],
        "phones": ["+919876543210"],
        "skills": ["Python"],
        "education": ["B.Tech"],
        "experience": ["Software Engineer"],
        "_metadata": {
            "source": "recruiter_csv",
            "method": "structured_parser",
        },
    }

    resume = {
        "full_name": "John A. Doe",
        "emails": ["john@example.com", "john.doe@gmail.com"],
        "phones": ["+919876543210"],
        "skills": ["React", "Python"],
        "education": ["B.Tech"],
        "experience": ["Backend Developer"],
        "_metadata": {
            "source": "resume_pdf",
            "method": "regex_pdf_parser",
        },
    }

    merger = CandidateMerger()
    result = merger.merge(recruiter, resume)

    assert result["full_name"] == "John Doe"
    assert result["emails"] == [
        "john@example.com",
        "john.doe@gmail.com",
    ]
    assert result["phones"] == ["+919876543210"]
    assert result["skills"] == ["Python", "React"]
    assert result["education"] == ["B.Tech"]
    assert result["experience"] == [
        "Software Engineer",
        "Backend Developer",
    ]

    assert "confidence" in result
    assert "overall_confidence" in result
    assert "provenance" in result

    assert result["overall_confidence"] > 0
    assert len(result["provenance"]) > 0