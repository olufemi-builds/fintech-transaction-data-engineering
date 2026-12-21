# FinTech Transaction Data Engineering

An end-to-end portfolio project using synthetic financial transaction data to demonstrate data ingestion, data quality controls, transformation, dimensional modelling, and analytics preparation in Microsoft Fabric.

The project uses a Microsoft Fabric Lakehouse with Bronze, Silver, and Gold layers. PySpark is used for transformation and Delta table creation. The Fabric SQL Analytics endpoint is used to inspect and validate the Silver data.

> This is an independent portfolio project using synthetic data. It is not affiliated with or developed for any bank, fintech, financial institution, or consulting company. No real customer or financial records are used.

## Project status

| Area | Status | Evidence |
|---|---|---|
| Source data | Completed | 10,000 synthetic transaction records |
| Silver transaction processing | Completed | 9,920 valid records |
| Rejected-record handling | Completed | 80 rejected records saved with reasons |
| Silver data quality checks | Completed | Unique IDs and required-field checks passed |
| Referential integrity | Completed | No unmatched customer, account, or merchant references |
| Gold dimensional model | Completed | One fact table and three dimension tables created as Delta tables |
| Gold validation | Completed | Table counts, transaction uniqueness, and dimension references checked |
| Power BI semantic model | Created | Direct Lake semantic model created in Power BI Service with three active dimension-to-fact relationships |
| Power BI report | In progress | First report page created with KPI cards and transaction analysis visuals; formatting and validation remain |

## Business scenario

The simulated platform contains customers, accounts, merchants, transactions, and payment events. The engineering workflow focuses on preparing trustworthy transaction data for downstream analysis.

The current implemented transaction flow processes 10,000 source transactions. It separates accepted records from rejected records, records rejection reasons, and creates a Gold fact-and-dimension model.

## Architecture

```text
Synthetic CSV source data
        |
        v
Microsoft Fabric Lakehouse
        |
        v
BRONZE - raw source tables
        |
        v
PySpark validation and transformation
        |
        +------------------------------+
        |                              |
        v                              v
SILVER - accepted records       Rejected transactions
9,920 records                  80 records with reasons
        |
        v
GOLD - Delta tables
        |
        +--------------------+--------------------+--------------------+
        |                    |                    |                    |
        v                    v                    v                    v
fact_transactions     dim_customers        dim_accounts        dim_merchants
9,920 rows             500 rows             700 rows            150 rows
        |
        v
Power BI semantic model and report (initial report page created)
```

## Implemented data quality results

### Transaction reconciliation

| Metric | Verified result |
|---|---:|
| Source transactions | 10,000 |
| Valid Silver transactions | 9,920 |
| Rejected transactions | 80 |
| Reconciled total | 10,000 |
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

### Silver validation

The following checks were run against `silver_transactions`:

| Check | Verified result |
|---|---:|
| Total records | 9,920 |
| Distinct transaction IDs | 9,920 |
| Missing transaction IDs | 0 |
| Missing amounts | 0 |
| Missing account IDs | 0 |
| Missing customer IDs | 0 |

The Silver transaction aggregation returned one currency group:

| Currency | Transactions | Total transaction amount | Average transaction amount |
|---|---:|---:|---:|
| NGN | 9,920 | ₦80,703,040.99 | ₦8,135.39 |

The amount total and average describe the full validated transaction set. They should not be labelled as revenue unless the business definition is narrowed to the appropriate transaction types and statuses.

### Referential integrity

The Silver transaction table was left-joined to the Silver customer, account, and merchant tables. The unmatched counts were all zero.

| Relationship check | Unmatched records |
|---|---:|
| Customers | 0 |
| Accounts | 0 |
| Merchants | 0 |

The Gold fact table was checked again against all three Gold dimensions. The unmatched counts remained zero.

### Dimension uniqueness

| Dimension | Records | Distinct IDs |
|---|---:|---:|
| Customers | 500 | 500 |
| Accounts | 700 | 700 |
| Merchants | 150 | 150 |

## Gold dimensional model

The Gold layer contains four Delta tables.

| Gold table | Grain | Verified rows |
|---|---|---:|
| `fact_transactions` | One row per transaction | 9,920 |
| `dim_customers` | One row per customer | 500 |
| `dim_accounts` | One row per account | 700 |
| `dim_merchants` | One row per merchant | 150 |

### Fact table columns

`fact_transactions` contains:

- `transaction_id`
- `customer_id`
- `account_id`
- `merchant_id`
- `transaction_date`
- `transaction_type`
- `amount`
- `currency`
- `status`
- `channel`
- `created_at`

### Dimension columns

| Table | Columns |
|---|---|
| `dim_customers` | customer_id, customer_name, customer_segment, customer_state, registration_date, status |
| `dim_accounts` | account_id, customer_id, account_type, currency, account_status, opened_date |
| `dim_merchants` | merchant_id, merchant_name, merchant_category, state, status |

### Power BI relationships

The Direct Lake semantic model in Power BI Service has these active one-to-many, single-direction relationships from each dimension to the fact table:

| One side | Many side |
|---|---|
| `dim_customers[customer_id]` | `fact_transactions[customer_id]` |
| `dim_accounts[account_id]` | `fact_transactions[account_id]` |
| `dim_merchants[merchant_id]` | `fact_transactions[merchant_id]` |

The dimension keys were checked for uniqueness, and all fact-table references were checked for matches. A separate date dimension can be added before building time-intelligence measures.

## Technology

- Microsoft Fabric Lakehouse
- OneLake and Delta tables
- Fabric Notebooks
- PySpark
- Fabric SQL Analytics endpoint and T-SQL
- Power BI Service with a Direct Lake semantic model and report in progress
- Git and GitHub

## Repository structure

```text
.
├── README.md
├── 01_architecture_mockup.png
├── 02_powerbi_dashboard_mockup.png
├── accounts.csv
├── customers.csv
├── merchants.csv
├── payment_events.csv
├── transactions.csv
├── notebooks/
│   └── 04_gold_model.py
├── sql/
│   └── 01_silver_validation.sql
├── docs/
│   └── data_quality_results.md
└── powerbi/
    ├── semantic_model.md
    └── measures.dax
```

The Python file is a source-code version of the Gold modelling steps executed in the Fabric notebook. The live Fabric notebook and Lakehouse remain the execution environment.

## Reproducing the Gold tables

Run the code in `notebooks/04_gold_model.py` in a Fabric notebook attached to the Lakehouse that contains the four Silver tables. It creates the four Gold Delta tables using PySpark and includes row-count and relationship checks.

## Power BI semantic model and report

A Direct Lake semantic model has been created in Power BI Service using the Gold fact and dimension tables. Three active one-to-many, single-direction relationships connect `dim_customers`, `dim_accounts`, and `dim_merchants` to `fact_transactions`.

Starter DAX measures are documented in `powerbi/measures.dax`. The first report page is in progress and focuses on transaction KPIs, monthly transaction trends, transaction status, and transaction value by merchant. Report formatting and validation are still underway. The report has not been published.

The rejected-record table remains separate from the Gold transaction fact table. Add `rejected_transactions` to the semantic model if you want to analyse rejection counts and rejection reasons in Power BI.

The existing dashboard image in this repository is a mockup, not a screenshot of the live Power BI report.

## Scope and next steps

The implemented scope covers transaction ingestion and validation, rejected-record handling, Silver checks, and the first Gold fact-and-dimension model.

Possible next steps:

- Add a dedicated date dimension and document its relationship.
- Create and publish the Power BI semantic model and report.
- Add a report page for transaction trends, channels, customer segments, and merchant categories.
- Add payment-event modelling and analysis.
- Add pipeline orchestration, monitoring, and incremental processing.
- Add automated tests and deployment practices.

## Disclaimer

This project uses synthetic financial data for learning and portfolio demonstration. It does not represent a real bank, payment provider, or production financial system.
