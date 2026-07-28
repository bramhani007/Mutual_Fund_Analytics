import pandas as pd
from pathlib import Path

# Folder paths
raw_path = Path("data/raw")
processed_path = Path("data/processed")
processed_path.mkdir(exist_ok=True)

# Read dataset
nav = pd.read_csv(raw_path / "02_nav_history.csv")

print("=" * 70)
print("NAV HISTORY DATA CLEANING")
print("=" * 70)

# Initial information
print("\nOriginal Shape:", nav.shape)

# Convert date column to datetime
nav["date"] = pd.to_datetime(nav["date"], errors="coerce")

# Remove duplicate rows
duplicates = nav.duplicated().sum()
nav = nav.drop_duplicates()

# Sort by AMFI code and date
nav = nav.sort_values(["amfi_code", "date"])

# Forward fill missing NAV values within each fund
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

# Remove invalid NAV values
nav = nav[nav["nav"] > 0]

# Missing values after cleaning
print("\nMissing Values:")
print(nav.isnull().sum())

print("\nDuplicates Removed:", duplicates)

print("\nFinal Shape:", nav.shape)

# Save cleaned dataset
output_file = processed_path / "clean_nav_history.csv"
nav.to_csv(output_file, index=False)

print("\nCleaned file saved to:")
print(output_file)

# =====================================================
# INVESTOR TRANSACTIONS CLEANING
# =====================================================

print("\n" + "=" * 70)
print("INVESTOR TRANSACTIONS CLEANING")
print("=" * 70)

transactions = pd.read_csv(raw_path / "08_investor_transactions.csv")

print("\nOriginal Shape:", transactions.shape)

# Convert transaction date
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    errors="coerce"
)

# Remove duplicate rows
duplicates = transactions.duplicated().sum()
transactions = transactions.drop_duplicates()

# Remove rows where amount is missing
transactions = transactions.dropna(subset=["amount_inr"])

# Keep only positive transaction amounts
transactions = transactions[transactions["amount_inr"] > 0]

# Standardize transaction type
transactions["transaction_type"] = (
    transactions["transaction_type"]
    .astype(str)
    .str.strip()
    .str.title()
)

# Standardize payment mode
transactions["payment_mode"] = (
    transactions["payment_mode"]
    .astype(str)
    .str.strip()
    .str.title()
)

# Standardize KYC status
transactions["kyc_status"] = (
    transactions["kyc_status"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.title()
)

print("\nMissing Values:")
print(transactions.isnull().sum())

print("\nDuplicates Removed:", duplicates)

print("\nFinal Shape:", transactions.shape)

# Save cleaned dataset
output_file = processed_path / "clean_investor_transactions.csv"

transactions.to_csv(output_file, index=False)

print("\nCleaned file saved to:")
print(output_file)

# =====================================================
# SCHEME PERFORMANCE CLEANING
# =====================================================

print("\n" + "=" * 70)
print("SCHEME PERFORMANCE CLEANING")
print("=" * 70)

performance = pd.read_csv(raw_path / "07_scheme_performance.csv")

print("\nOriginal Shape:", performance.shape)

# Display column names
print("\nColumns:")
print(performance.columns.tolist())

# Remove duplicate rows
duplicates = performance.duplicated().sum()
performance = performance.drop_duplicates()

# Convert numeric columns if they exist
numeric_columns = [
    "returns_1y",
    "returns_3y",
    "returns_5y",
    "expense_ratio",
    "fund_size_cr"
]

for column in numeric_columns:
    if column in performance.columns:
        performance[column] = pd.to_numeric(
            performance[column],
            errors="coerce"
        )

# Fill missing numeric values with median
for column in numeric_columns:
    if column in performance.columns:
        performance[column] = performance[column].fillna(
            performance[column].median()
        )

# Remove duplicate AMFI codes if present
if "amfi_code" in performance.columns:
    performance = performance.drop_duplicates(subset=["amfi_code"])

print("\nMissing Values:")
print(performance.isnull().sum())

print("\nDuplicates Removed:", duplicates)

print("\nFinal Shape:", performance.shape)

# Save cleaned dataset
output_file = processed_path / "clean_scheme_performance.csv"
performance.to_csv(output_file, index=False)

print("\nCleaned file saved to:")
print(output_file)