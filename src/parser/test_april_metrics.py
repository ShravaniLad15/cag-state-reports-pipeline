# src/parser/test_april_metrics.py

from src.parser.metric_extractor import extract_metrics

metrics = extract_metrics(
    "data/pdfs/April_2024.pdf"
)

print(metrics)