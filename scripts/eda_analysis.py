import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ============================================================
# FOLDER PATHS
# ============================================================

raw_path = Path("data/raw")
processed_path = Path("data/processed")
reports_path = Path("reports")
images_path = Path("images")

reports_path.mkdir(exist_ok=True)
images_path.mkdir(exist_ok=True)

# ============================================================
# LOAD DATASETS
# ============================================================

print("=" * 70)
print("LOADING DATASETS")
print("=" * 70)

fund_master = pd.read_csv(raw_path / "01_fund_master.csv")
nav = pd.read_csv(processed_path / "clean_nav_history.csv")
transactions = pd.read_csv(processed_path / "clean_investor_transactions.csv")
performance = pd.read_csv(processed_path / "clean_scheme_performance.csv")

datasets = {
    "Fund Master": fund_master,
    "NAV History": nav,
    "Investor Transactions": transactions,
    "Scheme Performance": performance
}

# ============================================================
# DATASET SUMMARY
# ============================================================

print("\n" + "=" * 70)
print("DATASET SUMMARY")
print("=" * 70)

summary = []

for name, df in datasets.items():

    print(f"\n{name}")
    print("-" * 40)

    print("Rows :", df.shape[0])
    print("Columns :", df.shape[1])

    summary.append({
        "Dataset": name,
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": int(df.isnull().sum().sum())
    })

summary_df = pd.DataFrame(summary)

summary_df.to_csv(
    reports_path / "dataset_summary.csv",
    index=False
)

# ============================================================
# DESCRIPTIVE STATISTICS
# ============================================================

print("\n" + "=" * 70)
print("DESCRIPTIVE STATISTICS")
print("=" * 70)

for name, df in datasets.items():

    print("\n", name)

    print(df.describe(include="all"))

# ============================================================
# MISSING VALUE ANALYSIS
# ============================================================

print("\n" + "=" * 70)
print("MISSING VALUES")
print("=" * 70)

for name, df in datasets.items():

    print("\n", name)

    print(df.isnull().sum())

# ============================================================
# FUND HOUSE DISTRIBUTION
# ============================================================

if "fund_house" in fund_master.columns:

    plt.figure(figsize=(10,6))

    fund_master["fund_house"].value_counts().plot(kind="bar")

    plt.title("Fund House Distribution")

    plt.xlabel("Fund House")

    plt.ylabel("Number of Schemes")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(images_path / "fund_house_distribution.png")

    plt.close()

# ============================================================
# CATEGORY DISTRIBUTION
# ============================================================

if "category" in fund_master.columns:

    plt.figure(figsize=(8,5))

    fund_master["category"].value_counts().plot(kind="bar")

    plt.title("Category Distribution")

    plt.xlabel("Category")

    plt.ylabel("Number of Schemes")

    plt.tight_layout()

    plt.savefig(images_path / "category_distribution.png")

    plt.close()

# ============================================================
# TRANSACTION TYPE DISTRIBUTION
# ============================================================

if "transaction_type" in transactions.columns:

    plt.figure(figsize=(6,6))

    transactions["transaction_type"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.ylabel("")

    plt.title("Transaction Type Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "transaction_type_distribution.png")

    plt.close()

# ============================================================
# STATE WISE INVESTMENT
# ============================================================

if "state" in transactions.columns and "amount_inr" in transactions.columns:

    state_data = (
        transactions
        .groupby("state")["amount_inr"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10,6))

    state_data.plot(kind="bar")

    plt.title("Top 10 States by Investment")

    plt.xlabel("State")

    plt.ylabel("Investment Amount")

    plt.tight_layout()

    plt.savefig(images_path / "state_wise_investment.png")

    plt.close()

# ============================================================
# GENDER DISTRIBUTION
# ============================================================

if "gender" in transactions.columns:

    plt.figure(figsize=(6,6))

    transactions["gender"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.ylabel("")

    plt.title("Gender Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "gender_distribution.png")

    plt.close()

# ============================================================
# AGE GROUP DISTRIBUTION
# ============================================================

if "age_group" in transactions.columns:

    plt.figure(figsize=(8,5))

    transactions["age_group"].value_counts().plot(kind="bar")

    plt.title("Age Group Distribution")

    plt.xlabel("Age Group")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(images_path / "age_group_distribution.png")

    plt.close()

# ============================================================
# PAYMENT MODE DISTRIBUTION
# ============================================================

if "payment_mode" in transactions.columns:

    plt.figure(figsize=(8,5))

    transactions["payment_mode"].value_counts().plot(kind="bar")

    plt.title("Payment Mode Distribution")

    plt.xlabel("Payment Mode")

    plt.ylabel("Count")

    plt.tight_layout()

    plt.savefig(images_path / "payment_mode_distribution.png")

    plt.close()

# ============================================================
# KYC STATUS DISTRIBUTION
# ============================================================

if "kyc_status" in transactions.columns:

    plt.figure(figsize=(6,6))

    transactions["kyc_status"].value_counts().plot(kind="pie", autopct="%1.1f%%")

    plt.ylabel("")

    plt.title("KYC Status Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "kyc_status_distribution.png")

    plt.close()

# ============================================================
# NAV TREND
# ============================================================

if "date" in nav.columns:

    nav["date"] = pd.to_datetime(nav["date"])

    nav_trend = (
        nav.groupby("date")["nav"]
        .mean()
        .sort_index()
    )

    plt.figure(figsize=(12,6))

    plt.plot(nav_trend.index, nav_trend.values)

    plt.title("Average NAV Trend")

    plt.xlabel("Date")

    plt.ylabel("Average NAV")

    plt.tight_layout()

    plt.savefig(images_path / "average_nav_trend.png")

    plt.close()

# ============================================================
# TOP 10 SCHEMES BY AUM
# ============================================================

if "aum_cr" in fund_master.columns:

    top_funds = (
        fund_master
        .sort_values("aum_cr", ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10,6))

    plt.bar(top_funds["scheme_name"], top_funds["aum_cr"])

    plt.xticks(rotation=90)

    plt.title("Top 10 Schemes by AUM")

    plt.xlabel("Scheme")

    plt.ylabel("AUM (Cr)")

    plt.tight_layout()

    plt.savefig(images_path / "top_10_aum.png")

    plt.close()

# ============================================================
# SAVE DESCRIPTIVE STATISTICS
# ============================================================

with open(reports_path / "statistics_report.txt", "w") as f:

    for name, df in datasets.items():

        f.write("=" * 70 + "\n")

        f.write(name + "\n")

        f.write("=" * 70 + "\n")

        f.write(str(df.describe(include="all")))

        f.write("\n\n")

print("\n" + "=" * 70)
print("EDA COMPLETED SUCCESSFULLY")
print("=" * 70)

print("\nReports Saved In : reports/")
print("Charts Saved In  : images/")
print("\nGenerated Files:")
print("-----------------------------")
print("dataset_summary.csv")
print("statistics_report.txt")
print("fund_house_distribution.png")
print("category_distribution.png")
print("transaction_type_distribution.png")
print("state_wise_investment.png")
print("gender_distribution.png")
print("age_group_distribution.png")
print("payment_mode_distribution.png")
print("kyc_status_distribution.png")
print("average_nav_trend.png")
print("top_10_aum.png")

# ============================================================
# ADVANCED EDA
# ============================================================

print("\n" + "=" * 70)
print("ADVANCED EXPLORATORY DATA ANALYSIS")
print("=" * 70)

# ------------------------------------------------------------
# MONTHLY NAV TREND
# ------------------------------------------------------------

if "date" in nav.columns:

    nav["date"] = pd.to_datetime(nav["date"])

    nav["Month"] = nav["date"].dt.to_period("M")

    monthly_nav = nav.groupby("Month")["nav"].mean()

    monthly_nav.to_csv(
        reports_path / "monthly_nav_summary.csv"
    )

    plt.figure(figsize=(12,6))

    plt.plot(
        monthly_nav.index.astype(str),
        monthly_nav.values,
        marker="o"
    )

    plt.xticks(rotation=45)

    plt.title("Monthly Average NAV")

    plt.tight_layout()

    plt.savefig(images_path / "monthly_nav_trend.png")

    plt.close()

# ------------------------------------------------------------
# TOP PERFORMING FUNDS
# ------------------------------------------------------------

if "returns_5y" in performance.columns:

    top = performance.sort_values(
        "returns_5y",
        ascending=False
    ).head(10)

    top.to_csv(
        reports_path / "top_performing_funds.csv",
        index=False
    )

    plt.figure(figsize=(10,6))

    plt.bar(
        top["scheme_name"],
        top["returns_5y"]
    )

    plt.xticks(rotation=90)

    plt.title("Top 10 Funds (5 Year Return)")

    plt.tight_layout()

    plt.savefig(images_path / "top_5year_return.png")

    plt.close()

# ------------------------------------------------------------
# EXPENSE RATIO
# ------------------------------------------------------------

if "expense_ratio" in performance.columns:

    plt.figure(figsize=(8,5))

    plt.hist(
        performance["expense_ratio"],
        bins=10
    )

    plt.title("Expense Ratio Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "expense_ratio_distribution.png")

    plt.close()

# ------------------------------------------------------------
# RISK CATEGORY
# ------------------------------------------------------------

if "risk_category" in fund_master.columns:

    risk = fund_master["risk_category"].value_counts()

    risk.to_csv(
        reports_path / "risk_category_summary.csv"
    )

    plt.figure(figsize=(8,5))

    risk.plot(kind="bar")

    plt.title("Risk Category")

    plt.tight_layout()

    plt.savefig(images_path / "risk_category.png")

    plt.close()

# ------------------------------------------------------------
# CITY TIER
# ------------------------------------------------------------

if "city_tier" in transactions.columns:

    tier = transactions["city_tier"].value_counts()

    tier.to_csv(
        reports_path / "city_tier_summary.csv"
    )

    plt.figure(figsize=(7,5))

    tier.plot(kind="bar")

    plt.title("City Tier Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "city_tier.png")

    plt.close()

# ------------------------------------------------------------
# ANNUAL INCOME
# ------------------------------------------------------------

if "annual_income_lakh" in transactions.columns:

    plt.figure(figsize=(8,5))

    plt.hist(
        transactions["annual_income_lakh"],
        bins=15
    )

    plt.title("Annual Income Distribution")

    plt.tight_layout()

    plt.savefig(images_path / "annual_income_distribution.png")

    plt.close()

# ------------------------------------------------------------
# CORRELATION
# ------------------------------------------------------------

numeric = transactions.select_dtypes(include="number")

if numeric.shape[1] > 1:

    corr = numeric.corr()

    corr.to_csv(
        reports_path / "correlation_matrix.csv"
    )

    plt.figure(figsize=(8,6))

    plt.imshow(corr)

    plt.colorbar()

    plt.xticks(
        range(len(corr.columns)),
        corr.columns,
        rotation=90
    )

    plt.yticks(
        range(len(corr.columns)),
        corr.columns
    )

    plt.title("Correlation Matrix")

    plt.tight_layout()

    plt.savefig(images_path / "correlation_matrix.png")

    plt.close()

print("\nAdvanced EDA Completed Successfully")