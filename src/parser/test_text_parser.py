from src.parser.pdf_reader import get_page1_text
from src.parser.text_parser import extract_text_metrics

pdf_path = r"data/pdfs/account-report-MKI-Mar-P-2026-069fc787b59f333-66693265.pdf"

result = get_page1_text(pdf_path)

metrics = extract_text_metrics(result["text"])

for metric, values in metrics.items():
    print(metric)
    print(values)
    print()