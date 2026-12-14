
import pandas as pd


def transform_data(df):
    """
    Validate work-order data and separate
    valid records from invalid records.
    """

    if "WorkOrderID" not in df.columns:
        raise ValueError(
            "Required column 'WorkOrderID' is missing."
        )

    cleaned_df = df.copy()

    
    # Step 1: Identify missing or blank IDs
    missing_ids = (
        cleaned_df["WorkOrderID"].isna()
        | cleaned_df["WorkOrderID"].astype("string").str.strip().eq("").fillna(False)
    )

    # Step 2: Identify duplicates, excluding missing IDs
    
    normalized_ids = (
        cleaned_df["WorkOrderID"]
        .astype("string")
        .str.strip()
    )

    duplicate_ids = (
        normalized_ids.duplicated(keep=False)
        & ~missing_ids
    )

    print(f"Records with missing or blank IDs: {missing_ids.sum()}")
    print(f"Records with duplicate IDs: {duplicate_ids.sum()}")


    invalid_mask = missing_ids | duplicate_ids

    invalid_df = cleaned_df[invalid_mask].copy()
    invalid_df["RejectionReason"] = "Duplicate WorkOrderID"
    
    invalid_df.loc[
            missing_ids, "RejectionReason"
        ] = "Missing or blank WorkOrderID"
    
    valid_df = cleaned_df[~invalid_mask].copy()

    valid_df["WorkOrderID"] = (
        valid_df["WorkOrderID"]
        .astype("string")
        .str.strip()
    )

    if "HoursWorked" in valid_df.columns:

        original_hours = valid_df["HoursWorked"].copy()

        converted_hours = pd.to_numeric(
            original_hours,
            errors="coerce"
        )

        invalid_text_hours = (
            original_hours.notna()
            & converted_hours.isna()
        )

        print(f"Records with invalid hours text: {invalid_text_hours.sum()}")

        invalid_text_records = valid_df[invalid_text_hours].copy()

        invalid_text_records["RejectionReason"] = "Invalid HoursWorked text"

        invalid_df = pd.concat(
            [invalid_df, invalid_text_records],
            ignore_index=True
        )

        valid_df = valid_df[~invalid_text_hours].copy()

        valid_df["HoursWorked"] = converted_hours.loc[valid_df.index]
        negative_hours = valid_df["HoursWorked"] < 0

        print(f"Records with negative hours: {negative_hours.sum()}")

        negative_records = valid_df[negative_hours].copy()

        negative_records["RejectionReason"] = "Negative HoursWorked"

        invalid_df = pd.concat(
            [invalid_df, negative_records],
            ignore_index=True
        )

        valid_df = valid_df[~negative_hours].copy()

    
    for column in ["DateOpened", "CompletionDate"]:
        if column in valid_df.columns:
            original_dates = valid_df[column].copy()

            converted_dates = pd.to_datetime(
                original_dates,
                errors="coerce"
            )

            invalid_dates = (
                original_dates.notna()
                & converted_dates.isna()
            )

            if column == "DateOpened":
                invalid_dates = invalid_dates | original_dates.isna()

            print(
                f"Records with invalid {column}: "
                f"{invalid_dates.sum()}"
            )

            invalid_date_records = valid_df[invalid_dates].copy()

            invalid_date_records["RejectionReason"] = (
                f"Invalid {column}"
                )

            if column == "DateOpened":
                    missing_opened = original_dates.isna()

                    invalid_date_records.loc[
                        missing_opened, "RejectionReason"
                    ] = "Missing DateOpened"

            invalid_df = pd.concat(
                    [invalid_df, invalid_date_records],
                    ignore_index=True
                )

            valid_df = valid_df[~invalid_dates].copy()

            valid_df[column] = converted_dates.loc[valid_df.index]

    if {"DateOpened", "CompletionDate"}.issubset(valid_df.columns):
        completion_before_opening = (
            valid_df["CompletionDate"] < valid_df["DateOpened"]
        )

        print(
            "Records completed before opening: "
            f"{completion_before_opening.sum()}"
        )

        inconsistent_records = valid_df[
            completion_before_opening
        ].copy()

        inconsistent_records["RejectionReason"] = (
            "CompletionDate before DateOpened"
        )

        invalid_df = pd.concat(
            [invalid_df, inconsistent_records],
            ignore_index=True
        )

        valid_df = valid_df[
            ~completion_before_opening
        ].copy()


    print(f"Valid records: {len(valid_df)}")
    print(f"Invalid records: {len(invalid_df)}")

    return valid_df, invalid_df
