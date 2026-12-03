import requests
import pandas as pd

URL = "https://ghoapi.azureedge.net/api/Indicator"

response = requests.get(URL, timeout=30)
response.raise_for_status()

indicators = pd.DataFrame(response.json()["value"])

diabetes = indicators[
    indicators["IndicatorName"].str.contains("diabetes", case=False, na=False)
]

for code, name in zip(diabetes["IndicatorCode"], diabetes["IndicatorName"]):
    print(code, "|", name)