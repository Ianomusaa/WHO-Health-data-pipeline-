import requests
import pandas as pd

URL = "https://ghoapi.azureedge.net/api/Indicator"

response = requests.get(URL, timeout=30)
response.raise_for_status()

indicators = pd.DataFrame(response.json()["value"])

matches = indicators[
    indicators["IndicatorCode"].str.startswith("NCD_HYP", na=False)
]

for code, name in zip(matches["IndicatorCode"], matches["IndicatorName"]):
    print(code, "|", name)