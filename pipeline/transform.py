import pandas as pd

RAW_FILES = {
    "diabetes_prevalence": "data/raw_NCD_DIABETES_PREVALENCE_AGESTD.csv",
    "diabetes_treatment": "data/raw_NCD_DIABETES_TREATMENT_AGESTD.csv",
}

SEX_LABELS = {
    "SEX_BTSX": "Both sexes",
    "SEX_MLE": "Male",
    "SEX_FMLE": "Female",
}


def clean_indicator(path, name):
    """Keep country-level rows, ages 30+, and tidy the columns."""
    df = pd.read_csv(path)
    df = df[df["SpatialDimType"] == "COUNTRY"]
    df = df[df["Dim2"] == "AGEGROUP_YEARS30-PLUS"]
    df = df[["SpatialDim", "TimeDim", "Dim1", "NumericValue", "Low", "High"]]
    df = df.rename(
        columns={
            "SpatialDim": "country_code",
            "TimeDim": "year",
            "Dim1": "sex",
            "NumericValue": name,
            "Low": f"{name}_low",
            "High": f"{name}_high",
        }
    )
    df["sex"] = df["sex"].map(SEX_LABELS)
    df = df.dropna(subset=[name]).drop_duplicates()
    return df


def transform_all():
    """Clean both indicators, join them, add country names, save one table."""
    frames = []
    for name, path in RAW_FILES.items():
        frames.append(clean_indicator(path, name))

    merged = frames[0].merge(
        frames[1], on=["country_code", "year", "sex"], how="left"
    )

    countries = pd.read_csv("data/raw_countries.csv")
    countries = countries[["Code", "Title", "ParentTitle"]].rename(
        columns={
            "Code": "country_code",
            "Title": "country",
            "ParentTitle": "region",
        }
    )
    merged = merged.merge(countries, on="country_code", how="left")

    merged.to_csv("data/clean_diabetes.csv", index=False)

    print("Rows:", len(merged))
    print("Rows with no country name:", merged["country"].isna().sum())
    print(merged[merged["country"] == "Kenya"].head(3).to_string())


if __name__ == "__main__":
    transform_all()