import os
from datetime import datetime

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from cosmos import DbtTaskGroup, ExecutionConfig, ProfileConfig, ProjectConfig
from cosmos.constants import ExecutionMode

DBT_PROJECT = os.path.join(os.environ["AIRFLOW_HOME"], "dbt")   # /opt/airflow/dbt

with DAG(
    dag_id="dbt_daily",
    schedule="@daily",
    start_date=datetime(2026, 12, 5),
    catchup=False,
    max_active_runs=1,               # one writer on warehouse.duckdb at a time
    default_args={"retries": 2},
):
    dbt = DbtTaskGroup(
        group_id="dbt",
        project_config=ProjectConfig(DBT_PROJECT),
        profile_config=ProfileConfig(
            profile_name="banking_app",
            target_name="dev",
            profiles_yml_filepath=f"{DBT_PROJECT}/profiles.yml",
        ),
        # one `dbt build` process; per-model tasks just watch it
        execution_config=ExecutionConfig(execution_mode=ExecutionMode.WATCHER),
    )
    publish = BashOperator(
        task_id="publish_serving_copy",
        bash_command='cp "$DUCKDB_PATH" "$SERVING_PATH.tmp" && mv "$SERVING_PATH.tmp" "$SERVING_PATH"',
    )
    dbt >> publish