import sqlite3
import pandas as pd

DB_PATH = "data/health.db"
TABLES = ["diabetes", "hypertension"]


def load_to_sqlite():
    """Load each clean table into the SQLite database."""
    with sqlite3.connect(DB_PATH) as conn:
        for table in TABLES:
            df = pd.read_csv(f"data/clean_{table}.csv")
            df.to_sql(table, conn, if_exists="replace", index=False)
            total = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
            print(f"Rows in {table} table:", total)


if __name__ == "__main__":
    load_to_sqlite()