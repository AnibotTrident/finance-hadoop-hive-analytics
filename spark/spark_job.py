# Author: Anish Sharma (github.com/AnibotTrident)
# Purpose: Spark ETL for finance analytics demo (CSV -> curated Parquet partitions)

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month, to_timestamp, when
from pyspark.sql.types import DoubleType
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True, help="input CSV glob, e.g., data/raw/*.csv")
ap.add_argument("--output", required=True, help="output warehouse dir for curated parquet")
args = ap.parse_args()

spark = (SparkSession.builder
         .appName("FinanceETL")
         .getOrCreate())

df = (spark.read
      .option("header", True)
      .csv(args.input))

# Coerce types and handle data quality quirks
df = (df
      .withColumn("ts", to_timestamp(col("txn_ts")))
      .withColumn("year", year(col("ts")))
      .withColumn("month", month(col("ts")))
      .withColumn("amount", col("amount").cast(DoubleType()))
      .withColumn("city", when(col("city").isNull() | (col("city") == ""), "UNKNOWN").otherwise(col("city")))
      .withColumn("is_fraud_flag", when(col("amount") > 40000, 1).otherwise(0))
      .drop("txn_ts"))

# Drop obviously bad rows (no timestamp or amount null)
df = df.where(col("ts").isNotNull() & col("amount").isNotNull())

# Write partitioned parquet
(df
 .repartition("year","month")
 .write
 .mode("overwrite")
 .partitionBy("year","month")
 .parquet(args.output))

print(f"Wrote curated parquet to {args.output}")
spark.stop()
