import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "olist.db"
OUTPUT_PATH = BASE_DIR / "data" / "analytics" / "analytics_orders.csv"

OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql(
    "SELECT * FROM analytics_orders;",
    conn
)

conn.close()

df.to_csv(OUTPUT_PATH, index=False)

print(f"analytics_orders exported to {OUTPUT_PATH}")
print(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")
