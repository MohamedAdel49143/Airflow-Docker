from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime,timedelta
from airflow.models import Variable  

default_args = {
    'owner':'mohamed',
    'retries':2,
    'retry_delay':timedelta(minutes=2)
}

def hello():
    print('Hello WORLD.............')

def introduce():
    name = Variable.get('name', default_var='Mohamed')
    print(f'Hello {name}')

with DAG(
    dag_id='python_dag',
    default_args= default_args,
    schedule='* * * * *',
    start_date=datetime(2026,7,18),
    catchup=False
) as dag:
    t1 = PythonOperator(
        task_id ='greeting',
        python_callable = hello
    )
    t2 = PythonOperator(
        task_id = 'introducing',
        python_callable = introduce,
        #op_args=['Mohamed']
    )

    t1 >> t2