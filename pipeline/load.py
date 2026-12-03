import sqlite3
import pandas as pd

DB_PATH = "data/health.db"
CLEAN_CSV = "data/clean_diabetes.csv"


def load_to_sqlite():
    """Load the clean diabetes table into a SQLite database."""
    df = pd.read_csv(CLEAN_CSV)

    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("diabetes", conn, if_exists="replace", index=False)

        total = conn.execute("SELECT COUNT(*) FROM diabetes").fetchone()[0]
        print("Rows in database:", total)

        query = """
            SELECT year, diabetes_prevalence, diabetes_treatment
            FROM diabetes
            WHERE country_code = 'KEN' AND sex = 'Both sexes'
            ORDER BY year DESC
            LIMIT 3
        """
        for row in conn.execute(query):
            print(row)


if __name__ == "__main__":
    load_to_sqlite()