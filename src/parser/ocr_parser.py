import re


def extract_ocr_metrics(text):

    patterns = {
        "Revenue Receipts": r"REVENUE RECEIPTS.*?(-?\d+\.\d+)",
        "Tax Revenue": r"Tax Revenue.*?(-?\d+\.\d+)",
        "Capital Receipts": r"CAPITAL RECEIPTS.*?(-?\d+\.\d+)",
        "Total Receipts": r"TOTAL RECEIPTS.*?(-?\d+\.\d+)",
        "Revenue Expenditure": r"Revenue Expenditure.*?(-?\d+\.\d+)",
        "Capital Expenditure": r"Capital Expenditure.*?(-?\d+\.\d+)",
        "General": r"General Sector.*?(-?\d+\.\d+)",
        "Social": r"Social Sector.*?(-?\d+\.\d+)",
        "Economic": r"Economic Sector.*?(-?\d+\.\d+)",
        "Total Expenditure": r"TOTAL EXPENDITURE.*?(-?\d+\.\d+)",
        "Fiscal Surplus/Deficit": r"Fiscal Surplus/Deficit.*?(-?\d+\.\d+)"
    }

    results = {}

    for metric, pattern in patterns.items():

        match = re.search(pattern, text, re.IGNORECASE)

        if match:
            results[metric] = {
                "estimated": "",
                "actual": match.group(1)
            }

    return results