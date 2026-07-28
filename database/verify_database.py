import sqlite3

conn = sqlite3.connect("database/mutual_fund.db")

cursor = conn.cursor()

tables = [
    "fund_master",
    "nav_history",
    "investor_transactions",
    "scheme_performance"
]

print("=" * 60)
print("DATABASE VERIFICATION")
print("=" * 60)

for table in tables:

    cursor.execute(f"SELECT COUNT(*) FROM {table}")

    count = cursor.fetchone()[0]

    print(f"{table:<25} {count}")

conn.close()