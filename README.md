# Multi-Source Candidate Data Transformer

## Overview

A production-ready Python application that transforms candidate information from multiple sources into a single validated JSON document.

### Input Sources

- Recruiter CSV (structured)
- Resume PDF (unstructured)

### Pipeline

```
Parse
   ↓
Normalize
   ↓
Merge
   ↓
Confidence Scoring
   ↓
Provenance Tracking
   ↓
Config Projection
   ↓
JSON Schema Validation
   ↓
Output JSON
```

## Project Structure

```
candidate-transformer/
│
├── main.py
├── parsers/
├── normalizers/
├── merger/
├── validator/
├── schema/
├── models/
├── utils/
├── input/
├── output/
├── tests/
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv venv
```

Activate it.

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Input Files

### recruiter.csv

Example:

```csv
full_name,email,phone,skills,education,experience
John Doe,john@example.com,+919876543210,"Python,React,SQL","B.Tech CSE","Software Engineer"
```

### resume.pdf

Place the resume PDF inside the `input` directory.

### config.json

Example:

```json
{
    "select_fields": [
        "full_name",
        "emails",
        "phones",
        "skills",
        "education",
        "experience"
    ],
    "rename_fields": {
        "full_name": "name"
    },
    "include_confidence": true,
    "include_provenance": true,
    "missing_policy": "null"
}
```

## Running

```bash
python main.py \
    --csv input/recruiter.csv \
    --resume input/resume.pdf \
    --config input/config.json
```

Output is written to:

```
output/candidate.json
```

## Features

- CSV parsing
- Resume PDF parsing
- Email extraction
- Phone extraction
- Skill extraction
- Education extraction
- Experience extraction
- Phone normalization (E.164)
- Date normalization (YYYY-MM)
- Skill canonicalization
- Duplicate removal
- Confidence scoring
- Provenance tracking
- JSON Schema validation
- Configurable output projection
- Modular architecture
- Type hints
- Unit-test ready

## Configuration Options

| Option | Description |
|--------|-------------|
| select_fields | Fields included in output |
| rename_fields | Rename output fields |
| include_confidence | Include confidence scores |
| include_provenance | Include provenance records |
| missing_policy | `null`, `omit`, or `error` |

## Output Example

```json
{
    "name": "John Doe",
    "emails": [
        "john@example.com"
    ],
    "phones": [
        "+919876543210"
    ],
    "skills": [
        "Python",
        "React",
        "SQL"
    ],
    "confidence": {
        "full_name": 0.95,
        "emails": 0.95,
        "phones": 0.95,
        "skills": 0.90,
        "education": 0.90,
        "experience": 0.90,
        "overall_confidence": 0.93
    },
    "overall_confidence": 0.93,
    "provenance": [
        {
            "field": "skills",
            "source": "resume_pdf",
            "method": "regex_pdf_parser"
        }
    ]
}
```

## Running Tests

```bash
pytest
```

## 📸 Application Screenshots

### 1. Input Sources & Configuration

The **Input Sources & Configuration** page allows users to upload and manage recruiter CSV and resume PDF files while configuring the fields that should appear in the final output JSON. Users can dynamically add, edit, or remove output fields without modifying the application code.

<p align="center">
  <img src="screenshots/inputSection.png" alt="Input Sources & Configuration" width="900"/>
</p>

---

### 2. Dashboard & Output Preview

The **Dashboard** provides an overview of the complete transformation pipeline, including parsing, normalization, merging, confidence calculation, provenance tracking, projection, and validation. After execution, the generated JSON output is displayed in the Output Preview panel along with the pipeline execution status.

<p align="center">
  <img src="screenshots/dashboard.png" alt="Dashboard & Output Preview" width="900"/>
</p>