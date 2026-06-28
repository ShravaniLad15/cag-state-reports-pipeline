from src.parser.gemini_parser import METRICS, extract_metrics_with_gemini
from src.parser.pdf_reader import get_page1_text
from src.parser.text_parser import extract_text_metrics
from src.parser.ocr_parser import extract_ocr_metrics


def _metric_count(metrics):
    return len(metrics) if metrics else 0


def extract_metrics(pdf_path):
    result = get_page1_text(pdf_path)
    text = result["text"]
    source = result["source"]

    if source == "text":
        metrics = extract_text_metrics(text)
    elif source == "ocr":
        metrics = extract_ocr_metrics(text)
    else:
        metrics = {}

    if _metric_count(metrics) >= len(METRICS):
        return metrics

    if _metric_count(metrics) > 0:
        print(
            f"Incomplete {source} parse ({_metric_count(metrics)}/{len(METRICS)}); using Gemini fallback"
        )

    try:
        return extract_metrics_with_gemini(pdf_path)

    except Exception as e:
        if _metric_count(metrics) > 0:
            print(f"Gemini fallback failed; keeping partial metrics: {e}")
            return metrics

        raise