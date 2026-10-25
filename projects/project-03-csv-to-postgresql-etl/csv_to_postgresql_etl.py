import os
from pathlib import Path

import psycopg
import pandas as pd
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path, override=True)


def connect_to_database():
    connection = psycopg.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )

    print("Successfully connected to PostgreSQL!")
    return connection


def load_csv():
    file_path = Path(__file__).resolve().parent / "data" / "liftflow_work_orders_clean.csv"

    df = pd.read_csv(file_path)

    print("Duplicate WorkOrderIDs:", df["WorkOrderID"].duplicated().sum())
    print("Missing WorkOrderIDs:", df["WorkOrderID"].isna().sum())

    df["DateOpened"] = pd.to_datetime(df["DateOpened"], errors="coerce")
    df["CompletionDate"] = pd.to_datetime(df["CompletionDate"], errors="coerce")

    print("CSV loaded successfully!")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values per column:")
    print(df.isnull().sum())
    
    return df

def insert_records(connection, records):
    query = """
        INSERT INTO work_orders (
            WorkOrderID,
            DateOpened,
            Branch,
            Customer,
            Technician,
            EquipmentType,
            Priority,
            Status,
            HoursWorked,
            CompletionDate
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (WorkOrderID) DO NOTHING
    """

    with connection.cursor() as cursor:
        cursor.executemany(query, records)
        print(f"Processed {len(records)} records for insertion.")

    connection.commit()

def main():
    df = load_csv()
    records = prepare_data(df)

    with connect_to_database() as connection:
        insert_records(connection, records)

def prepare_data(df):
    records = []

    for row in df.itertuples(index=False, name=None):
        cleaned_row = []

        for value in row:
            if pd.isna(value):
                cleaned_row.append(None)
            elif isinstance(value, pd.Timestamp):
                cleaned_row.append(value.date())
            else:
                cleaned_row.append(value)

        records.append(tuple(cleaned_row))

    print(f"Prepared {len(records)} records for PostgreSQL.")
    return records




if __name__ == "__main__":
    main()