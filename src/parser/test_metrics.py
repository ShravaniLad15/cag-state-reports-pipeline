from src.parser.pdf_reader import get_page1_text
from src.parser.extract_metrics import extract_metrics

pdf_path = "data/pdfs/sample.pdf"

text = get_page1_text(pdf_path)

metrics = extract_metrics(text)

for k, v in metrics.items():
    print(f"{k}: {v}")