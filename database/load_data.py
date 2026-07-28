import sqlite3
import pandas as pd
from pathlib import Path

# Connect to SQLite database
conn = sqlite3.connect("database/mutual_fund.db")

processed_path = Path("data/processed")
raw_path = Path("data/raw")

print("=" * 70)
print("LOADING DATA INTO SQLITE")
print("=" * 70)

# -----------------------------
# Fund Master
# -----------------------------
fund_master = pd.read_csv(raw_path / "01_fund_master.csv")

fund_master.to_sql(
    "fund_master",
    conn,
    if_exists="replace",
    index=False
)

print(f"Fund Master Loaded : {len(fund_master)} records")

# -----------------------------
# NAV History
# -----------------------------
nav = pd.read_csv(processed_path / "clean_nav_history.csv")

nav.to_sql(
    "nav_history",
    conn,
    if_exists="replace",
    index=False
)

print(f"NAV History Loaded : {len(nav)} records")

# -----------------------------
# Investor Transactions
# -----------------------------
transactions = pd.read_csv(
    processed_path / "clean_investor_transactions.csv"
)

transactions.to_sql(
    "investor_transactions",
    conn,
    if_exists="replace",
    index=False
)

print(f"Investor Transactions Loaded : {len(transactions)} records")

# -----------------------------
# Scheme Performance
# -----------------------------
performance = pd.read_csv(
    processed_path / "clean_scheme_performance.csv"
)

performance.to_sql(
    "scheme_performance",
    conn,
    if_exists="replace",
    index=False
)

print(f"Scheme Performance Loaded : {len(performance)} records")

conn.commit()
conn.close()

print("\nAll datasets loaded successfully.")