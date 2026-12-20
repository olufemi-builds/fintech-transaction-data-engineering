# Power BI Semantic Model

## Model status

The Gold Delta tables have been created and validated in the Microsoft Fabric Lakehouse. This document describes the Power BI model to create from those tables. It does not claim that a semantic model or report has already been published.

## Tables

Add these Gold tables:

- `fact_transactions`
- `dim_customers`
- `dim_accounts`
- `dim_merchants`

For a data quality page, also add `rejected_transactions` from the Lakehouse. It is not part of the Gold fact table.

## Relationships

Create the following active relationships:

| Dimension key | Fact key | Cardinality | Cross-filter |
|---|---|---|---|
| dim_customers[customer_id] | fact_transactions[customer_id] | One-to-many | Single |
| dim_accounts[account_id] | fact_transactions[account_id] | One-to-many | Single |
| dim_merchants[merchant_id] | fact_transactions[merchant_id] | One-to-many | Single |

The dimension keys were checked for uniqueness. The fact-to-dimension reference checks returned zero unmatched records.

Add a dedicated date dimension before building date intelligence. Relate its date column to `fact_transactions[transaction_date]`, mark it as the model's date table, and use it for time-based visuals.

## Suggested report pages

### 1. Transaction overview

KPI cards:
- Transaction count
- Total transaction amount
- Average transaction amount
- Rejected transaction count (requires rejected_transactions in the model)

Charts:
- Transaction amount by transaction type
- Transaction count by channel
- Transaction count and amount over time (after adding a date dimension)
- Transaction status distribution

### 2. Customer and merchant analysis

Charts:
- Transaction amount by customer segment
- Transaction count by customer state
- Transaction amount by merchant category
- Top merchants by transaction amount

### 3. Data quality

KPI cards:
- Source transaction count: 10,000
- Valid transaction count: 9,920
- Rejected transaction count: 80
- Validity rate: 99.2%

Charts:
- Rejected records by rejection reason
- Valid versus rejected records

Use the saved rejection table for rejection-reason analysis.

## Starter measures

The DAX measures are in `measures.dax`. Confirm the table and column names in the semantic model before pasting them.
