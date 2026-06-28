from openpyxl import load_workbook

wb = load_workbook("template/Template State Data.xlsx")

print("Sheets:")

for sheet in wb.sheetnames:
    print(sheet)