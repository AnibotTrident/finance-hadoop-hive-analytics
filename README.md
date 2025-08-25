# Hadoop + Hive Finance Analytics Demo

This is a **self‑contained mini‑project** that demonstrates a query engine style workflow over
large(ish) tabular data using **Hadoop/HDFS + Hive + Spark** and optional **Airflow** orchestration.

> Goal: show the ability to ingest raw financial transactions, transform them to Parquet, partition & bucket,
> register Hive tables, and run analytical queries with good performance characteristics.

## Components
- `scripts/generate_data.py` — generates synthetic finance transactions as CSV.
- `spark/spark_job.py` — Spark ETL: cleans CSV, writes partitioned & bucketed Parquet.
- `hive/create_tables.hql` — creates RAW and CURATED Hive tables over HDFS/warehouse.
- `hive/queries.hql` — sample analytical queries (Top merchants, cohort retention, fraud flags).
- `airflow/dags/finance_ingest.py` — optional orchestration DAG (daily batch).
- `config/sample_config.yaml` — knobs for data volume, partitioning, and bucketing.
- `docker/docker-compose.yml` — optional single-node stack (namenode, datanode, hive-metastore, hive-server2, spark).

## Quick start (local Spark + Hive metastore)
1) Ensure Java 11+, Python 3.10+, Spark 3.x with Hive support are installed.
2) Create a warehouse dir (or use HDFS):  
   ```bash
   export WAREHOUSE_DIR=$(pwd)/warehouse
   mkdir -p "$WAREHOUSE_DIR"
   ```
3) Generate synthetic data (~1–5M rows adjustable in config):  
   ```bash
   python scripts/generate_data.py --out data/raw --rows 1000000
   ```
4) Run the Spark ETL to write partitioned Parquet:  
   ```bash
   spark-submit --master local[*] spark/spark_job.py      --input data/raw/*.csv      --output warehouse/finance_curated      --partitions year,month      --buckets 8
   ```
5) Initialize Hive metastore and create tables:  
   ```bash
   hive -f hive/create_tables.hql
   ```
   Update paths in `create_tables.hql` if your warehouse is elsewhere.
6) Run analytical queries:  
   ```bash
   hive -f hive/queries.hql
   ```

## Optional: Airflow orchestration
- Place `airflow/dags/finance_ingest.py` in your `$AIRFLOW_HOME/dags` and set environment
  variables in the DAG to match your paths. The DAG has three tasks: `generate_data` -> `spark_etl` -> `hive_refresh`.

## What this demonstrates
- Schema design with **partitioning (year,month)** and **bucketing (card_id)**.
- Conversion from CSV to **columnar Parquet** with **predicate pushdown**.
- End-to-end pipeline: ingestion → transform → register → query.
- Reproducible scripts and IaC-like `docker-compose.yml` for a single-node testbed.

## Notes
- If you're on Windows or macOS without native Hive, use the provided Docker compose as a shortcut.
- For large-scale tests, increase `--rows` and tune Spark `--conf spark.sql.shuffle.partitions` accordingly.
