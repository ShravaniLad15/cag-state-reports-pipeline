# src/parser/debug_april_2024.py

from src.parser.pdf_reader import get_page1_text

pdf_path = "data/pdfs/April_2024.pdf"

result = get_page1_text(pdf_path)

print("Source:", result["source"])
print(result["text"][:5000])