import pdfplumber

PDF_PATH = "data/pdfs/sample.pdf"

with pdfplumber.open(PDF_PATH) as pdf:
    page = pdf.pages[0]

    tables = page.extract_tables()

    print(f"Found {len(tables)} tables\n")

    for table_num, table in enumerate(tables):
        print(f"\nTABLE {table_num + 1}")
        print("-" * 80)

        for row in table[:20]:
            print(row)