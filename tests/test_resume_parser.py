from pathlib import Path

import pytest
from pypdf import PdfWriter

from parsers.resume_parser import ResumeParser


def create_pdf(path: Path, text: str) -> None:
    """
    Creates a blank PDF for parser existence testing.
    Note: pypdf cannot easily write text content without additional libraries.
    """
    writer = PdfWriter()
    writer.add_blank_page(width=612, height=792)

    with path.open("wb") as f:
        writer.write(f)


def test_resume_file_not_found() -> None:
    parser = ResumeParser()

    with pytest.raises(FileNotFoundError):
        parser.parse("missing_resume.pdf")


def test_resume_parser_returns_expected_keys(tmp_path: Path) -> None:
    pdf_path = tmp_path / "resume.pdf"
    create_pdf(pdf_path, "Dummy Resume")

    parser = ResumeParser()
    candidate = parser.parse(str(pdf_path))

    expected_keys = {
        "full_name",
        "emails",
        "phones",
        "skills",
        "education",
        "experience",
        "_metadata",
    }

    assert expected_keys.issubset(candidate.keys())
    assert candidate["_metadata"]["source"] == "resume_pdf"
    assert candidate["_metadata"]["method"] == "regex_pdf_parser"