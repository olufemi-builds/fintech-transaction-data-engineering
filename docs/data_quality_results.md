# Data Quality Results

This document records the results observed during the Microsoft Fabric fintech project run on 20 December 2026.

All data is synthetic.

## Transaction reconciliation

| Metric | Result |
|---|---:|
| Source transactions | 10,000 |
| Valid Silver transactions | 9,920 |
| Rejected transactions | 80 |
| Validity rate | 99.2% |
| Rejection rate | 0.8% |

The accepted and rejected counts reconcile to the source count: 9,920 + 80 = 10,000.

## Rejected records

| Rejection reason | Count |
|---|---:|
| Invalid account reference | 20 |
| Invalid transaction amount | 20 |
| Invalid transaction status | 20 |
| Missing transaction ID | 20 |
| **Total** | **80** |

The rejected records were saved in `rejected_transactions` with a `rejection_reason`.

## Silver transaction checks

| Check | Result |
|---|---:|
| Total records | 9,920 |
| Unique transaction IDs | 9,920 |
| Missing transaction IDs | 0 |
| Missing amounts | 0 |
| Missing account IDs | 0 |
| Missing customer IDs | 0 |

## Transaction amount summary

| Currency | Count | Total amount | Average amount |
|---|---:|---:|---:|
| NGN | 9,920 | ₦80,703,040.99 | ₦8,135.39 |

These values cover all rows in the validated Silver transaction table. They are transaction amounts, not automatically revenue.

## Referential integrity

The Silver transaction table was checked against the Silver customer, account, and merchant dimensions.

| Reference | Unmatched rows |
|---|---:|
| Customer | 0 |
| Account | 0 |
| Merchant | 0 |

The same three anti-join checks were run against the Gold fact table and Gold dimensions. Each returned zero unmatched rows.

## Dimension uniqueness

| Dimension | Rows | Distinct key values |
|---|---:|---:|
| Customers | 500 | 500 |
| Accounts | 700 | 700 |
| Merchants | 150 | 150 |

## Gold table counts

| Gold table | Rows |
|---|---:|
| fact_transactions | 9,920 |
| dim_customers | 500 |
| dim_accounts | 700 |
| dim_merchants | 150 |

The Gold fact table also returned 9,920 distinct transaction IDs and zero missing transaction IDs.

## Validation boundary

These results confirm the checks listed above for this project run. They do not claim that every possible data quality rule, production monitoring control, or orchestration scenario has been implemented.
