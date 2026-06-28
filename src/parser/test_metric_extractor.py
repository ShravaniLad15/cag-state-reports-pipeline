from src.parser.metric_extractor import extract_metrics

pdf_path = "data/pdfs/account-report-MKI-Mar-P-2026-069fc787b59f333-66693265.pdf"

metrics = extract_metrics(pdf_path)

for metric, values in metrics.items():
    print(metric)
    print(values)
    print()