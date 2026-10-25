# Project 03 — CSV to PostgreSQL ETL Pipeline

## Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline using Python, Pandas, and PostgreSQL.

The pipeline reads a cleaned service operations CSV dataset, prepares the data for database insertion, and loads it into a PostgreSQL table.

## Technologies Used

- Python
- Pandas
- PostgreSQL
- Psycopg
- python-dotenv
- SQL
- Git and GitHub

## ETL Process

**1. Extract**

Read 100 service work-order records from a CSV file using Pandas.

**2. Transform**

- Convert date columns into appropriate date formats.
- Handle missing values by converting them to database-compatible NULL values.
- Validate work-order identifiers for missing values and duplicates.
- Prepare records for PostgreSQL insertion.

**3. Load**

- Connect securely to PostgreSQL using environment variables.
- Insert records into the `work_orders` table.
- Prevent duplicate inserts using `ON CONFLICT DO NOTHING`.

## Results

- Successfully loaded 100 work-order records into PostgreSQL.
- Verified the database record count using SQL.
- Confirmed correct storage of dates, numeric values, and missing values.
- Reran the pipeline and verified that the record count remained at 100.

## Project Structure

```text
project-03-csv-to-postgresql-etl/
├── csv_to_postgresql_etl.py
├── data/
│   └── liftflow_work_orders_clean.csv
├── sql/
│   └── create_tables.sql
├── .env.example
├── requirements.txt
└── README.md
```

## How to Run

**1. Install dependencies**

From the Project 3 directory:

```bash
pip install -r requirements.txt
```

**2. Configure PostgreSQL**

Create a PostgreSQL database named `liftflow_db`.

Copy `.env.example` to `.env` and update the database credentials.

**3. Create the database table**

```bash
psql -h localhost -U postgres -d liftflow_db -f sql/create_tables.sql
```

**4. Execute the pipeline**

```bash
python csv_to_postgresql_etl.py
```

**5. Verify the loaded data**

```sql
SELECT COUNT(*) FROM work_orders;
```

Expected result: 100 records.

## Key Learning Outcomes

This project strengthened my practical understanding of ETL development, relational databases, SQL table design, Python database connectivity, missing-value handling, data validation, and repeatable data-loading processes.

## Future Improvements

- Add automated tests.
- Introduce logging and error reporting.
- Support incremental data loading and updates.
- Implement more advanced data-quality checks.
