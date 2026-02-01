from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.append('/opt/airflow/api_request')
from insert_records import main

from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount
default_args = {
    'description': 'Weather data DAG',
    'start_date': datetime(2026, 1, 1),
    'catchup': False
}

dag = DAG(
	dag_id= 'weather_api_dbt_orchesterator',
	default_args= default_args,
	schedule = '@daily',
	)
with dag :
    #TASK 1
    task1= PythonOperator(
    task_id='fetch_data',
    python_callable=main, 
    )
    
    #TASK 2
    task2= DockerOperator(
    task_id='transform_data_task',
    image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
    command='run',
    working_dir='/usr/app',
    mounts=[
        Mount(
        source='/home/ezz/repops_for_project/weather_data_project/dbt/my_project',
        target='/usr/app',
        type='bind'),
        Mount(
        source='/home/ezz/repops_for_project/weather_data_project/dbt/profiles.yml',
        target='/root/.dbt/profiles.yml',
        type='bind')
    ],
    network_mode='weather_data_project_my-network',
    docker_url='unix://var/run/docker.sock',
    auto_remove='success',
    mount_tmp_dir=False,
    )
    task1 >> task2
    
    
