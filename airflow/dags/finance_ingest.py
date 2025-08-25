from datetime import datetime
import os
from airflow import DAG
from airflow.operators.bash import BashOperator

WAREHOUSE = os.environ.get("WAREHOUSE_DIR", "/opt/warehouse")
RAW = os.environ.get("RAW_DIR", "/opt/data/raw")

default_args = {"owner": "finance", "depends_on_past": False}

with DAG(
    dag_id="finance_ingest",
    default_args=default_args,
    schedule="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["finance","hive","spark"],
) as dag:

    generate = BashOperator(
        task_id="generate_data",
        bash_command=f"python /opt/project/scripts/generate_data.py --out {RAW} --rows 500000"
    )

    spark_etl = BashOperator(
        task_id="spark_etl",
        bash_command=(
            "spark-submit --master local[*] /opt/project/spark/spark_job.py "
            f"--input {RAW}/*.csv --output {WAREHOUSE}/finance_curated --partitions year,month --buckets 8"
        )
    )

    hive_refresh = BashOperator(
        task_id="hive_refresh",
        bash_command=(
            "hive -hiveconf RAW_PATH={raw} -hiveconf CURATED_PATH={curated} "
            "-f /opt/project/hive/create_tables.hql"
        ).format(raw=RAW, curated=f"{WAREHOUSE}/finance_curated")
    )

    generate >> spark_etl >> hive_refresh
