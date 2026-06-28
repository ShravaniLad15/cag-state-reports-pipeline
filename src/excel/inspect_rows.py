from openpyxl import load_workbook

wb = load_workbook("template/Template State Data.xlsx")

ws = wb["FY 25-26"]

for row in range(1, 50):
    value = ws.cell(row=row, column=1).value

    if value:
        print(f"Row {row}: {value}")