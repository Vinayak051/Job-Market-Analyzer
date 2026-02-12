import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join("data", "jobs.db")
TABLE_NAME = "jobs"
EXCEL_FILE = "jobs.xlsx"

if not os.path.exists(DB_PATH):
    raise FileNotFoundError(f"Database not found at {DB_PATH}")

# Explicit overwrite
if os.path.exists(EXCEL_FILE):
    os.remove(EXCEL_FILE)

conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query(f"SELECT * FROM {TABLE_NAME}", conn)
conn.close()

if df.empty:
    print("⚠ Database table is empty. Run the scraper first.")
else:
    df.to_excel(EXCEL_FILE, index=False)
    print(f"✅ Excel file replaced successfully: {EXCEL_FILE}")
