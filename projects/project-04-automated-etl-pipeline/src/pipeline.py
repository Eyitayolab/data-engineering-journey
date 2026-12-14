from multiprocessing.dummy import connection
from pathlib import Path
import logging

from src.extract import extract_data
from src.transform import transform_data
from src.load import (
    connect_to_database,
    load_valid_records,
    load_rejected_records
)
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_FILE = BASE_DIR / "data" / "work_orders.csv"

def run_pipeline():

    logging.info("Starting ETL pipeline...")

    # Extract
    raw_df = extract_data(DATA_FILE)

    # Transform
    valid_df, invalid_df = transform_data(raw_df)

    logging.info(f"Total extracted: {len(raw_df)}")
    logging.info(f"Valid records: {len(valid_df)}")
    logging.info(f"Rejected records: {len(invalid_df)}")

    # Data reconciliation
    if len(raw_df) != len(valid_df) + len(invalid_df):
        raise ValueError("Data reconciliation failed.")

    # Connect to PostgreSQL
    connection = connect_to_database()

    try:
        # Load valid records
        valid_count = load_valid_records(
            valid_df, connection
        )

        # Refresh rejected records
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM rejected_work_orders")

        rejected_count = load_rejected_records(
            invalid_df, connection
        )

        # Commit both operations
        connection.commit()

        skipped_count = len(valid_df) - valid_count

        logging.info(f"Valid records inserted: {valid_count}")
        logging.info(f"Existing records skipped: {skipped_count}")
        logging.info(f"Rejected records inserted: {rejected_count}")

        logging.info("ETL pipeline completed successfully.")

    except Exception:
        connection.rollback()
        logging.exception("ETL pipeline failed. Transaction rolled back.")

    finally:
        connection.close()

LOG_FILE = BASE_DIR / "logs" / "pipeline.log"

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
LOG_FILE = BASE_DIR / "logs" / "pipeline.log"

LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)    
if __name__ == "__main__":
    run_pipeline()