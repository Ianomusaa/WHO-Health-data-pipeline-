import pandas as pd

codes = [
    "NCD_HYP_PREVALENCE_A",
    "NCD_HYP_DIAGNOSIS_A",
    "NCD_HYP_TREATMENT_A",
    "NCD_HYP_CONTROL_A",
]

for code in codes:
    df = pd.read_csv(f"data/raw_{code}.csv")
    print("=====", code, "| rows:", len(df))
    for column in ["SpatialDimType", "Dim1", "Dim2"]:
        if column in df.columns:
            print(column, "->", df[column].dropna().unique()[:6].tolist())
    print("Years:", df["TimeDim"].min(), "to", df["TimeDim"].max())