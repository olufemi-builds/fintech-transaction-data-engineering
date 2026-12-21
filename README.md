# FinTech Transaction Data Engineering Platform

An end-to-end data engineering portfolio project built with **Microsoft Fabric, PySpark, SQL and Power BI**.

Synthetic financial transactions move through a Bronze, Silver and Gold Lakehouse, pass data quality validation, and end up in a dimensional model that powers a Power BI report.

> **Note:** This is an independent learning and portfolio project using synthetic financial data. It is not affiliated with any bank or financial services provider. No real customer or financial records are used.

![Architecture](01_architecture_diagram.png)

## Key Results

| Metric | Result |
|---|---:|
| Source transactions | 10,000 |
| Valid transactions | 9,920 |
| Rejected transactions | 80 |
| Total validated transaction amount | ₦80,703,040.99 |
| Average transaction amount | ₦8,135.39 |
| Gold tables | 1 fact, 3 dimensions |
| Power BI relationships | 3 active, one-to-many |

Every one of the 10,000 source transactions is accounted for: 9,920 went to the Gold layer and 80 were separated as rejected records with a reason.

## What This Project Covers

- Bronze, Silver and Gold Lakehouse architecture
- Data ingestion with Microsoft Fabric Data Pipelines
- Data transformation with PySpark
- SQL-based data validation
- Rejected-record identification and separation
- Delta table creation
- Gold dimensional modelling
- Power BI semantic modelling and reporting with DAX

## Dashboard

![FinTech Power BI Dashboard](02_powerbi_fintech_dashboard.png)

The report answers four business questions:

1. What is the overall transaction volume and value?
2. How does transaction activity change over time?
3. What is the breakdown of transaction statuses?
4. Which merchants contribute the most transaction value?

It includes:

- Total transactions, total transaction value and average transaction value
- Failed transactions
- Unique customers and unique merchants
- Daily transaction trend
- Transaction status breakdown
- Transaction value by merchant

The dashboard is built on the project's Gold layer. The measures are documented in [`powerbi/measures.dax`](powerbi/measures.dax).

## Architecture

The diagram above shows the full flow. In text form:

<details>
<summary>Text version of the architecture</summary>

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

</details>

## Data Quality

### Validation outcome

| Metric | Result |
|---|---:|
| Source transactions | 10,000 |
| Valid transactions | 9,920 |
| Rejected transactions | 80 |
| Validity rate | 99.2% |
| Rejection rate | 0.8% |

### Rejection breakdown

| Rejection reason | Records |
|---|---:|
| Invalid account reference | 20 |
| Invalid transaction amount | 20 |
| Invalid transaction status | 20 |
| Missing transaction ID | 20 |
| **Total rejected** | **80** |

### Silver validation checks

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

The amounts above (₦80,703,040.99 total, ₦8,135.39 average, currency NGN) describe the validated transaction dataset, not business revenue.

## Gold Dimensional Model

The Gold layer contains one fact table and three dimension tables.

| Gold table | Description | Rows |
|---|---|---:|
| `fact_transactions` | Transaction records | 9,920 |
| `dim_customers` | Customer information | 500 |
| `dim_accounts` | Account information | 700 |
| `dim_merchants` | Merchant information | 150 |

<details>
<summary>Table columns</summary>

**`fact_transactions`**: transaction_id, customer_id, account_id, merchant_id, transaction_date, transaction_type, amount, currency, status, channel, created_at

**`dim_customers`**: customer_id, customer_name, customer_segment, customer_state, registration_date, status

**`dim_accounts`**: account_id, customer_id, account_type, currency, account_status, opened_date

**`dim_merchants`**: merchant_id, merchant_name, merchant_category, state, status

</details>

## Power BI Semantic Model

A Direct Lake semantic model was created in Power BI Service using the Gold tables. It contains three active one-to-many relationships:

| Dimension | Fact table |
|---|---|
| `dim_customers[customer_id]` | `fact_transactions[customer_id]` |
| `dim_accounts[account_id]` | `fact_transactions[account_id]` |
| `dim_merchants[merchant_id]` | `fact_transactions[merchant_id]` |

More detail is in [`powerbi/semantic_model.md`](powerbi/semantic_model.md).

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
├── 01_architecture_diagram.png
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

The Python file in `notebooks/` documents the Gold modelling logic executed in Microsoft Fabric. The Fabric notebook and Lakehouse provide the execution environment.

## How to Explore the Project

You can use this repository to study and build your own data engineering project. Suggested order:

1. Explore the synthetic CSV source files.
2. Understand the Bronze, Silver and Gold architecture.
3. Review the PySpark transformation and validation logic.
4. Examine the rejected transaction records and rejection reasons.
5. Review the SQL validation queries in [`sql/`](sql/).
6. Study the Gold fact and dimension tables.
7. Explore the Power BI semantic model and DAX measures.
8. Build your own Power BI report using the Gold tables.

You can adapt the project to practise data ingestion, data quality checks, dimensional modelling and business intelligence.

## Future Development

- Dedicated date dimension
- Payment event modelling
- Transaction channel analysis
- Customer segmentation analysis
- Pipeline orchestration and monitoring
- Incremental data processing
- Automated data quality testing
- Deployment and CI/CD practices

## Disclaimer

This project uses synthetic financial data for educational and portfolio demonstration purposes. It does not represent a real financial institution, payment provider or production financial system.
