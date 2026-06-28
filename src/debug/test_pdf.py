import requests
import pdfplumber

pdf_url = "https://cag.gov.in/uploads/state_accounts_report/account-report-MKI-May-2024-0667bfd89475991-82767092.pdf"

pdf_path = "data/pdfs/sample.pdf"

# Download PDF
response = requests.get(pdf_url)

with open(pdf_path, "wb") as f:
    f.write(response.content)

print("PDF downloaded.")

# Read first few pages
with pdfplumber.open(pdf_path) as pdf:
    print(f"Total Pages: {len(pdf.pages)}")

    for page_num in range(min(5, len(pdf.pages))):
        print(f"\n{'='*50}")
        print(f"PAGE {page_num + 1}")
        print(f"{'='*50}")

        text = pdf.pages[page_num].extract_text()

        if text:
            print(text[:3000])