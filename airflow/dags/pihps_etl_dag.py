
import pendulum

from airflow.sdk import dag, task

from pihps_pipeline.extract import extract_data
from pihps_pipeline.transform import transform_data
from pihps_pipeline.load import load_data


# ==========================================
# KONFIGURASI DAG PIHPS
# ==========================================

WIB = pendulum.timezone("Asia/Jakarta")


@dag(
    dag_id="pihps_etl_pipeline",

    description="Daily ETL harga pangan PIHPS Kota Kendari",

    # Setiap hari pukul 06.00 WIB
    schedule="0 6 * * *",

    # Zona waktu WIB
    start_date=pendulum.datetime(
        2026, 1, 1, 0, 0,
        tz=WIB
    ),

    catchup=False,

    max_active_runs=1,

    tags=["PIHPS", "Kendari", "ETL"],
)


def pihps_pipeline():

    # ======================================
    # TASK 1: EXTRACT
    # ======================================

    @task
    def extract():

        records = extract_data()

        print("EXTRACT BERHASIL")
        print("Jumlah record:", len(records))

        return records

    # ======================================
    # TASK 2: TRANSFORM
    # ======================================

    @task
    def transform(records):

        tables = transform_data(records)

        for table_name, rows in tables.items():

            print(
                f"{table_name}: {len(rows)} baris"
            )

        return tables

    # ======================================
    # TASK 3: LOAD
    # ======================================

    @task
    def load(tables):

        load_data(tables)

        print("SELURUH DATA BERHASIL DISIMPAN")

    # ======================================
    # URUTAN PIPELINE
    # ======================================

    raw_data = extract()

    processed_data = transform(raw_data)

    load(processed_data)


pihps_pipeline()
