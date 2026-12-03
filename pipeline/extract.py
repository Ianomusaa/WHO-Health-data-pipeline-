import requests
import pandas as pd

BASE_URL = "https://ghoapi.azureedge.net/api"

DIABETES_INDICATORS = [
    "NCD_DIABETES_PREVALENCE_AGESTD",
    "NCD_DIABETES_TREATMENT_AGESTD",
]

HYPERTENSION_INDICATORS = [
    "NCD_HYP_PREVALENCE_A",
    "NCD_HYP_DIAGNOSIS_A",
    "NCD_HYP_TREATMENT_A",
    "NCD_HYP_CONTROL_A",
]

ALL_INDICATORS = DIABETES_INDICATORS + HYPERTENSION_INDICATORS


def fetch_indicator(code):
    """Download all data for one WHO indicator code as a DataFrame."""
    response = requests.get(f"{BASE_URL}/{code}", timeout=60)
    response.raise_for_status()
    return pd.DataFrame(response.json()["value"])


def fetch_countries():
    """Download the WHO country lookup (code, name, region)."""
    url = f"{BASE_URL}/DIMENSION/COUNTRY/DimensionValues"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return pd.DataFrame(response.json()["value"])


def extract_all():
    """Fetch every indicator and the country lookup."""
    for code in ALL_INDICATORS:
        df = fetch_indicator(code)
        df.to_csv(f"data/raw_{code}.csv", index=False)
        print(code, "->", len(df), "rows")

    countries = fetch_countries()
    countries.to_csv("data/raw_countries.csv", index=False)
    print("countries ->", len(countries), "rows")


if __name__ == "__main__":
    extract_all()