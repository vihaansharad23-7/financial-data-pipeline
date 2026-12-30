# Financial Data Pipeline

## Project Overview

A Python-based learning project focused on financial data
processing, validation, reconciliation and reporting.

The objective is to apply Python, SQL and Git workflows
to practical financial data scenarios using fictional sample data.

## Implemented Features

### 1. Data Ingestion
- Read invoice records from CSV files.
- Calculate total invoiced amounts.

### 2. Data Validation
- Identify missing invoice amounts.
- Detect invalid numerical values.
- Flag negative amounts for review.
- Identify duplicate invoice IDs.
- Generate a validation summary.

### 3. Client Invoice Summary
- Group invoice amounts by client.
- Calculate client-wise totals.
- Rank clients by invoiced amount.

### 4. Invoice Payment Tracking
- Model invoices using Object-Oriented Programming.
- Validate sample payments.
- Calculate outstanding balances.
- Classify invoice payment statuses.

### 5. Database Integration
- Create SQLite invoices and payments tables.
- Apply primary keys, foreign keys and database constraints.
- Load CSV records into SQLite using Python.
- Skip duplicate IDs during repeated data loads.

### 6. Invoice and Payment Reconciliation
- Reconcile invoices and payments using SQL LEFT JOIN.
- Calculate payments received and outstanding balances.
- Classify invoices as paid, partially paid or unpaid.
- Flag overpaid invoices for review.
- Calculate overall collection rate.

## Technologies and Concepts Used

- Python 3.13
- SQL and SQLite
- Git and GitHub
- uv and virtual environments
- CSV file handling
- Functions and exception handling
- Lists, dictionaries and loops
- Lambda functions and sorting
- Object-Oriented Programming
- Database transactions and constraints
- Parameterised queries and batch processing
- SQL joins and aggregation

## How to Run

From the project root, set up the environment:

```bash
uv sync
```

### Data Ingestion

```bash
uv run python src/financial_data_pipeline/ingestion.py
```

### Data Validation

```bash
uv run python src/financial_data_pipeline/validation.py
```

### Client Invoice Summary

```bash
uv run python src/financial_data_pipeline/client_summary.py
```

### OOP Invoice Payment Tracker

```bash
uv run python src/financial_data_pipeline/invoice_tracker.py
```

### Database Integration and Reconciliation

Run these commands in order:

```bash
uv run python src/financial_data_pipeline/database_setup.py
uv run python src/financial_data_pipeline/database_loader.py
uv run python src/financial_data_pipeline/payment_loader.py
uv run python src/financial_data_pipeline/reconciliation.py
```

## Sample Reconciliation Results

| Metric | Result |
|---|---:|
| Total invoices | 5 |
| Unique clients | 4 |
| Total payment records | 6 |
| Total invoiced amount | INR 650,000 |
| Total payments received | INR 375,000 |
| Total outstanding | INR 275,000 |
| Collection rate | 57.69% |
| Paid invoices | 2 |
| Partially paid invoices | 2 |
| Unpaid invoices | 1 |

The separate validation dataset contains 6 records:
2 valid records and 4 flagged records.

## Current Limitations

- Uses fictional sample data.
- Financial amounts are stored as whole-rupee INR integers.
- Existing invoice and payment IDs are skipped during repeated loads.
- The CSV loaders do not yet integrate comprehensive data validation.
- Processing is organised into separate scripts.
- Automated testing has not yet been implemented.

## Future Development

- Improved data validation and exception reporting.
- Duplicate record comparison and discrepancy tracking.
- Automated financial reporting.
- Statistical analysis.
- Pandas integration.
- Automated testing.
- Unified pipeline execution.

## Project Status

Under active development as part of my Python learning journey.