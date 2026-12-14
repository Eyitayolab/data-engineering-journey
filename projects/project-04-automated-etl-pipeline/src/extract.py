
from pathlib import Path
import pandas as pd


def extract_data(file_path):
    """
    Read a CSV file and return a Pandas DataFrame.
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(
            f"CSV file not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    print(f"Extracted {len(df)} records from CSV.")

    return df
