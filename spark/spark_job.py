from pyspark.sql import SparkSession
from pyspark.sql.functions import col, year, month, to_timestamp, when, sha2, concat_ws
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("--input", required=True, help="input CSV glob, e.g., data/raw/*.csv")
ap.add_argument("--output", required=True, help="output warehouse dir for curated parquet")
ap.add_argument("--partitions", default="year,month")
ap.add_argument("--buckets", type=int, default=8)
args = ap.parse_args()

spark = (SparkSession.builder
         .appName("FinanceETL")
         .enableHiveSupport()  # use if Hive metastore is available
         .getOrCreate())

df = (spark.read
      .option("header", True)
      .option("inferSchema", True)
      .csv(args.input))

df = (df
      .withColumn("ts", to_timestamp(col("txn_ts")))
      .withColumn("year", year(col("ts")))
      .withColumn("month", month(col("ts")))
      .withColumn("amount", col("amount").cast("double"))
      .withColumn("is_fraud_flag", when(col("amount") > 40000, 1).otherwise(0))
      .drop("txn_ts"))

# Write partitioned parquet (optionally you could bucket via saveAsTable with bucketing)
(df
 .repartition("year","month")
 .write
 .mode("overwrite")
 .partitionBy("year","month")
 .parquet(args.output))

print(f"Wrote curated parquet to {args.output}")

spark.stop()
