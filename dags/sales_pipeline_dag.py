from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id='sales_pipeline_dag',
    start_date=datetime(2026, 4, 17),
    schedule='@daily',
    catchup=False
 ) as dag:

    task_1 = BashOperator(
        task_id = 'Batch_ETL',
        bash_command = 'cd /opt/airflow/projects/de-batch && python src/etl.py'
    )

    task_2 = BashOperator(
        task_id = 'transform_data',
        bash_command = 'cd /opt/airflow/projects/de-dbt/sales_pipeline && dbt run --profiles-dir /opt/airflow/projects/de-dbt/sales_pipeline'
    )

    task_3 = BashOperator(
        task_id = 'test_data',
        bash_command = 'cd /opt/airflow/projects/de-dbt/sales_pipeline && dbt test --profiles-dir /opt/airflow/projects/de-dbt/sales_pipeline'
    )

    task_1 >> task_2 >> task_3