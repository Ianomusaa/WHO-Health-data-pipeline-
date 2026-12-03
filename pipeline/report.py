import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "data/health.db"
COUNTRIES = ["KEN", "UGA", "TZA", "ETH", "RWA"]
FUNNEL_COLUMNS = [
    "hypertension_diagnosis",
    "hypertension_treatment",
    "hypertension_control",
]
FUNNEL_LABELS = ["Diagnosed", "Treated", "Controlled"]


def load_data(table, columns):
    """Read both-sexes rows for the chosen countries from one table."""
    placeholders = ",".join("?" for _ in COUNTRIES)
    column_list = ", ".join(columns)
    query = f"""
        SELECT country_code, country, year, {column_list}
        FROM {table}
        WHERE sex = 'Both sexes' AND country_code IN ({placeholders})
        ORDER BY year
    """
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn, params=COUNTRIES)


def plot_prevalence_trend(df, column, title, filename):
    """Line chart: a prevalence column over time for each country."""
    plt.figure(figsize=(9, 5))
    for code in COUNTRIES:
        subset = df[df["country_code"] == code]
        plt.plot(subset["year"], subset[column], label=subset["country"].iloc[0])
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Prevalence (%)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()


def plot_diabetes_treatment_latest(df):
    """Bar chart: diabetes treatment coverage in the latest year."""
    latest_year = df["year"].max()
    latest = df[df["year"] == latest_year].sort_values("diabetes_treatment")
    plt.figure(figsize=(8, 5))
    plt.barh(latest["country"], latest["diabetes_treatment"])
    plt.title(f"Diabetes treatment coverage, adults 30+ ({latest_year})")
    plt.xlabel("Treatment coverage (%)")
    plt.tight_layout()
    plt.savefig("reports/diabetes_treatment_latest.png", dpi=150)
    plt.close()


def plot_kenya_funnel(df):
    """Bar chart: Kenya's hypertension diagnosed / treated / controlled."""
    latest_year = df["year"].max()
    row = df[(df["country_code"] == "KEN") & (df["year"] == latest_year)].iloc[0]
    values = []
    for column in FUNNEL_COLUMNS:
        values.append(row[column])

    plt.figure(figsize=(7, 5))
    bars = plt.bar(FUNNEL_LABELS, values)
    for bar, value in zip(bars, values):
        plt.text(bar.get_x() + bar.get_width() / 2, value + 0.5,
                 f"{value:.1f}%", ha="center")
    plt.title(f"Kenya: hypertension care gap, adults 30-79 ({latest_year})")
    plt.ylabel("Coverage (%)")
    plt.ylim(0, max(values) + 10)
    plt.tight_layout()
    plt.savefig("reports/kenya_hypertension_gap.png", dpi=150)
    plt.close()


def plot_hypertension_comparison(df):
    """Grouped bars: diagnosed / treated / controlled for each country."""
    latest_year = df["year"].max()
    latest = df[df["year"] == latest_year].set_index("country")
    chart_data = latest[FUNNEL_COLUMNS]
    chart_data.columns = FUNNEL_LABELS
    chart_data.plot(kind="bar", figsize=(9, 5))
    plt.title(f"Hypertension care gap by country, adults 30-79 ({latest_year})")
    plt.ylabel("Coverage (%)")
    plt.xlabel("")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("reports/hypertension_comparison.png", dpi=150)
    plt.close()


def make_report():
    diabetes = load_data("diabetes", ["diabetes_prevalence", "diabetes_treatment"])
    plot_prevalence_trend(
        diabetes,
        "diabetes_prevalence",
        "Diabetes prevalence, adults 30+ (age-standardized)",
        "reports/diabetes_prevalence_trend.png",
    )
    plot_diabetes_treatment_latest(diabetes)

    hypertension = load_data(
        "hypertension", ["hypertension_prevalence"] + FUNNEL_COLUMNS
    )
    plot_prevalence_trend(
        hypertension,
        "hypertension_prevalence",
        "Hypertension prevalence, adults 30-79 (age-standardized)",
        "reports/hypertension_prevalence_trend.png",
    )
    plot_kenya_funnel(hypertension)
    plot_hypertension_comparison(hypertension)
    print("Charts saved to reports/")


if __name__ == "__main__":
    make_report()