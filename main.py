import argparse
import json
from pathlib import Path

from merger.merge import CandidateMerger
from normalizers.normalizer import CandidateNormalizer
from parsers.csv_parser import CSVParser
from parsers.resume_parser import ResumeParser
from utils.config import ConfigLoader
from utils.projection import Projector
from validator.validator import CandidateValidator


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Multi-Source Candidate Data Transformer"
    )

    parser.add_argument(
        "--csv",
        required=True,
        help="Path to recruiter CSV",
    )

    parser.add_argument(
        "--resume",
        required=True,
        help="Path to resume PDF",
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Path to configuration JSON",
    )

    parser.add_argument(
        "--output",
        default="output/candidate.json",
        help="Output JSON path",
    )

    return parser.parse_args()


def main() -> None:
    args = parse_args()

    csv_parser = CSVParser()
    resume_parser = ResumeParser()

    recruiter_data = csv_parser.parse(args.csv)
    resume_data = resume_parser.parse(args.resume)

    normalizer = CandidateNormalizer()

    recruiter_data = normalizer.normalize(recruiter_data)
    resume_data = normalizer.normalize(resume_data)

    merger = CandidateMerger()

    candidate = merger.merge(
        recruiter_data,
        resume_data,
    )

    validator = CandidateValidator()
    validator.validate(candidate)

    config = ConfigLoader.load(args.config)

    projector = Projector(config)
    output = projector.project(candidate)

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:
        json.dump(
            output,
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(f"Output written to {output_path}")


if __name__ == "__main__":
    main()