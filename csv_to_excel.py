import os
import pandas as pd
from openpyxl import load_workbook

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

CSV_FILE = os.path.join(DATA_DIR, "jobs.csv")
EXCEL_FILE = os.path.join(DATA_DIR, "jobs.xlsx")

# Read CSV
df = pd.read_csv(CSV_FILE)

# Write to Excel
df.to_excel(EXCEL_FILE, index=False)

# AutoFit columns (Excel Alt + H + O + I)
wb = load_workbook(EXCEL_FILE)
ws = wb.active

for column_cells in ws.columns:
    max_length = 0
    column_letter = column_cells[0].column_letter

    for cell in column_cells:
        if cell.value:
            max_length = max(max_length, len(str(cell.value)))

    ws.column_dimensions[column_letter].width = max_length + 2

wb.save(EXCEL_FILE)

print(f"✅ Converted CSV to Excel with AutoFit columns:\n{EXCEL_FILE}")
