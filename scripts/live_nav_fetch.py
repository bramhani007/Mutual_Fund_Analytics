import requests
import pandas as pd
from pathlib import Path

funds = {
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

output_folder = Path("data/raw")
output_folder.mkdir(exist_ok=True)

for fund_name, code in funds.items():

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        nav_df = pd.DataFrame(data["data"])

        nav_df.to_csv(output_folder / f"{fund_name}.csv", index=False)

        print(f"Downloaded : {fund_name}")

    else:

        print(f"Failed : {fund_name}")