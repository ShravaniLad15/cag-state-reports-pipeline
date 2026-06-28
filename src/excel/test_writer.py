from src.parser.metric_extractor import extract_metrics
from src.excel.excel_writer import write_metrics

pdf_path = "data/pdfs/account-report-MKI-Mar-P-2026-069fc787b59f333-66693265.pdf"

metrics = extract_metrics(pdf_path)

write_metrics(
    workbook_path="template/Template State Data.xlsx",
    sheet_name="FY 25-26",
    month="March",
    metrics=metrics
)

print("Done")