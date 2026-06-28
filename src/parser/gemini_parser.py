import io
import json
import os
import re
from pathlib import Path

import fitz
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

from src.parser.ocr_reader import get_page1_text_ocr


load_dotenv(Path(__file__).resolve().parents[2] / ".env")


METRICS = [
    "Revenue Receipts",
    "Tax Revenue",
    "Capital Receipts",
    "Total Receipts",
    "Revenue Expenditure",
    "Capital Expenditure",
    "General",
    "Social",
    "Economic",
    "Total Expenditure",
    "Fiscal Surplus/Deficit"
]


PROMPT = """Extract the fiscal metrics from the first page of this CAG state accounts report.

Return JSON only in this exact shape:
{
  "Revenue Receipts": {"estimated": "", "actual": ""},
  "Tax Revenue": {"estimated": "", "actual": ""},
  "Capital Receipts": {"estimated": "", "actual": ""},
  "Total Receipts": {"estimated": "", "actual": ""},
  "Revenue Expenditure": {"estimated": "", "actual": ""},
  "Capital Expenditure": {"estimated": "", "actual": ""},
  "General": {"estimated": "", "actual": ""},
  "Social": {"estimated": "", "actual": ""},
  "Economic": {"estimated": "", "actual": ""},
  "Total Expenditure": {"estimated": "", "actual": ""},
  "Fiscal Surplus/Deficit": {"estimated": "", "actual": ""}
}

Rules:
- Use empty strings for missing values.
- Return plain numbers only, no commas or symbols.
- No markdown, commentary, or extra keys.
- If only one value exists, put it in actual.
"""


def _render_first_page(pdf_path):
    with fitz.open(pdf_path) as document:
        if len(document) == 0:
            raise ValueError(f"Empty PDF: {pdf_path}")

        page = document[0]
        pixmap = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        image = Image.open(io.BytesIO(pixmap.tobytes("png")))

        return image.convert("RGB")


def _extract_selectable_text(pdf_path):
    with fitz.open(pdf_path) as document:
        if len(document) == 0:
            return ""

        return document[0].get_text().strip()


def _build_request_payload(pdf_path):
    selectable_text = _extract_selectable_text(pdf_path)

    if len(selectable_text) > 100:
        return [PROMPT, selectable_text]

    ocr_text = get_page1_text_ocr(pdf_path).strip()

    if len(ocr_text) > 100:
        return [PROMPT, ocr_text]

    return [PROMPT, _render_first_page(pdf_path)]


def _empty_metrics():
    return {
        metric: {
            "estimated": "",
            "actual": ""
        }
        for metric in METRICS
    }


def _normalize_value(value):
    if value is None:
        return ""

    if isinstance(value, (int, float)):
        return str(value)

    text = str(value).strip().replace(",", "")

    if text.lower() in {"", "none", "null", "n/a"}:
        return ""

    match = re.search(r"-?\d+(?:\.\d+)?", text)

    if match:
        return match.group(0)

    return ""


def _extract_json_payload(text):
    cleaned = text.strip()

    if cleaned.startswith("```"):
        cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
        cleaned = re.sub(r"\s*```$", "", cleaned)

    start = cleaned.find("{")
    end = cleaned.rfind("}")

    if start == -1 or end == -1:
        raise ValueError("Gemini response did not contain JSON")

    return json.loads(cleaned[start:end + 1])


def _coerce_metric_entry(entry):
    estimated = ""
    actual = ""

    if isinstance(entry, dict):
        estimated = _normalize_value(entry.get("estimated", ""))
        actual = _normalize_value(entry.get("actual", ""))
    elif isinstance(entry, list):
        if len(entry) >= 1:
            estimated = _normalize_value(entry[0])
        if len(entry) >= 2:
            actual = _normalize_value(entry[1])
    else:
        actual = _normalize_value(entry)

    return {
        "estimated": estimated,
        "actual": actual
    }


def extract_metrics_with_gemini(pdf_path):
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError(
            "Set GEMINI_API_KEY or GOOGLE_API_KEY before extracting metrics"
        )

    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel(model_name)

    payload = _build_request_payload(pdf_path)
    response = model.generate_content(payload)

    if not getattr(response, "text", None):
        raise ValueError("Gemini returned an empty response")

    data = _extract_json_payload(response.text)
    metrics = _empty_metrics()

    for metric in METRICS:
        if metric in data:
            metrics[metric] = _coerce_metric_entry(data[metric])

    return metrics