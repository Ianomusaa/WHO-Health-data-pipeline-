# WHO Health Data Pipeline: Diabetes and Hypertension

![Refresh WHO data](https://github.com/Ianomusaa/WHO-Health-data-pipeline-/actions/workflows/refresh.yml/badge.svg)

An automated Python pipeline that downloads public health data from the
WHO Global Health Observatory, cleans it, stores it in SQLite, and
generates charts comparing diabetes and hypertension across East Africa.

## What it shows

- How common diabetes and hypertension are in Kenya, Uganda, Tanzania,
  Ethiopia, and Rwanda
- The **care gap**: of adults with hypertension, how many are diagnosed,
  treated, and have it under control (Kenya, 2019: 39.5% diagnosed,
  15.8% treated, 6.2% controlled)

![Kenya hypertension care gap](reports/kenya_hypertension_gap.png)
![Hypertension comparison](reports/hypertension_comparison.png)
![Diabetes prevalence trend](reports/diabetes_prevalence_trend.png)

In Kenya in 2019, 39.5% of adults with hypertension were diagnosed, 15.8% were treated, and only 6.2% had it controlled. The biggest drop is between diagnosis and treatment. Across the five countries, Kenya has the highest diagnosis rate, Uganda has the highest treatment (18.4%) and control (7.6%), and Rwanda is lowest on all three. Control is under 8% everywhere. For diabetes, Kenya's prevalence in 2022 was 7.2%, with 22.6% treatment coverage.

## How it works

Extract (WHO GHO API) -> Transform (pandas) -> Load (SQLite) -> Report (matplotlib)

| Step | File | What it does |
|------|------|--------------|
| Extract | pipeline/extract.py | Downloads indicators and country names from the WHO API |
| Transform | pipeline/transform.py | Keeps country-level rows, cleans columns, joins indicators |
| Load | pipeline/load.py | Writes clean tables to SQLite |
| Report | pipeline/report.py | Saves charts to reports/ |

## Run it

    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

## Data

Source: WHO Global Health Observatory (age-standardized estimates).
Diabetes covers adults 30+, 1990-2022. Hypertension covers adults 30-79,
1990-2019. These are modelled estimates with uncertainty ranges, not
direct counts.

## Author

Ian Mutisya