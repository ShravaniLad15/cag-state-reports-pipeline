from src.parser.pdf_reader import get_page1_text

pdf_path = "data/pdfs/account-report-MKI-Mar-P-2026-069fc787b59f333-66693265.pdf"

result = get_page1_text(pdf_path)

print("Source:", result["source"])
print("Length:", len(result["text"]))

print("\nFirst 1000 chars:\n")
print(result["text"][:1000])