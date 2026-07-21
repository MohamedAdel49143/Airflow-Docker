from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from datetime import datetime,timedelta
from airflow.models import variable

default_args = {
    'owner':'omar',
    'retries':2,
    'retry_delay':timedelta(minutes=2)
}

with DAG(
    dag_id = 'sql_operator',
    default_args=default_args,
    start_date=datetime(2026,7,19),
    schedule='* * * * *',
    catchup=False
) as dag:
    create_table = SQLExecuteQueryOperator(
        task_id = 'create_table',
        conn_id = 'my_database',
        sql="""
        CREATE TABLE IF NOT EXISTS my_test_table (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50)
        );
    """
    )
    create_table