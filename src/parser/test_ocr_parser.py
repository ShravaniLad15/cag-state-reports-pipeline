from src.parser.pdf_reader import get_page1_text
from src.parser.ocr_parser import extract_ocr_metrics

pdf_path = "data/pdfs/sample.pdf"

result = get_page1_text(pdf_path)

metrics = extract_ocr_metrics(result["text"])

for metric, values in metrics.items():
    print(metric)
    print(values)
    print()