# Financial Data Aggregator

## Overview

The Financial Data Aggregator is a Python-based data engineering project that simulates a real-world financial data pipeline.

The application ingests customer information from multiple data sources (CSV and JSON), validates data quality, aggregates records into unified customer profiles, calculates financial metrics, assigns customer risk scores, and generates business-ready reports.

---

## Features

- Load CSV and JSON datasets
- Validate transaction records
- Validate customer and credit profile data
- Cross-file validation using user IDs
- Aggregate customer information
- Calculate monthly spending
- Calculate debt-to-income (DTI) ratio
- Assign customer risk scores
- Generate customer reports
- Generate validation reports

---

## Technologies

- Python
- JSON
- CSV
- Dictionaries
- Data Validation
- Data Aggregation
- Business Rules

---

## Project Structure

```
financial-data-aggregator/

├── data/
├── reports/
├── src/
│   ├── loader.py
│   ├── validator.py
│   ├── aggregator.py
│   ├── metrics.py
│   ├── generate_sample_data.py
│   └── main.py
├── tests/
└── README.md
```

---

## Pipeline

```
Generate Sample Data
        ↓
Load Data
        ↓
Validate Data
        ↓
Aggregate Customer Profiles
        ↓
Calculate Financial Metrics
        ↓
Assign Risk Scores
        ↓
Generate Reports
```

---

## Output

The project generates two reports.

### customer_profiles.json

Contains:

- Customer information
- Transactions
- Monthly spending
- Debt-to-income ratio
- Risk score

### validation_report.json

Contains:

- Validation summary
- Transaction errors
- Credit profile errors
- User profile errors

---

## Future Improvements

- PostgreSQL integration
- REST API ingestion
- Docker support
- Logging
- Unit testing
- Dashboard visualization