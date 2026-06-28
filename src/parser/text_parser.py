import re


def extract_metric(text, metric_name):

    match = re.search(metric_name, text, re.IGNORECASE | re.DOTALL)

    if not match:
        return None

    chunk = text[match.start():match.start() + 350]

    # Vote-on-account format
    if "…" in chunk:
        numbers = re.findall(r"-?\d+\.\d+", chunk)

        if len(numbers) >= 1:
            return {
                "estimated": "",
                "actual": numbers[0]
            }

        return None

    # Normal format
    numbers = re.findall(r"-?\d+\.\d+", chunk)

    if len(numbers) >= 2:
        return {
            "estimated": numbers[0],
            "actual": numbers[1]
        }

    elif len(numbers) == 1:
        return {
            "estimated": "",
            "actual": numbers[0]
        }

    return None


def extract_text_metrics(text):

    metrics = {}

    mapping = {
        "Revenue Receipts": r"Revenue\s+Receipts",
        "Tax Revenue": r"Tax\s+Revenue",
        "Capital Receipts": r"Capital\s+Receipts",
        "Total Receipts": r"Total\s+Receipts",
        "Revenue Expenditure": r"Revenue\s+Expenditure",
        "Capital Expenditure": r"Capital\s+Expenditure",
        "General": r"General\s+Sector",
        "Social": r"Social\s+Sector",
        "Economic": r"Economic\s+Sector",
        "Total Expenditure": r"Total\s+Expenditure",
        "Fiscal Surplus/Deficit": r"Fiscal\s*/?\s*Surplus.*?Deficit"
    }

    for key, search_text in mapping.items():

        result = extract_metric(
            text,
            search_text
        )

        if result:
            metrics[key] = result

    return metrics