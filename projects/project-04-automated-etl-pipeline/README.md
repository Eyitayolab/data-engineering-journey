# LiftFlow — Automated ETL Pipeline

## Project Overview

A modular, automated ETL (Extract, Transform, Load) pipeline designed to process service work-order data, enforce data quality standards and load validated records into a PostgreSQL database.

This project applies data engineering principles to a service operations use case, demonstrating how automated data pipelines can improve data reliability, operational reporting and business decision-making.

## Business Problem

Service operations generate work-order data that supports technician performance reporting, service turnaround analysis and operational KPIs.

Missing identifiers, duplicate records, invalid dates and inconsistent labour hours can compromise the accuracy of these reports.

This pipeline addresses these challenges by automating data extraction, validation, transformation and database loading while separating rejected records for investigation.

## Technology Stack

- Python 3.14
- Pandas
- NumPy
- PostgreSQL
- Psycopg2
- Pytest
- Python Logging
- Cron
- Git and GitHub

## Pipeline Architecture

```text
CSV Source
    |
    v
Data Extraction
    |
    v
Transformation and Validation
    |
    +----------------------+
    |                      |
    v                      v
Valid Records        Rejected Records
    |                      |
    v                      v
PostgreSQL           PostgreSQL
Valid Table          Rejection Table
    |                      |
    +----------------------+
              |
              v
     Logging and Monitoring
```

## Key Features

- Modular extraction, transformation and loading components.
- Automated data quality validation.
- Separation of valid and rejected records.
- Rejection reasons for data quality investigation.
- Parameterized SQL queries.
- Duplicate prevention for existing valid work orders.
- Transaction management with commit and rollback.
- Automated data reconciliation.
- Persistent execution logging.
- Scheduled execution using cron.
- Database authentication through PostgreSQL's password file.
- Unit and database integration testing.

## Data Quality Rules

The pipeline validates work-order records against the following conditions:

- Missing or blank work-order identifiers.
- Duplicate work-order identifiers.
- Invalid labour-hour values.
- Negative labour hours.
- Missing or invalid opening dates.
- Invalid completion dates.
- Completion dates occurring before opening dates.

Rejected records are stored separately with their associated rejection reasons.

## Project Structure

```text
project-04-automated-etl-pipeline/
├── data/
│   └── work_orders.csv
├── logs/
├── sql/
│   └── schema.sql
├── src/
│   ├── __init__.py
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── pipeline.py
├── tests/
│   ├── test_transform.py
│   └── test_load.py
├── requirements.txt
└── README.md
```

## Execution Results

| Metric | Result |
|---|---:|
| Source records | 100 |
| Valid records | 97 |
| Rejected records | 3 |
| Data quality rate | 97% |
| Data reconciliation rate | 100% |
| Automated tests passed | 9/9 |

### Rejection Analysis

| Rejection reason | Count |
|---|---:|
| Completion date before opening date | 2 |
| Missing opening date | 1 |

Repeated execution of the unchanged dataset was verified to maintain 97 valid records and 3 rejected records without accumulating duplicate records.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/eyitayolab/data-engineering-journey.git
cd data-engineering-journey/projects/project-04-automated-etl-pipeline
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Create the PostgreSQL database:

```bash
createdb -h localhost -U postgres liftflow_etl_db
```

Initialize the database schema:

```bash
psql -h localhost -U postgres -d liftflow_etl_db -f sql/schema.sql
```

Configure PostgreSQL authentication using a local `.pgpass` file or the `PGPASSWORD` environment variable. Credentials should never be committed to version control.

## Running the Pipeline

Execute the pipeline from the project directory:

```bash
python -m src.pipeline
```

View the execution log:

```bash
tail -n 20 logs/pipeline.log
```

## Automated Scheduling

The pipeline was configured and successfully tested using cron on macOS.

Example daily schedule:

```bash
0 8 * * * cd /absolute/path/to/project && /absolute/path/to/python -m src.pipeline >> logs/cron.log 2>&1
```

Replace the example paths with the appropriate local paths.

The host machine must be awake and PostgreSQL must be available at the scheduled execution time.

## Testing

Run the automated test suite:

```bash
python -m pytest -v
```

The project includes six transformation tests and three database integration tests covering record validation, database loading, duplicate prevention and transaction atomicity.

Database integration tests require a configured PostgreSQL development database.

## Design Decisions and Limitations

- The pipeline processes a local CSV dataset rather than a live operational data source.
- Existing valid work orders are skipped rather than updated.
- The rejected-records table is refreshed during each successful execution.
- Historical rejection records are not retained.
- Some rejected values may have undergone transformation before being quarantined.
- Scheduling is performed locally rather than through a cloud orchestration platform.

These design choices establish a functional batch-processing pipeline while providing a foundation for future improvements.

## Future Enhancements

- Dynamic data ingestion from APIs or operational databases.
- Incremental loading and upsert functionality.
- Historical rejection tracking.
- Cloud-based orchestration and monitoring.

## Author

**Seun Ojo, MBA — Business Analytics**

GitHub: https://github.com/eyitayolab

This project is part of my data engineering portfolio, combining business analytics, service operations knowledge and practical data engineering capabilities.