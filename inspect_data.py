import pandas as pd

files = [
    "data/raw_NCD_DIABETES_PREVALENCE_AGESTD.csv",
    "data/raw_NCD_DIABETES_TREATMENT_AGESTD.csv",
]

for path in files:
    df = pd.read_csv(path)
    print("=====", path)
    print("Columns:", df.columns.tolist())
    for column in ["SpatialDimType", "Dim1", "Dim2", "Dim3"]:
        if column in df.columns:
            print(column, "->", df[column].dropna().unique()[:6].tolist())
    print("Years:", df["TimeDim"].min(), "to", df["TimeDim"].max())
    print("Kenya rows:")
    print(df[df["SpatialDim"] == "KEN"][["TimeDim", "Dim1", "Value"]].head(4).to_string())
    print()