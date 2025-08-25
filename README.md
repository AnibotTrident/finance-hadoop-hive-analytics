# Finance Analytics with Hadoop, Hive & Spark

This is a small demo I built to showcase **Big Data pipeline** skills: raw CSV → Spark ETL → **partitioned Parquet (year, month)** → **Hive external tables** → **SQL analytics**.

I worked on similar, but much larger, pipelines at PaisaBazaar (50+ production ETL jobs on Hadoop/Hive/Spark/Airflow/Kafka; ~30PB storage). This repo is a compact, reproducible version of the same building blocks.

---

## 🔧 Stack
- **Apache Spark** for ETL (CSV → Parquet, partitioning, basic data quality rules)
- **Apache Hive** external tables + SQL analytics
- **HDFS / Local FS** for storage (Parquet dataset)
- **Airflow** DAG (optional)
- **Docker Compose** for a single-node Hive/Spark testbed

> Note: This demo intentionally **does not use Hive bucketing** (stays on partitioned Parquet). Bucketing is useful for large join patterns on stable keys; for this demo, partitions + Parquet are sufficient.

---

## 🚀 Quick Start (local, minimal)
```bash
python scripts/generate_data.py --out data/raw --rows 500000
spark-submit --master local[*] spark/spark_job.py   --input data/raw/*.csv   --output warehouse/finance_curated
```

## 🚀 With Docker (Hive server)
```bash
# start stack
docker compose -f docker/docker-compose.yml -f docker/docker-compose.override.yml up -d

# create Hive external tables (paths are mounted via override file)
docker exec -it $(docker ps -qf "name=hive-server") bash -lc   "hive -hiveconf RAW_PATH=/opt/raw -hiveconf CURATED_PATH=/opt/curated -f /opt/hive/create_tables.hql"

# run sample queries
docker exec -it $(docker ps -qf "name=hive-server") bash -lc "hive -f /opt/hive/queries.hql"
```

---

## 📊 Example Queries (see `hive/queries.hql`)
- Daily GMV (last 30 days)
- Top merchants by spend
- City × Category heatmap
- Simple fraud-rate by merchant

---

## 📂 Structure
```
.
├── airflow/                      # Optional Airflow DAG
├── config/
├── data/                         # (generated) raw CSV
├── docker/
│   ├── docker-compose.yml
│   └── docker-compose.override.yml
├── hive/                         # DDL + queries
├── scripts/                      # data generator
├── spark/                        # ETL job
├── warehouse/                    # (generated) Parquet
├── .gitignore
├── LICENSE
└── README.md
```

---

## 📝 Notes & Design Choices
- **Partitioning** on (year, month) allows partition pruning for date filters.
- **Parquet** enables predicate pushdown & columnar scans.
- Data quality: the generator deliberately adds a tiny % of null/malformed rows; the ETL handles them.
- This is a local single-node demo; in production you’d tune shuffle partitions, compression (snappy/zstd), and consider table formats like **Iceberg/Hudi** for deletes/updates.

— Anish Sharma
