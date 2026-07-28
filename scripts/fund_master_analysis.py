import pandas as pd

# Read the dataset
df = pd.read_csv("data/raw/01_fund_master.csv")

print("=" * 80)
print("FUND MASTER ANALYSIS")
print("=" * 80)

# Dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# Unique Fund Houses
print("\nUnique Fund Houses:")
for fund in sorted(df["fund_house"].unique()):
    print("-", fund)

# Categories
print("\nCategories:")
for category in sorted(df["category"].unique()):
    print("-", category)

# Sub Categories
print("\nSub Categories:")
for sub in sorted(df["sub_category"].unique()):
    print("-", sub)

# Risk Categories
print("\nRisk Categories:")
for risk in sorted(df["risk_category"].unique()):
    print("-", risk)

# Plan Types
print("\nPlan Types:")
print(df["plan"].value_counts())

# Number of schemes by Fund House
print("\nSchemes by Fund House:")
print(df["fund_house"].value_counts())

# Number of schemes by Category
print("\nSchemes by Category:")
print(df["category"].value_counts())