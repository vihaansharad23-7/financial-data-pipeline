# Financial Data Pipeline

## Project Overview

A Python-based learning project focused on financial data
processing, validation and reporting.

The objective is to apply Python fundamentals and Git workflows
to practical financial data scenarios using sample invoice data.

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
- Generate a financial summary.

## Technologies and Concepts Used

- Python 3.13
- Git and GitHub
- uv and virtual environments
- CSV file handling
- Functions and exception handling
- Lists, dictionaries and loops
- Lambda functions and sorting

## How to Run

From the project root directory, set up the environment:

```bash
uv sync
```

Run data ingestion:

```bash
uv run python src/financial_data_pipeline/ingestion.py
```

Run data validation:

```bash
uv run python src/financial_data_pipeline/validation.py
```

Run the client invoice summary:

```bash
uv run python src/financial_data_pipeline/client_summary.py
```

## Sample Results

| Metric | Result |
|---|---:|
| Invoice records ingested | 5 |
| Total invoiced amount | INR 650,000 |
| Unique clients | 4 |
| Highest invoiced client | ABC Technologies |

The separate validation dataset contains 6 records:
2 valid records and 4 flagged records.

## Future Development

- Invoice and payment reconciliation
- SQL database integration
- Financial analytics and reporting
- Automated testing
- Improved data validation

## Project Status

Under active development as part of my Python learning journey.
The current implementation uses fictional sample data,
individual processing scripts and whole-rupee INR amounts.