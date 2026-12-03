import pandas as pd

DATASETS = {
    "diabetes": {
        "diabetes_prevalence": "data/raw_NCD_DIABETES_PREVALENCE_AGESTD.csv",
        "diabetes_treatment": "data/raw_NCD_DIABETES_TREATMENT_AGESTD.csv",
    },
    "hypertension": {
        "hypertension_prevalence": "data/raw_NCD_HYP_PREVALENCE_A.csv",
        "hypertension_diagnosis": "data/raw_NCD_HYP_DIAGNOSIS_A.csv",
        "hypertension_treatment": "data/raw_NCD_HYP_TREATMENT_A.csv",
        "hypertension_control": "data/raw_NCD_HYP_CONTROL_A.csv",
    },
}

SEX_LABELS = {
    "SEX_BTSX": "Both sexes",
    "SEX_MLE": "Male",
    "SEX_FMLE": "Female",
}

KEYS = ["country_code", "year", "sex"]


def clean_indicator(path, name):
    """Keep country-level rows (ages 30+ where split by age) and tidy columns."""
    df = pd.read_csv(path)
    df = df[df["SpatialDimType"] == "COUNTRY"]
    if df["Dim2"].notna().any():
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


def load_countries():
    countries = pd.read_csv("data/raw_countries.csv")
    countries = countries[["Code", "Title", "ParentTitle"]].rename(
        columns={
            "Code": "country_code",
            "Title": "country",
            "ParentTitle": "region",
        }
    )
    return countries


def transform_dataset(dataset_name, files, countries):
    """Clean every indicator in one dataset, join them, add country names."""
    frames = []
    for name, path in files.items():
        frames.append(clean_indicator(path, name))

    merged = frames[0]
    for frame in frames[1:]:
        merged = merged.merge(frame, on=KEYS, how="left")

    merged = merged.merge(countries, on="country_code", how="left")
    merged.to_csv(f"data/clean_{dataset_name}.csv", index=False)

    print("=====", dataset_name)
    print("Rows:", len(merged))
    print("Rows with no country name:", merged["country"].isna().sum())
    print("Duplicate keys:", merged.duplicated(subset=KEYS).sum())
    kenya = merged[
        (merged["country_code"] == "KEN") & (merged["sex"] == "Both sexes")
    ].sort_values("year")
    shown = [c for c in kenya.columns if not c.endswith(("_low", "_high"))]
    print(kenya[shown].tail(1).to_string())
    return merged


def transform_all():
    countries = load_countries()
    for dataset_name, files in DATASETS.items():
        transform_dataset(dataset_name, files, countries)


if __name__ == "__main__":
    transform_all()