from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
import sys
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.append('/opt/airflow/api-request')
from insert_records import main


def safe_main_callable():
    # lazy import to avoid import-time side-effects when the scheduler parses DAGs
    from insert_records import main as insert_main
    return insert_main()


default_args = {
    'owner': 'airflow',
    'start_date': datetime(2026, 1, 1),

}


dag = DAG(
    dag_id='weather_api_dbt_orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=5),
    catchup=False,
    description='A DAG to orchestrate weather data',
) 
with dag:

    task1 = PythonOperator(
        task_id='insert_records_task',
        python_callable=safe_main_callable,
    )


    task2 = DockerOperator(
        task_id='transform_data_task',
        image='local/dbt-postgres:1.9.0-arm64',
        command='run',
        working_dir ='/usr/app',
        mounts=[
             Mount(source='/home/ubuntu/Projects/repos/vejr-projekt/dbt/my_project',
                   target='/usr/app',
                   type='bind'),
             Mount(source='/home/ubuntu/Projects/repos/vejr-projekt/dbt/profiles.yml',
                   target='/root/.dbt/profiles.yml',
                   type='bind'),


        ],
    network_mode='vejr-projekt_my-network',
    docker_url='unix://var/run/docker.sock',
    auto_remove='success'
    )

task1 >> task2