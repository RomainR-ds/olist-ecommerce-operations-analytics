import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "olist.db"

conn = sqlite3.connect(DB_PATH)

# Load a sample of the table
df = pd.read_sql(
    "SELECT * FROM analytics_orders LIMIT 10",
    conn
)

conn.close()

print(df.head())
print("\nColumns:")
print(df.columns.tolist())
