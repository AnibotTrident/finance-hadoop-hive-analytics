-- Author: Anish Sharma
-- Purpose: Create external Hive tables for raw CSV and curated Parquet

CREATE DATABASE IF NOT EXISTS finance_db;

CREATE EXTERNAL TABLE IF NOT EXISTS finance_db.raw_transactions (
  txn_id BIGINT,
  txn_ts STRING,
  card_id STRING,
  amount STRING,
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
  'quoteChar'     = '"'
)
STORED AS TEXTFILE
LOCATION '${hiveconf:RAW_PATH}';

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

MSCK REPAIR TABLE finance_db.txn_curated;
