# Microsoft Fabric notebook source: Gold dimensional model
# Run this in a Fabric notebook attached to the Lakehouse containing the Silver tables.

from pyspark.sql import functions as F

# 1. Read the validated Silver Delta tables.
silver_transactions = spark.table("silver_transactions")
silver_customers = spark.table("silver_customers")
silver_accounts = spark.table("silver_accounts")
silver_merchants = spark.table("silver_merchants")

# 2. Build the customer dimension.
dim_customers = silver_customers.select(
    "customer_id",
    "customer_name",
    "customer_segment",
    "customer_state",
    "registration_date",
    "status"
)

# 3. Build the account dimension.
dim_accounts = silver_accounts.select(
    "account_id",
    "customer_id",
    "account_type",
    "currency",
    "account_status",
    "opened_date"
)

# 4. Build the merchant dimension.
dim_merchants = silver_merchants.select(
    "merchant_id",
    "merchant_name",
    "merchant_category",
    "state",
    "status"
)

# 5. Build the transaction fact table.
# Grain: one row per transaction.
fact_transactions = silver_transactions.select(
    "transaction_id",
    "customer_id",
    "account_id",
    "merchant_id",
    "transaction_date",
    "transaction_type",
    "amount",
    "currency",
    "status",
    "channel",
    "created_at"
)

# 6. Write Gold tables as Delta tables in the attached Lakehouse.
# Overwrite is suitable for reproducing this full-refresh portfolio workflow.
dim_customers.write.format("delta").mode("overwrite").saveAsTable("dim_customers")
dim_accounts.write.format("delta").mode("overwrite").saveAsTable("dim_accounts")
dim_merchants.write.format("delta").mode("overwrite").saveAsTable("dim_merchants")
fact_transactions.write.format("delta").mode("overwrite").saveAsTable("fact_transactions")

# 7. Verify table row counts.
gold_table_names = [
    "fact_transactions",
    "dim_customers",
    "dim_accounts",
    "dim_merchants"
]

for table_name in gold_table_names:
    print(f"{table_name}: {spark.table(table_name).count()} records")

# 8. Verify transaction key quality.
fact = spark.table("fact_transactions")

print("Total transactions:", fact.count())
print(
    "Unique transactions:",
    fact.select("transaction_id").distinct().count()
)
print(
    "Missing transaction IDs:",
    fact.filter(F.col("transaction_id").isNull()).count()
)

# 9. Verify fact-to-dimension references.
customers = spark.table("dim_customers")
accounts = spark.table("dim_accounts")
merchants = spark.table("dim_merchants")

print(
    "Unmatched customers:",
    fact.join(customers, "customer_id", "left_anti").count()
)
print(
    "Unmatched accounts:",
    fact.join(accounts, "account_id", "left_anti").count()
)
print(
    "Unmatched merchants:",
    fact.join(merchants, "merchant_id", "left_anti").count()
)
