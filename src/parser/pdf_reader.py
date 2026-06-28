import fitz

from src.parser.ocr_reader import get_page1_text_ocr


def get_page1_text(pdf_path):
    """
    Returns:
    {
        "text": extracted_text,
        "source": "text" | "ocr"
    }
    """

    doc = fitz.open(pdf_path)

    if len(doc) == 0:
        return {
            "text": "",
            "source": "unknown"
        }

    page = doc[0]

    text = page.get_text()

    # Text PDF
    if len(text.strip()) > 100:
        return {
            "text": text,
            "source": "text"
        }

    # Image PDF -> OCR fallback
    print(f"Using OCR: {pdf_path}")

    ocr_text = get_page1_text_ocr(pdf_path)

    return {
        "text": ocr_text,
        "source": "ocr"
    }