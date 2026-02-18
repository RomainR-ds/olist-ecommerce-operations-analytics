import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "db" / "olist.db"

print("DB USED BY debug_list_tables.py:")
print(DB_PATH.resolve())

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()

conn.close()

print("Tables in database:")
for table in tables:
    print("-", table[0])
