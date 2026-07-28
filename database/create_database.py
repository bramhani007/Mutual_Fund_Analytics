import sqlite3
from pathlib import Path

# Create database folder if it doesn't exist
Path("database").mkdir(exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/mutual_fund.db")

# Read SQL schema
with open("sql/schema.sql", "r") as file:
    schema = file.read()

# Execute schema
connection.executescript(schema)

connection.commit()
connection.close()

print("=" * 60)
print("SQLite Database Created Successfully")
print("Database : database/mutual_fund.db")
print("=" * 60)