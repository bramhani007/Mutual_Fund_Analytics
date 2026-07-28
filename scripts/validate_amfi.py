import pandas as pd

# Load datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI codes
master_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

# Find missing codes
missing_codes = master_codes - nav_codes

print("=" * 80)
print("AMFI CODE VALIDATION")
print("=" * 80)

print(f"Total AMFI Codes in Fund Master : {len(master_codes)}")
print(f"Total AMFI Codes in NAV History : {len(nav_codes)}")

if len(missing_codes) == 0:
    print("\nAll AMFI Codes are valid.")
else:
    print("\nMissing AMFI Codes:")
    for code in sorted(missing_codes):
        print(code)