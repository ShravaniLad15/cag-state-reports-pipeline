from openpyxl import load_workbook

from src.excel.constants import (
    ROW_MAPPING,
    MONTH_MAPPING
)


def write_metrics(
    workbook_path,
    sheet_name,
    month,
    metrics
):
    wb = load_workbook(workbook_path)

    ws = wb[sheet_name]

    for metric, values in metrics.items():

        if metric not in ROW_MAPPING:
            continue

        row = ROW_MAPPING[metric]

        est_col = MONTH_MAPPING[month]["estimated"]
        act_col = MONTH_MAPPING[month]["actual"]

        if values["estimated"] != "":
            ws.cell(
                row=row,
                column=est_col
            ).value = float(values["estimated"])

        if values["actual"] != "":
            ws.cell(
                row=row,
                column=act_col
            ).value = float(values["actual"])

    wb.save(workbook_path)