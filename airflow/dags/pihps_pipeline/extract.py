
import os
import requests

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


# ==========================================
# KONFIGURASI API PIHPS
# ==========================================

URL = (
    "https://www.bi.go.id/"
    "hargapangan/WebSite/TabelHarga/GetGridDataDaerah"
)

PARAMS = {
    "price_type_id": 1,
    "comcat_id": ",".join([
        "cat_1", "cat_2", "cat_4", "cat_5",
        "cat_6", "cat_7", "cat_8", "cat_9", "cat_10"
    ]),
    "province_id": 27,
    "regency_id": 72,
    "market_id": "",
    "tipe_laporan": 1,
}

HEADERS = {
    "Accept": "application/json",
    "X-Requested-With": "XMLHttpRequest",
    "User-Agent": "Mozilla/5.0"
}


# ==========================================
# KONFIGURASI TANGGAL
# ==========================================

TIMEZONE = ZoneInfo("Asia/Jakarta")

WINDOW_DAYS = 7


def get_date_range():

    # Mengambil tanggal berdasarkan WIB
    today = datetime.now(TIMEZONE).date()

    # Mengambil data sampai kemarin
    end_date = today - timedelta(days=1)

    # Mengambil tujuh hari terakhir
    start_date = end_date - timedelta(
        days=WINDOW_DAYS - 1
    )

    # Mendukung pengaturan tanggal manual
    manual_start = os.getenv("PIHPS_START_DATE")
    manual_end = os.getenv("PIHPS_END_DATE")

    if manual_start and manual_end:
        start_date = datetime.strptime(
            manual_start, "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            manual_end, "%Y-%m-%d"
        ).date()

    elif manual_start or manual_end:
        raise ValueError(
            "PIHPS_START_DATE dan PIHPS_END_DATE "
            "harus diisi bersamaan."
        )

    if start_date > end_date:
        raise ValueError(
            "Tanggal awal tidak boleh melebihi tanggal akhir."
        )

    return (
        start_date.strftime("%Y-%m-%d"),
        end_date.strftime("%Y-%m-%d")
    )


# ==========================================
# FUNGSI EXTRACT
# ==========================================

def extract_data():

    start_date, end_date = get_date_range()

    params = PARAMS.copy()

    params.update({
        "start_date": start_date,
        "end_date": end_date
    })

    print("=" * 50)
    print("PIHPS DATA EXTRACTION")
    print("=" * 50)

    print("Wilayah: Kota Kendari")
    print("Tanggal awal:", start_date)
    print("Tanggal akhir:", end_date)

    response = requests.get(
        URL,
        params=params,
        headers=HEADERS,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    if not isinstance(result, dict):
        raise ValueError(
            "Respons API PIHPS tidak valid."
        )

    if "data" not in result:
        raise ValueError(
            "Key 'data' tidak ditemukan pada respons API."
        )

    records = result["data"]

    if not records:
        raise ValueError(
            "API PIHPS tidak menghasilkan data."
        )

    print("EXTRACT BERHASIL")
    print("Jumlah record:", len(records))
    print("=" * 50)

    return records
