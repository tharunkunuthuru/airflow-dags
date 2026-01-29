from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id="hello_airflow",
    start_date=datetime(2024, 1, 1),
    schedule=None,   # manual trigger
    catchup=False,
    tags=["demo"],
) as dag:

    print_hello = BashOperator(
        task_id="print_hello",
        bash_command="echo 'Hello Airflow is working!'"
    )

    print_date = BashOperator(
        task_id="print_date",
        bash_command="date"
    )

    print_hello >> print_date
