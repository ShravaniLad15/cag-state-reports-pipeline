import re


def find_first_number_after(text, keyword):

    idx = text.find(keyword)

    if idx == -1:
        return ""

    chunk = text[idx:idx + 300]

    numbers = re.findall(r"-?\d+\.\d+", chunk)

    if numbers:
        return numbers[-1]

    return ""


def extract_metrics(text):

    metrics = {
        "Revenue Receipts":
            find_first_number_after(
                text,
                "REVENUE RECEIPTS"
            ),

        "Tax Revenue":
            find_first_number_after(
                text,
                "Tax Revenue"
            ),

        "Capital Receipts":
            find_first_number_after(
                text,
                "CAPITAL RECEIPTS"
            ),

        "Total Receipts":
            find_first_number_after(
                text,
                "TOTAL RECEIPTS"
            ),

        "Revenue Expenditure":
            find_first_number_after(
                text,
                "Revenue Expenditure"
            ),

        "Capital Expenditure":
            find_first_number_after(
                text,
                "Capital Expenditure"
            ),

        "General":
            find_first_number_after(
                text,
                "General Sector"
            ),

        "Social":
            find_first_number_after(
                text,
                "Social Sector"
            ),

        "Economic":
            find_first_number_after(
                text,
                "Economic Sector"
            ),

        "Total Expenditure":
            find_first_number_after(
                text,
                "TOTAL EXPENDITURE"
            ),

        "Fiscal Surplus/Deficit":
            find_first_number_after(
                text,
                "Fiscal Surplus/Deficit"
            )
    }

    return metrics