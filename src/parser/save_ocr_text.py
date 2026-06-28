from src.parser.pdf_reader import get_page1_text

pdf_path = "data/pdfs/sample.pdf"

result = get_page1_text(pdf_path)

with open(
    "data/extracted/ocr_output.txt",
    "w",
    encoding="utf-8"
) as f:
    f.write(result["text"])

print("Saved OCR text")