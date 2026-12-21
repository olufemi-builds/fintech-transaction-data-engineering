# Power BI Semantic Model

## Model status

The Gold Delta tables have been created and validated in the Microsoft Fabric Lakehouse. A Direct Lake semantic model has since been created in Power BI Service using the Gold fact and dimension tables. The first report page is in progress. Formatting and validation remain, and the report has not been published.

## Tables

Add these Gold tables:

- `fact_transactions`
- `dim_customers`
- `dim_accounts`
- `dim_merchants`

For a data quality page, also add `rejected_transactions` from the Lakehouse. It is not part of the Gold fact table.

## Relationships

The following active relationships have been created in the semantic model:

| Dimension key | Fact key | Cardinality | Cross-filter |
|---|---|---|---|
| dim_customers[customer_id] | fact_transactions[customer_id] | One-to-many | Single |
| dim_accounts[account_id] | fact_transactions[account_id] | One-to-many | Single |
| dim_merchants[merchant_id] | fact_transactions[merchant_id] | One-to-many | Single |

The dimension keys were checked for uniqueness. The fact-to-dimension reference checks returned zero unmatched records.

Add a dedicated date dimension before building date intelligence. Relate its date column to `fact_transactions[transaction_date]`, mark it as the model's date table, and use it for time-based visuals.

## Report status

The first report page is being built in Power BI Service. Its current focus is:

- KPI cards for transaction count, transaction value, average transaction value, successful transactions, failed transactions, unique customers, and unique merchants. The exact card selection and final layout may be refined during validation.
- Monthly transaction trend.
- Transaction status distribution, including Completed, Pending, and Failed.
- Transaction value by merchant.

The report is intentionally kept focused rather than filling the page with charts. Formatting, number presentation, and reconciliation against the Gold tables remain to be completed. The report has not been published.

## Possible future report analysis

### Customer and merchant analysis

Charts:
- Transaction amount by customer segment
- Transaction count by customer state
- Transaction amount by merchant category
- Top merchants by transaction amount

### Data quality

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
