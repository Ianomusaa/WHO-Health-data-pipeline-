import logging

from pipeline.extract import extract_all
from pipeline.transform import transform_all
from pipeline.load import load_to_sqlite
from pipeline.report import make_report

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

STEPS = [
    ("Extract", extract_all),
    ("Transform", transform_all),
    ("Load", load_to_sqlite),
    ("Report", make_report),
]


def run_pipeline():
    for name, step in STEPS:
        logging.info("Starting step: %s", name)
        try:
            step()
        except Exception:
            logging.exception("Step failed: %s", name)
            raise SystemExit(1)
        logging.info("Finished step: %s", name)
    logging.info("Pipeline complete")


if __name__ == "__main__":
    run_pipeline()