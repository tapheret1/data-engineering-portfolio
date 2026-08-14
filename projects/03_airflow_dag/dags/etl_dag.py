"""Airflow DAG for Weather ETL Pipeline."""

from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator

default_args = {
    "owner": "data-engineering",
    "depends_on_past": False,
    "email_on_failure": True,
    "email_on_retry": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
    "retry_exponential_backoff": True,
}

with DAG(
    dag_id="weather_etl_pipeline",
    default_args=default_args,
    description="Daily weather data ETL pipeline",
    schedule="@daily",
    start_date=datetime(2026, 5, 1),
    catchup=False,
    tags=["etl", "weather"],
) as dag:

    def run_extract():
        from projects.etl_pipeline.extract import extract_weather, save_raw, CITIES
        data = extract_weather(CITIES)
        save_raw(data)

    def run_transform():
        from projects.etl_pipeline.transform import load_raw, transform, save_clean
        raw = load_raw()
        df = transform(raw)
        save_clean(df)

    def run_load():
        from projects.etl_pipeline.load import main
        main()

    extract_task = PythonOperator(
        task_id="extract_weather_data",
        python_callable=run_extract,
    )

    transform_task = PythonOperator(
        task_id="transform_weather_data",
        python_callable=run_transform,
    )

    load_task = PythonOperator(
        task_id="load_to_warehouse",
        python_callable=run_load,
    )

    extract_task >> transform_task >> load_task
