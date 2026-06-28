import json
import shutil
import os
from pathlib import Path

from src.scraper.download_pdf import download_pdf
from src.parser.metric_extractor import extract_metrics
from src.excel.excel_writer import write_metrics
from src.utils.date_utils import get_month, get_fy


VALID_SHEETS = {
    "FY 21-22",
    "FY 22-23",
    "FY 23-24",
    "FY 24-25",
    "FY 25-26"
}


ROOT_DIR = Path(__file__).resolve().parents[2]


def build_state_workbook(state_name):

    template = ROOT_DIR / "template" / "Template State Data.xlsx"

    output_dir = ROOT_DIR / "data" / "output"
    pdf_dir = ROOT_DIR / "data" / "pdfs"

    os.makedirs(output_dir, exist_ok=True)
    os.makedirs(pdf_dir, exist_ok=True)

    output_file = output_dir / f"{state_name}.xlsx"

    # Always start fresh
    shutil.copy(template, output_file)

    with open(
        ROOT_DIR / "data" / "extracted" / "state_reports.json",
        "r",
        encoding="utf-8"
    ) as f:
        all_reports = json.load(f)

    reports = all_reports[state_name]

    print(f"\nFound {len(reports)} reports")

    for report in reports:

        label = report["label"]
        url = report["url"]

        try:
            month = get_month(label)
            fy = get_fy(label)

        except ValueError:
            print(f"Skipping non-report label: {label}")
            continue

        # Skip FY 26-27 because template doesn't have it
        if fy not in VALID_SHEETS:
            print(f"Skipping {label} -> {fy}")
            continue

        print(f"\nProcessing {label}")

        safe_label = (
          label.replace(",", "")
              .replace("(", "_")
              .replace(")", "")
              .replace("/", "_")
              .replace(" ", "_")
      )

        pdf_path = pdf_dir / f"{safe_label}.pdf"

        try:

            download_pdf(
                url,
                pdf_path
            )

            metrics = extract_metrics(pdf_path)

            print(
                f"{label} -> {len(metrics)} metrics extracted"
            )

            if len(metrics) == 0:
                print("NO METRICS FOUND")
                continue

            print(
                f"Writing to {fy} | {month}"
            )

            write_metrics(
                workbook_path=output_file,
                sheet_name=fy,
                month=month,
                metrics=metrics
            )

        except Exception as e:

            print(f"Failed: {label}")
            print(e)

    print(f"\nSaved: {output_file}")