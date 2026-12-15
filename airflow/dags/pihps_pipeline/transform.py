
import re
from datetime import datetime


# ==========================================
# PEMETAAN 12 KOMODITAS PIHPS
# ==========================================

MAPPING = {
    "src_beras": {
        (2, "Beras Kualitas Bawah I"): "beras_bawah_i",
        (2, "Beras Kualitas Bawah II"): "beras_bawah_ii",
        (2, "Beras Kualitas Medium I"): "beras_medium_i",
        (2, "Beras Kualitas Medium II"): "beras_medium_ii",
        (2, "Beras Kualitas Super I"): "beras_super_i",
        (2, "Beras Kualitas Super II"): "beras_super_ii",
    },

    "src_protein": {
        (1, "Daging Ayam"): "daging_ayam",
        (1, "Telur Ayam"): "telur_ayam",
    },

    "src_komoditas_lain": {
        (2, "Cabai Rawit Hijau"): "cabai_rawit_hijau",
        (2, "Cabai Rawit Merah"): "cabai_rawit_merah",
        (1, "Minyak Goreng"): "minyak_goreng",
        (1, "Gula Pasir"): "gula_pasir",
    }
}


# ==========================================
# FUNGSI TRANSFORM
# ==========================================

def transform_data(records):

    # Mencari kolom tanggal dari respons API
    date_columns = sorted(
        {
            key
            for record in records
            for key in record.keys()
            if re.fullmatch(
                r"\d{2}/\d{2}/\d{4}",
                str(key)
            )
        },
        key=lambda value: datetime.strptime(
            value, "%d/%m/%Y"
        )
    )

    if not date_columns:
        raise ValueError(
            "Kolom tanggal tidak ditemukan"
        )

    tables = {}

    # Memisahkan data menjadi tiga tabel
    for table_name, mapping in MAPPING.items():

        rows = []

        # Membuat baris berdasarkan tanggal
        for date_column in date_columns:

            row = {
                "tanggal": datetime.strptime(
                    date_column, "%d/%m/%Y"
                ).date().isoformat()
            }

            for column in mapping.values():
                row[column] = None

            rows.append(row)

        # Mengisi harga sesuai pemetaan komoditas
        for record in records:

            try:
                key = (
                    int(record.get("level", 0)),
                    str(record.get("name", "")).strip()
                )
            except (TypeError, ValueError):
                continue

            if key not in mapping:
                continue

            target_column = mapping[key]

            for row in rows:

                date_string = datetime.strptime(
                    row["tanggal"], "%Y-%m-%d"
                ).strftime("%d/%m/%Y")

                value = record.get(date_string)

                if value is not None and str(value).strip():
                    row[target_column] = str(value).strip()

        tables[table_name] = rows

    # Menampilkan ringkasan hasil transformasi
    print("TRANSFORM BERHASIL")

    for table_name, rows in tables.items():
        print(
            f"{table_name}: {len(rows)} baris"
        )

    return tables
