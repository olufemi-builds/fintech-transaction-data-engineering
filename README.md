# FinTech Transaction Data Engineering Platform

An end-to-end data engineering portfolio project built with Microsoft Fabric, PySpark, SQL and Power BI.

This project demonstrates how synthetic financial transaction data can move through a Bronze, Silver and Gold Lakehouse architecture, undergo data quality validation, and become ready for business intelligence and reporting.

The project covers data ingestion, transformation, validation, rejected-record handling, dimensional modelling and Power BI analytics.

> This is an independent learning and portfolio project using synthetic financial data. It is not affiliated with any bank or financial services provider. No real customer or financial records are used.

## Project Overview

The simulated platform processes customer, account, merchant, transaction and payment event data.

The engineering workflow includes:

- Bronze, Silver and Gold Lakehouse architecture.
- Data ingestion using Microsoft Fabric Data Pipelines.
- Data transformation using PySpark.
- SQL-based data validation.
- Rejected-record identification and separation.
- Delta table creation.
- Gold dimensional modelling.
- Power BI semantic modelling and reporting.

## Data Quality Results

The project started with 10,000 synthetic transaction records.

After validation, the results were:

| Metric | Result |
|---|---:|
| Source transactions | 10,000 |
| Valid transactions | 9,920 |
| Rejected transactions | 80 |
| Validity rate | 99.2% |
| Rejection rate | 0.8% |

### Rejection Breakdown

| Rejection reason | Records |
|---|---:|
| Invalid account reference | 20 |
| Invalid transaction amount | 20 |
| Invalid transaction status | 20 |
| Missing transaction ID | 20 |
| Total rejected | 80 |

All 10,000 source transactions were accounted for.

### Silver Data Validation

The following checks were performed:

| Validation check | Result |
|---|---:|
| Total valid records | 9,920 |
| Distinct transaction IDs | 9,920 |
| Missing transaction IDs | 0 |
| Missing amounts | 0 |
| Missing account IDs | 0 |
| Missing customer IDs | 0 |
| Unmatched customer references | 0 |
| Unmatched account references | 0 |
| Unmatched merchant references | 0 |

The validated transaction data contained:

| Metric | Result |
|---|---:|
| Total transaction amount | ₦80,703,040.99 |
| Average transaction amount | ₦8,135.39 |
| Currency | NGN |

These figures describe the validated transaction dataset, not business revenue.

## Architecture

```text
Synthetic CSV Source Data
          |
          v
Microsoft Fabric Data Pipelines
          |
          v
BRONZE LAYER
Raw source data
          |
          v
SILVER LAYER
PySpark transformation
Data quality validation
          |
          +-------------------------+
          |                         |
          v                         v
Valid Transactions           Rejected Transactions
9,920 records                80 records
          |                         |
          v                         v
GOLD LAYER                 Rejection Records
Delta Tables
          |
          v
Dimensional Data Model
          |
          +-----------------------------+
          |              |              |
          v              v              v
  dim_customers    dim_accounts    dim_merchants
          |              |              |
          +--------------+--------------+
                         |
                         v
                fact_transactions
                         |
                         v
              Power BI Semantic Model
                         |
                         v
                 Power BI Report
```

## Gold Dimensional Model

The Gold layer contains one fact table and three dimension tables.

| Gold table | Description | Rows |
|---|---|---:|
| fact_transactions | Transaction records | 9,920 |
| dim_customers | Customer information | 500 |
| dim_accounts | Account information | 700 |
| dim_merchants | Merchant information | 150 |

### Fact Table

`fact_transactions`

Contains:

- transaction_id
- customer_id
- account_id
- merchant_id
- transaction_date
- transaction_type
- amount
- currency
- status
- channel
- created_at

### Dimension Tables

`dim_customers`

- customer_id
- customer_name
- customer_segment
- customer_state
- registration_date
- status

`dim_accounts`

- account_id
- customer_id
- account_type
- currency
- account_status
- opened_date

`dim_merchants`

- merchant_id
- merchant_name
- merchant_category
- state
- status

## Power BI Reporting

A Direct Lake semantic model was created in Power BI Service using the Gold tables.

The model contains three active one-to-many relationships:

| Dimension | Fact table |
|---|---|
| dim_customers[customer_id] | fact_transactions[customer_id] |
| dim_accounts[account_id] | fact_transactions[account_id] |
| dim_merchants[merchant_id] | fact_transactions[merchant_id] |

### Dashboard Preview

The report focuses on four business questions:

1. What is the overall transaction volume and value?
2. How does transaction activity change over time?
3. What is the breakdown of transaction statuses?
4. Which merchants contribute the most transaction value?

The report includes:

- Total transactions
- Total transaction value
- Average transaction value
- Failed transactions
- Unique customers
- Unique merchants
- Monthly transaction trend
- Transaction status breakdown
- Transaction value by merchant

![FinTech Power BI Dashboard](02_powerbi_fintech_dashboard.png)

The dashboard screenshot shows the Power BI report built from the project's Gold layer.

### DAX Measures

The measures used in the report are documented in:

`powerbi/measures.dax`

## Technology Stack

| Technology | Purpose |
|---|---|
| Microsoft Fabric | Data engineering platform |
| OneLake | Data storage |
| Fabric Lakehouse | Bronze, Silver and Gold layers |
| Data Pipelines | Data ingestion |
| PySpark | Data transformation |
| Delta Lake | Table storage |
| SQL | Data validation and querying |
| Power BI Service | Semantic modelling and reporting |
| DAX | Analytical measures |
| GitHub | Version control and project documentation |

## Repository Structure

```text
fintech-transaction-data-engineering/
│
├── README.md
│
├── 01_architecture_mockup.png
├── 02_powerbi_fintech_dashboard.png
│
├── transactions.csv
├── customers.csv
├── accounts.csv
├── merchants.csv
├── payment_events.csv
│
├── docs/
│   └── data_quality_results.md
│
├── notebooks/
│   └── 04_gold_model.py
│
├── sql/
│   └── 01_silver_validation.sql
│
└── powerbi/
    ├── semantic_model.md
    └── measures.dax
```

The Python source file documents the Gold modelling logic executed in Microsoft Fabric. The Fabric notebook and Lakehouse provide the execution environment.

## How to Explore the Project

You can use this repository to study and build your own data engineering project.

Suggested learning sequence:

1. Explore the synthetic CSV source files.
2. Understand the Bronze, Silver and Gold architecture.
3. Review the PySpark transformation and validation logic.
4. Examine the rejected transaction records and rejection reasons.
5. Review the SQL validation queries.
6. Study the Gold fact and dimension tables.
7. Explore the Power BI semantic model and DAX measures.
8. Build your own Power BI report using the Gold tables.

You can adapt the project to practise data ingestion, data quality checks, dimensional modelling and business intelligence.

## Future Development

Further development areas include:

- Dedicated date dimension.
- Payment event modelling.
- Transaction channel analysis.
- Customer segmentation analysis.
- Pipeline orchestration and monitoring.
- Incremental data processing.
- Automated data quality testing.
- Deployment and CI/CD practices.

## Disclaimer

This project uses synthetic financial data for educational and portfolio demonstration purposes.

It does not represent a real financial institution, payment provider or production financial system.
