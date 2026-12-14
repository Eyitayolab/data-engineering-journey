import os
import psycopg2
import pandas as pd


def connect_to_database():
    return psycopg2.connect(
        host="localhost",
        port=5432,
        dbname="liftflow_etl_db",
        user="postgres"
    )


def load_valid_records(valid_df, connection):
    """
    Load validated work orders into PostgreSQL.
    """

    insert_query = """
        INSERT INTO valid_work_orders (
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

    columns = [
        "WorkOrderID",
        "DateOpened",
        "Branch",
        "Customer",
        "Technician",
        "EquipmentType",
        "Priority",
        "Status",
        "HoursWorked",
        "CompletionDate"
    ]

    inserted_count = 0

    with connection.cursor() as cursor:
        for row in valid_df[columns].itertuples(
            index=False, name=None
        ):
            values = tuple(
                None if pd.isna(value) else value
                for value in row
            )

            cursor.execute(insert_query, values)

            inserted_count += cursor.rowcount

    return inserted_count


def load_rejected_records(invalid_df, connection):
    """
    Load rejected work orders into the quarantine table.
    """

    insert_query = """
        INSERT INTO rejected_work_orders (
            WorkOrderID,
            DateOpened,
            Branch,
            Customer,
            Technician,
            EquipmentType,
            Priority,
            Status,
            HoursWorked,
            CompletionDate,
            RejectionReason
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    columns = [
        "WorkOrderID",
        "DateOpened",
        "Branch",
        "Customer",
        "Technician",
        "EquipmentType",
        "Priority",
        "Status",
        "HoursWorked",
        "CompletionDate",
        "RejectionReason"
    ]

    inserted_count = 0

    with connection.cursor() as cursor:
        for row in invalid_df[columns].itertuples(
            index=False, name=None
        ):
            values = tuple(
                None if pd.isna(value) else str(value)
                for value in row
            )

            cursor.execute(insert_query, values)

            inserted_count += cursor.rowcount

    return inserted_count