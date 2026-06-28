import fitz

pdf_path = "data/pdfs/account-report-MKI-Mar-P-2026-069fc787b59f333-66693265.pdf"

doc = fitz.open(pdf_path)

page = doc[0]

text = page.get_text("text")

print(text[:5000])

print("\nLength:", len(text))