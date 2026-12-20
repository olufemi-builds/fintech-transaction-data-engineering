-- Run these statements in the Microsoft Fabric Lakehouse SQL Analytics endpoint.
-- These queries validate the Silver tables. The Gold Delta tables were validated
-- in the Fabric notebook with PySpark.

-- 1. Silver transaction count and key/null checks.
SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT transaction_id) AS unique_transactions,
    SUM(CASE WHEN transaction_id IS NULL THEN 1 ELSE 0 END) AS missing_transaction_ids,
    SUM(CASE WHEN amount IS NULL THEN 1 ELSE 0 END) AS missing_amounts,
    SUM(CASE WHEN account_id IS NULL THEN 1 ELSE 0 END) AS missing_account_ids,
    SUM(CASE WHEN customer_id IS NULL THEN 1 ELSE 0 END) AS missing_customer_ids
FROM dbo.silver_transactions;

-- 2. Transaction volume and amount by currency.
SELECT
    currency,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_transaction_amount,
    AVG(amount) AS average_transaction_amount
FROM dbo.silver_transactions
GROUP BY currency
ORDER BY currency;

-- 3. Rejection reasons.
SELECT
    rejection_reason,
    COUNT(*) AS rejected_count
FROM dbo.rejected_transactions
GROUP BY rejection_reason
ORDER BY rejection_reason;

-- 4. Total rejected records.
SELECT COUNT(*) AS total_rejected_records
FROM dbo.rejected_transactions;

-- 5. Silver referential integrity.
SELECT
    COUNT(*) AS total_transactions,
    SUM(CASE WHEN c.customer_id IS NULL THEN 1 ELSE 0 END) AS unmatched_customers,
    SUM(CASE WHEN a.account_id IS NULL THEN 1 ELSE 0 END) AS unmatched_accounts,
    SUM(CASE WHEN m.merchant_id IS NULL THEN 1 ELSE 0 END) AS unmatched_merchants
FROM dbo.silver_transactions AS t
LEFT JOIN dbo.silver_customers AS c
    ON t.customer_id = c.customer_id
LEFT JOIN dbo.silver_accounts AS a
    ON t.account_id = a.account_id
LEFT JOIN dbo.silver_merchants AS m
    ON t.merchant_id = m.merchant_id;

-- 6. Dimension key uniqueness.
SELECT
    'Customers' AS dimension_name,
    COUNT(*) AS total_records,
    COUNT(DISTINCT customer_id) AS unique_ids
FROM dbo.silver_customers
UNION ALL
SELECT
    'Accounts',
    COUNT(*),
    COUNT(DISTINCT account_id)
FROM dbo.silver_accounts
UNION ALL
SELECT
    'Merchants',
    COUNT(*),
    COUNT(DISTINCT merchant_id)
FROM dbo.silver_merchants;
