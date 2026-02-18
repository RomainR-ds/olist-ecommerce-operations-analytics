import sqlite3
import pandas as pd
from pathlib import Path

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "olist.db"
RAW_DATA_PATH = Path("data/raw")

# Create DB directory if it does not exist
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect(DB_PATH)

# Mapping of table names to CSV files
tables = {
    "orders": "olist_orders_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
}

# Load each CSV into SQLite
for table_name, file_name in tables.items():
    csv_path = RAW_DATA_PATH / file_name
    if not csv_path.exists():
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(f"Loaded table: {table_name}")

conn.close()
print("All raw tables loaded into SQLite.")
