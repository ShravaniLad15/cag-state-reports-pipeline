# CAG State Reports

Simple Python project for building state report workbooks from extracted report data.

## What it does

The project reads report data from `data/extracted/state_reports.json` and generates workbook output for the states listed in `src/main.py`.

## Project Layout

- `main.py` - top-level launcher
- `src/main.py` - main application entry point
- `src/excel/` - workbook generation logic
- `data/extracted/` - input JSON and extracted text files
- `data/output/` - generated output files

## Setup

1. Create and activate a virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

Run the project from the repository root:

```bash
python main.py
```

## Notes

- The current entry point processes the states listed in `src/main.py`.
- If `data/extracted/state_reports.json` is missing a listed state, the app will report it and continue.