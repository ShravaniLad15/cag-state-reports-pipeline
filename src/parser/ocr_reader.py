from pdf2image import convert_from_path
import pytesseract

POPPLER_PATH = r"C:\poppler\poppler-26.02.0\Library\bin"

TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

pytesseract.pytesseract.tesseract_cmd = TESSERACT_PATH


def get_page1_text_ocr(pdf_path):

    pages = convert_from_path(
        pdf_path,
        first_page=1,
        last_page=1,
        poppler_path=POPPLER_PATH
    )

    image = pages[0]

    text = pytesseract.image_to_string(image)

    return text