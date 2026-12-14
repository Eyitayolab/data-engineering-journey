
import pandas as pd

from src.transform import transform_data


def test_valid_work_order():
    df = pd.DataFrame({
        "WorkOrderID": ["WO-1001"],
        "HoursWorked": ["5.5"],
        "DateOpened": ["2026-08-01"],
        "CompletionDate": ["2026-08-05"]
    })

    valid_df, invalid_df = transform_data(df)

    assert len(valid_df) == 1
    assert len(invalid_df) == 0

def test_missing_work_order_id():
    df = pd.DataFrame({
        "WorkOrderID": ["WO-1001", None],
        "HoursWorked": [5.5, 3.0],
        "DateOpened": ["2026-08-01", "2026-08-02"],
        "CompletionDate": ["2026-08-05", None]
    })

    valid_df, invalid_df = transform_data(df)

    assert len(valid_df) == 1
    assert len(invalid_df) == 1

    assert invalid_df.iloc[0]["RejectionReason"] == (
        "Missing or blank WorkOrderID"
    )

def test_duplicate_work_order_ids():
    df = pd.DataFrame({
        "WorkOrderID": [
            "WO-1001",
            " WO-1002 ",
            "WO-1002"
        ],
        "HoursWorked": [5.5, 3.0, 4.0],
        "DateOpened": [
            "2026-08-01",
            "2026-08-02",
            "2026-08-03"
        ],
        "CompletionDate": [
            "2026-08-05",
            None,
            None
        ]
    })

    valid_df, invalid_df = transform_data(df)

    assert len(valid_df) == 1
    assert len(invalid_df) == 2

    assert (
        invalid_df["RejectionReason"]
        == "Duplicate WorkOrderID"
    ).all()

def test_invalid_hours_worked():
    df = pd.DataFrame({
        "WorkOrderID": ["WO-1001", "WO-1002", "WO-1003"],
        "HoursWorked": [5.5, -3, "abc"],
        "DateOpened": ["2026-08-01"] * 3,
        "CompletionDate": ["2026-08-05"] * 3
    })

    valid_df, invalid_df = transform_data(df)

    assert len(valid_df) == 1
    assert len(invalid_df) == 2

    assert set(invalid_df["RejectionReason"]) == {
        "Negative HoursWorked",
        "Invalid HoursWorked text"
    }

def test_completion_before_opening():
    df = pd.DataFrame({
        "WorkOrderID": ["WO-1005"],
        "HoursWorked": [4.0],
        "DateOpened": ["2026-08-10"],
        "CompletionDate": ["2026-08-05"]
    })

    valid_df, invalid_df = transform_data(df)
    assert len(valid_df) == 0
    assert len(invalid_df) == 1
    assert invalid_df.iloc[0]["RejectionReason"] == "CompletionDate before DateOpened"

def test_missing_date_opened():
    df = pd.DataFrame({
        "WorkOrderID": ["WO-1006"],
        "HoursWorked": [3.5],
        "DateOpened": [None],
        "CompletionDate": ["2026-08-08"]
    })

    valid_df, invalid_df = transform_data(df)
    assert len(valid_df) == 0
    assert len(invalid_df) == 1
    assert invalid_df.iloc[0]["RejectionReason"] == "Missing DateOpened"