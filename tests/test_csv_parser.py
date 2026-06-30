from pathlib import Path

from parsers.csv_parser import CSVParser


def test_csv_parser(tmp_path: Path) -> None:
    csv_file = tmp_path / "recruiter.csv"

    csv_file.write_text(
        (
            "full_name,email,phone,skills,education,experience\n"
            'John Doe,john@example.com,+919876543210,"Python,React","B.Tech","Software Engineer"\n'
        ),
        encoding="utf-8",
    )

    parser = CSVParser()
    candidate = parser.parse(str(csv_file))

    assert candidate["full_name"] == "John Doe"
    assert candidate["emails"] == ["john@example.com"]
    assert candidate["phones"] == ["+919876543210"]
    assert candidate["skills"] == ["Python", "React"]
    assert candidate["education"] == ["B.Tech"]
    assert candidate["experience"] == ["Software Engineer"]
    assert candidate["_metadata"]["source"] == "recruiter_csv"