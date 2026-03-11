from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

default_args = {
    "owner": "airflow",
    "start_date": datetime(2024,1,1)
}

with DAG(
    dag_id="mtg_pipeline",
    default_args=default_args,
    schedule_interval="@daily",
    catchup=False
) as dag:

    extract = BashOperator(
        task_id="extract_mtg_data",
        bash_command="python /opt/airflow/extractor/extract_mtg.py"
    )

    extract
