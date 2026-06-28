from pdf2image import convert_from_path

pdf_path = "data/pdfs/sample.pdf"

pages = convert_from_path(
    pdf_path,
    first_page=1,
    last_page=1,
    poppler_path=r"C:\poppler\poppler-26.02.0\Library\bin"
)

print("Pages converted:", len(pages))
print("Image size:", pages[0].size)