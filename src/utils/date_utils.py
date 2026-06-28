def parse_report_label(label):

    if not isinstance(label, str):
        return None

    cleaned = label.replace(")", "").strip()

    if "," not in cleaned:
        return None

    month_part, year_part = cleaned.split(",", 1)

    month = month_part.split("(")[0].strip().title()

    if not month:
        return None

    year_part = year_part.strip()

    if not year_part.isdigit():
        return None

    return month, int(year_part)


def get_month(label):

    parsed = parse_report_label(label)

    if parsed is None:
        raise ValueError(f"Unsupported report label: {label}")

    month, _ = parsed
    return month


def get_fy(label):

    parsed = parse_report_label(label)

    if parsed is None:
        raise ValueError(f"Unsupported report label: {label}")

    month, year = parsed

    if month in [
        "April",
        "May",
        "June",
        "July",
        "August",
        "September",
        "October",
        "November",
        "December"
    ]:
        start = str(year)[-2:]
        end = str(year + 1)[-2:]

    else:
        start = str(year - 1)[-2:]
        end = str(year)[-2:]

    return f"FY {start}-{end}"