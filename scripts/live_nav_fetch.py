import requests
import pandas as pd
from pathlib import Path

# AMFI Scheme Code (HDFC Top 100 Direct Growth)
scheme_code = 125497

url = f"https://api.mfapi.in/mf/{scheme_code}"

print("Connecting to mfapi.in...")

response = requests.get(url)

if response.status_code == 200:

    data = response.json()

    print("\nAPI Connected Successfully")
    print("Scheme :", data["meta"]["scheme_name"])
    print("Fund House :", data["meta"]["fund_house"])

    nav_df = pd.DataFrame(data["data"])

    output_folder = Path("data/raw")
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "HDFC_TOP100_NAV.csv"

    nav_df.to_csv(output_file, index=False)

    print("\nSaved Successfully")
    print(output_file)

    print("\nFirst 5 Records")
    print(nav_df.head())

else:
    print("API Error :", response.status_code)