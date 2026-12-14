import pandas as pd
import pytest
import psycopg2

from src.load import (
    connect_to_database,
    load_valid_records,
    load_rejected_records
)


def test_load_valid_records():

    df = pd.DataFrame({
        "WorkOrderID": ["TEST-WO-001", "TEST-WO-002"],
        "DateOpened": ["2026-08-01", "2026-08-02"],
        "Branch": ["Kelowna", "Vernon"],
        "Customer": ["Test Customer A", "Test Customer B"],
        "Technician": ["Test Tech A", "Test Tech B"],
        "EquipmentType": ["Forklift", "Reach Truck"],
        "Priority": ["low", "high"],
        "Status": ["completed", "in progress"],
        "HoursWorked": [5.5, 3.0],
        "CompletionDate": ["2026-08-05", None]
    })

    connection = connect_to_database()

    cleanup_query = """
        DELETE FROM valid_work_orders
        WHERE WorkOrderID IN ('TEST-WO-001', 'TEST-WO-002')
    """

    try:
        with connection.cursor() as cursor:
            cursor.execute(cleanup_query)

        connection.commit()

        inserted_count = load_valid_records(df, connection)

        assert inserted_count == 2

        connection.commit()

        repeated_count = load_valid_records(df, connection)

        assert repeated_count == 0

        connection.commit()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM valid_work_orders
                WHERE WorkOrderID IN (
                    'TEST-WO-001', 'TEST-WO-002'
                )
            """)

            count = cursor.fetchone()[0]

        assert count == 2

    finally:
        try:
            connection.rollback()

            with connection.cursor() as cursor:
                cursor.execute(cleanup_query)

            connection.commit()

        finally:
            connection.close()


def test_load_rejected_records():

    df = pd.DataFrame({
        "WorkOrderID": ["TEST-REJECT-001"],
        "DateOpened": ["2026-08-01"],
        "Branch": ["Kelowna"],
        "Customer": ["Test Customer"],
        "Technician": ["Test Technician"],
        "EquipmentType": ["Forklift"],
        "Priority": ["high"],
        "Status": ["completed"],
        "HoursWorked": ["invalid"],
        "CompletionDate": ["2026-08-05"],
        "RejectionReason": ["Invalid HoursWorked"]
    })

    connection = connect_to_database()

    cleanup_query = """
        DELETE FROM rejected_work_orders
        WHERE WorkOrderID = %s
    """

    try:
        with connection.cursor() as cursor:
            cursor.execute(
                cleanup_query, ("TEST-REJECT-001",)
            )

        connection.commit()

        inserted_count = load_rejected_records(df, connection)

        assert inserted_count == 1

        connection.commit()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT HoursWorked, RejectionReason
                FROM rejected_work_orders
                WHERE WorkOrderID = %s
            """, ("TEST-REJECT-001",))

            records = cursor.fetchall()

        assert records == [
            ("invalid", "Invalid HoursWorked")
        ]

    finally:
        try:
            connection.rollback()

            with connection.cursor() as cursor:
                cursor.execute(
                    cleanup_query, ("TEST-REJECT-001",)
                )

            connection.commit()

        finally:
            connection.close()

def test_transaction_atomicity():

    valid_df = pd.DataFrame({
        "WorkOrderID": ["TEST-ATOMIC-001"],
        "DateOpened": ["2026-08-01"],
        "Branch": ["Kelowna"],
        "Customer": ["Test Customer"],
        "Technician": ["Test Technician"],
        "EquipmentType": ["Forklift"],
        "Priority": ["high"],
        "Status": ["completed"],
        "HoursWorked": [5.0],
        "CompletionDate": ["2026-08-05"]
    })

    invalid_df = valid_df.copy()
    invalid_df["RejectionReason"] = None

    connection = connect_to_database()

    try:
        inserted_count = load_valid_records(
            valid_df, connection
        )

        assert inserted_count == 1

        with pytest.raises(
            psycopg2.errors.NotNullViolation
        ):
            load_rejected_records(
                invalid_df, connection
            )

        connection.rollback()

        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM valid_work_orders
                WHERE WorkOrderID = %s
            """, ("TEST-ATOMIC-001",))

            assert cursor.fetchone()[0] == 0

            cursor.execute("""
                SELECT COUNT(*)
                FROM rejected_work_orders
                WHERE WorkOrderID = %s
            """, ("TEST-ATOMIC-001",))

            assert cursor.fetchone()[0] == 0

    finally:
        try:
            connection.rollback()

            with connection.cursor() as cursor:
                cursor.execute("""
                    DELETE FROM valid_work_orders
                    WHERE WorkOrderID = %s
                """, ("TEST-ATOMIC-001",))

                cursor.execute("""
                    DELETE FROM rejected_work_orders
                    WHERE WorkOrderID = %s
                """, ("TEST-ATOMIC-001",))

            connection.commit()

        finally:
            connection.close()