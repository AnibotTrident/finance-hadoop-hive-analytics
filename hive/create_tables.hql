-- Adjust these paths as needed
CREATE DATABASE IF NOT EXISTS finance_db;

-- External table over raw CSV (optional, path to your raw CSV folder)
CREATE EXTERNAL TABLE IF NOT EXISTS finance_db.raw_transactions (
  txn_id BIGINT,
  txn_ts STRING,
  card_id STRING,
  amount DOUBLE,
  merchant STRING,
  category STRING,
  city STRING,
  lat DOUBLE,
  lon DOUBLE,
  status STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar'     = '\"'
)
STORED AS TEXTFILE
LOCATION '${hiveconf:RAW_PATH}';

-- External table over curated Parquet (partitioned by year, month)
CREATE EXTERNAL TABLE IF NOT EXISTS finance_db.txn_curated (
  txn_id BIGINT,
  ts TIMESTAMP,
  card_id STRING,
  amount DOUBLE,
  merchant STRING,
  category STRING,
  city STRING,
  lat DOUBLE,
  lon DOUBLE,
  status STRING,
  is_fraud_flag INT
)
PARTITIONED BY (year INT, month INT)
STORED AS PARQUET
LOCATION '${hiveconf:CURATED_PATH}';

-- After loading partitions via Spark, refresh partitions for Hive
MSCK REPAIR TABLE finance_db.txn_curated;
