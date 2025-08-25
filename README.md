# Finance Analytics with Hadoop, Hive & Spark

This is a small demo project I built to showcase my experience with **Big Data pipelines** and distributed systems.  
It simulates a financial transactions platform and demonstrates how to go from **raw CSV ingestion → ETL with Spark → partitioned Parquet storage → Hive external tables → SQL analytics**.  

I worked on very similar pipelines during my time at **PaisaBazaar**, where I maintained 50+ production ETL pipelines running on **Hadoop, Hive, Spark, Airflow, and Kafka**, powering analytics for large-scale financial data (~30PB).  
This repo is a lighter reproducible version of that experience.

---

## 🔧 Tech Stack
- **Hadoop HDFS** for storage  
- **Apache Spark** for ETL (CSV → Parquet, partitioning, fraud flags)  
- **Apache Hive** for external tables & SQL queries  
- **Airflow** for orchestration (optional DAG included)  
- **Docker Compose** for local single-node setup  

---

## 🚀 Quick Start

Clone the repo:
```bash
git clone https://github.com/AnibotTrident/finance-hadoop-hive-analytics.git
cd finance-hadoop-hive-analytics
```

Generate synthetic data (~500k rows by default):
```bash
python scripts/generate_data.py --out data/raw --rows 500000
```

Run Spark ETL (writes curated partitioned Parquet):
```bash
spark-submit --master local[*] spark/spark_job.py   --input data/raw/*.csv   --output warehouse/finance_curated   --partitions year,month --buckets 8
```

Start the Hadoop + Hive stack:
```bash
docker compose -f docker/docker-compose.yml up -d
```

Create Hive tables and repair partitions:
```bash
hive -f hive/create_tables.hql
```

Run analytical queries:
```bash
hive -f hive/queries.hql
```

---

## 📊 Example Queries
- **GMV by day (last 30 days)**  
- **Top merchants** ranked by transaction volume  
- **City × Category heatmap** for spends  
- **Simple fraud-rate detection** (flagging high-value transactions)  

---

## 📂 Project Structure
```
.
├── airflow/         # Optional Airflow DAG for orchestration
├── config/          # Sample YAML configs
├── docker/          # Docker Compose stack for Hadoop + Hive
├── hive/            # Hive DDL + sample queries
├── scripts/         # Data generator
├── spark/           # Spark ETL job
└── README.md
```

---

## ✍️ Notes
- Data is **synthetic** (no real customer data).  
- Focus is on demonstrating **data engineering design choices**: partitioning, bucketing, predicate pushdown, and orchestration.  
- This project is intentionally lightweight compared to my production work at PaisaBazaar, but it covers the same building blocks.  

---

That’s it — nothing fancy, just a clean demo of how I’d structure a real-world Hadoop/Hive/Spark workflow.  
