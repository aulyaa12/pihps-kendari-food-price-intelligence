
import os
from datetime import datetime, timezone

import psycopg2
from psycopg2 import sql


# ==========================================
# KONFIGURASI DATABASE
# ==========================================

DB_CONFIG = {
    "host": os.getenv("PIHPS_DB_HOST", "postgres"),
    "dbname": os.getenv(
        "PIHPS_DB_NAME", "kendari_food_price"
    ),
    "user": os.getenv("PIHPS_DB_USER", "airflow"),
    "password": os.getenv("PIHPS_DB_PASSWORD", "airflow"),
    "port": int(os.getenv("PIHPS_DB_PORT", "5432")),
}


# ==========================================
# STRUKTUR TABEL
# ==========================================

TABLE_COLUMNS = {
    "src_beras": [
        "tanggal",
        "beras_bawah_i",
        "beras_bawah_ii",
        "beras_medium_i",
        "beras_medium_ii",
        "beras_super_i",
        "beras_super_ii",
    ],

    "src_protein": [
        "tanggal",
        "daging_ayam",
        "telur_ayam",
    ],

    "src_komoditas_lain": [
        "tanggal",
        "cabai_rawit_hijau",
        "cabai_rawit_merah",
        "minyak_goreng",
        "gula_pasir",
    ],
}


# ==========================================
# FUNGSI LOAD
# ==========================================

def load_data(tables):

    conn = psycopg2.connect(**DB_CONFIG)

    try:
        with conn.cursor() as cursor:

            extracted_at = datetime.now(timezone.utc)

            for table_name, columns in TABLE_COLUMNS.items():

                rows = tables.get(table_name, [])

                if not rows:
                    raise ValueError(
                        f"Data {table_name} kosong"
                    )

                update_columns = columns[1:]

                query = sql.SQL("""
                    INSERT INTO {} ({}, extracted_at)
                    VALUES ({})
                    ON CONFLICT (tanggal)
                    DO UPDATE SET
                    {},
                    extracted_at = EXCLUDED.extracted_at
                """).format(
                    sql.Identifier(table_name),

                    sql.SQL(", ").join(
                        map(sql.Identifier, columns)
                    ),

                    sql.SQL(", ").join(
                        [sql.Placeholder()] * len(columns)
                        + [sql.Placeholder()]
                    ),

                    sql.SQL(", ").join(
                        sql.SQL("{} = EXCLUDED.{}").format(
                            sql.Identifier(column),
                            sql.Identifier(column)
                        )
                        for column in update_columns
                    )
                )

                values = [
                    tuple(row.get(column) for column in columns)
                    + (extracted_at,)
                    for row in rows
                ]

                cursor.executemany(query, values)

                print(
                    f"{table_name}: "
                    f"{len(values)} baris berhasil dimuat"
                )

        conn.commit()

        print("LOAD BERHASIL!")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()
