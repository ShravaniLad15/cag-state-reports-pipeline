from openpyxl import load_workbook

wb = load_workbook("template/Template State Data.xlsx")

ws = wb["FY 25-26"]

for col in range(1, 30):
    value = ws.cell(row=2, column=col).value

    if value:
        print(col, value)