import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "olist.db"
SQL_PATH = Path("sql/build_analytics_orders.sql")

print("DB USED BY build_analytics_table.py:")
print(DB_PATH.resolve())

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)

# Execute SQL script
with open(SQL_PATH, "r") as f:
    sql_script = f.read()

conn.executescript(sql_script)
conn.commit()

cursor = conn.cursor()
cursor.execute("""
SELECT name FROM sqlite_master WHERE type='table' AND name='analytics_orders';
""")

result = cursor.fetchone()
print("Table analytics_orders exists:", result is not None)


conn.close()

print("analytics_orders table successfully created.")
