FROM apache/airflow:3.4.0-python3.12
# Pin apache-airflow too, so pip can't upgrade it while resolving the others.
RUN pip install --no-cache-dir apache-airflow==3.4.0 astronomer-cosmos==1.16.0 dbt==2.0.12

COPY dbt ./dbt
COPY dags ./dags
