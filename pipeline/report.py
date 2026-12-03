import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DB_PATH = "data/health.db"
COUNTRIES = ["KEN", "UGA", "TZA", "ETH", "RWA"]


def load_data():
    """Read country-level, both-sexes data for the chosen countries."""
    placeholders = ",".join("?" for _ in COUNTRIES)
    query = f"""
        SELECT country_code, country, year,
               diabetes_prevalence, diabetes_treatment
        FROM diabetes
        WHERE sex = 'Both sexes' AND country_code IN ({placeholders})
        ORDER BY year
    """
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql_query(query, conn, params=COUNTRIES)


def plot_prevalence_trend(df):
    """Line chart: diabetes prevalence over time per country."""
    plt.figure(figsize=(9, 5))
    for code in COUNTRIES:
        subset = df[df["country_code"] == code]
        plt.plot(subset["year"], subset["diabetes_prevalence"],
                 label=subset["country"].iloc[0])
    plt.title("Diabetes prevalence, adults 30+ (age-standardized)")
    plt.xlabel("Year")
    plt.ylabel("Prevalence (%)")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("reports/prevalence_trend.png", dpi=150)
    plt.close()


def plot_treatment_latest(df):
    """Bar chart: treatment coverage in the latest year per country."""
    latest_year = df["year"].max()
    latest = df[df["year"] == latest_year].sort_values("diabetes_treatment")
    plt.figure(figsize=(8, 5))
    plt.barh(latest["country"], latest["diabetes_treatment"])
    plt.title(f"Diabetes treatment coverage, adults 30+ ({latest_year})")
    plt.xlabel("Treatment coverage (%)")
    plt.tight_layout()
    plt.savefig("reports/treatment_latest.png", dpi=150)
    plt.close()


def make_report():
    df = load_data()
    plot_prevalence_trend(df)
    plot_treatment_latest(df)
    print("Charts saved to reports/")


if __name__ == "__main__":
    make_report()