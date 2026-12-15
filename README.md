# PIHPS Kendari Food Price Intelligence

**Analisis Dinamika Harga Komoditas Pangan dan Prediksi Perubahan Harga Beras di Kota Kendari Menggunakan Data Engineering dan Machine Learning**

## 1. Gambaran Umum Proyek

PIHPS Kendari Food Price Intelligence merupakan proyek Data Science yang berfokus pada analisis dinamika harga komoditas pangan di Kota Kendari, Sulawesi Tenggara.

Proyek ini memanfaatkan data historis dari Pusat Informasi Harga Pangan Strategis (PIHPS) untuk memahami perkembangan harga pangan, mengidentifikasi komoditas dengan perubahan harga yang signifikan, mengukur tingkat volatilitas harga, serta menganalisis pola perubahan harga antarjenis beras.

Pengembangan proyek mengintegrasikan beberapa tahapan Data Science, yaitu Data Engineering, Exploratory Data Analysis (EDA), visualisasi data, dan Machine Learning.

Apache Airflow digunakan untuk mengatur proses ETL, PostgreSQL sebagai penyimpanan data, Metabase untuk analisis dan visualisasi, serta Altair AI Studio untuk pengembangan model Machine Learning.

## 2. Tujuan Proyek

Tujuan dari proyek ini adalah:

1. Menganalisis perkembangan harga berbagai komoditas pangan di Kota Kendari.
2. Mengidentifikasi komoditas yang mengalami kenaikan harga paling besar selama periode penelitian.
3. Mengetahui komoditas dengan tingkat volatilitas harga tertinggi dan terendah.
4. Mengidentifikasi periode terjadinya lonjakan harga yang signifikan.
5. Menganalisis pola perubahan harga berdasarkan kualitas beras bawah, medium, dan super.
6. Mengembangkan dan mengevaluasi model Machine Learning untuk memprediksi perubahan harga beras kualitas bawah.

## 3. Sumber dan Cakupan Data

**Sumber data:** Pusat Informasi Harga Pangan Strategis (PIHPS).

**Wilayah penelitian:** Kota Kendari, Sulawesi Tenggara.

**Frekuensi data:** Harian.

**Periode data yang tersedia pada snapshot database:** 2 Januari 2023 – 11 Desember 2026.

**Jumlah komoditas:** 12 varian komoditas pangan.

### Kategori Komoditas

**A. Beras**
- Beras Kualitas Bawah I
- Beras Kualitas Bawah II
- Beras Kualitas Medium I
- Beras Kualitas Medium II
- Beras Kualitas Super I
- Beras Kualitas Super II

**B. Protein**
- Daging Ayam
- Telur Ayam

**C. Komoditas Lain**
- Cabai Rawit Hijau
- Cabai Rawit Merah
- Minyak Goreng
- Gula Pasir

Snapshot database saat ini memiliki 1.030 baris pengamatan pada masing-masing dari tiga tabel komoditas.

Periode dan jumlah data dapat berubah mengikuti proses pengambilan data berikutnya.

## 4. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Pengambilan dan pengolahan data |
| Apache Airflow | Otomatisasi dan pengaturan alur ETL |
| PostgreSQL | Penyimpanan dan pengelolaan data |
| SQL | Pengolahan dan analisis data |
| Metabase | Analisis eksplorasi dan visualisasi |
| Altair AI Studio | Pengembangan model Machine Learning |
| Docker | Pengelolaan lingkungan aplikasi |
| Git dan GitHub | Pengelolaan versi dan dokumentasi proyek |

## 5. Arsitektur Sistem

Proyek ini memiliki alur kerja sebagai berikut:

```text
          SUMBER DATA PIHPS
                  |
                  v
            DATA EXTRACTION
                  |
                  v
           APACHE AIRFLOW
                  |
                  v
          DATA TRANSFORMATION
                  |
                  v
             DATA LOADING
                  |
                  v
              POSTGRESQL
                  |
           +------+------+
           |             |
           v             v
        METABASE    MACHINE LEARNING
           |        ALTAIR AI STUDIO
           v             |
       VISUALISASI       v
       DAN ANALISIS   PREDIKSI HARGA
```

## 6. Data Engineering dan ETL

Proses pengolahan data dikembangkan menggunakan Python dan Apache Airflow.

Pipeline ETL terdiri dari tiga tahapan utama:

**1. Extract**

Mengambil data harga komoditas pangan dari sumber PIHPS.

**2. Transform**

Membersihkan dan mengorganisasi data berdasarkan tanggal serta kategori komoditas agar memiliki struktur yang sesuai untuk analisis.

**3. Load**

Menyimpan hasil pengolahan data ke dalam database PostgreSQL.

DAG yang digunakan:

`pihps_etl_pipeline`

Jadwal eksekusi yang dikonfigurasi adalah setiap hari pukul 06.00 WIB.

## 7. Struktur Database

Database PostgreSQL yang digunakan:

`kendari_food_price`

Database memiliki tiga tabel utama:

| Nama Tabel | Isi Data |
|---|---|
| `src_beras` | Enam varian kualitas beras |
| `src_protein` | Daging ayam dan telur ayam |
| `src_komoditas_lain` | Cabai rawit, minyak goreng, dan gula pasir |

Setiap tabel menyimpan data berdasarkan tanggal serta informasi waktu pengambilan data melalui kolom `extracted_at`.

## 8. Enam Pertanyaan Bisnis Utama

Analisis proyek disusun berdasarkan enam pertanyaan bisnis berikut.

### A. Analisis Seluruh Komoditas Pangan

**1. Bagaimana perkembangan harga berbagai komoditas pangan di Kendari?**

Analisis dilakukan menggunakan visualisasi tren harga untuk memahami perkembangan harga komoditas selama periode penelitian.

**2. Komoditas apa yang mengalami kenaikan harga paling besar selama periode penelitian?**

Analisis dilakukan dengan membandingkan perubahan harga komoditas berdasarkan persentase kenaikan.

**3. Komoditas apa yang memiliki tingkat volatilitas harga tertinggi?**

Analisis menggunakan Coefficient of Variation (CV) untuk membandingkan tingkat ketidakstabilan harga antar-komoditas.

**4. Kapan terjadi lonjakan harga terbesar pada beras, cabai rawit, daging ayam, dan telur ayam?**

Analisis dilakukan menggunakan data deret waktu untuk mengidentifikasi periode terjadinya lonjakan harga yang signifikan.

### B. Analisis Khusus Beras

**5. Bagaimana pola perubahan harga beras kualitas bawah, medium, dan super?**

Analisis dilakukan dengan membandingkan perkembangan harga antarjenis beras serta melihat hubungan perubahan harga berdasarkan periode waktu.

**6. Seberapa akurat Machine Learning memprediksi perubahan harga beras kualitas bawah?**

Analisis dilakukan dengan mengembangkan model Machine Learning untuk memprediksi perubahan harga beras kualitas bawah berdasarkan informasi perubahan harga beras kualitas medium dan super.

## 9. Exploratory Data Analysis (EDA)

Exploratory Data Analysis dilakukan menggunakan SQL dan Metabase.

Ruang lingkup analisis meliputi:

- Statistik deskriptif harga komoditas.
- Perbandingan harga rata-rata, minimum, dan maksimum.
- Analisis perubahan harga bulanan.
- Perbandingan frekuensi kenaikan dan penurunan harga.
- Pengukuran volatilitas menggunakan Coefficient of Variation.
- Identifikasi periode lonjakan harga.
- Analisis tren harga berdasarkan kualitas beras.

Hasil analisis disajikan dalam bentuk tabel dan visualisasi untuk membantu memahami karakteristik data harga pangan di Kota Kendari.

## 10. Pengembangan Machine Learning

Tahapan Machine Learning difokuskan pada prediksi perubahan harga beras kualitas bawah.

Tujuan pemodelan adalah mengetahui apakah perubahan harga beras kualitas medium dan super dapat membantu memprediksi perubahan harga beras kualitas bawah.

Pengembangan model direncanakan menggunakan Altair AI Studio.

Beberapa algoritma yang akan dibandingkan:

- Linear Regression
- Ridge Regression
- Gradient Boosting Regression

Evaluasi model direncanakan menggunakan:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

Pembagian data pelatihan dan pengujian akan memperhatikan urutan waktu untuk menghindari kebocoran informasi dari data masa depan.

**Catatan:** Tahapan eksperimen Machine Learning dan evaluasi akhir model masih dalam proses pengerjaan.

## 11. Status Pengerjaan Proyek

| Komponen | Status |
|---|---|
| Pengambilan data PIHPS | Selesai |
| Pengembangan ETL Python | Implementasi tersedia |
| Otomatisasi Apache Airflow | Implementasi tersedia |
| Penyimpanan PostgreSQL | Selesai |
| Exploratory Data Analysis | Selesai |
| Analisis SQL dan Metabase | Selesai |
| Penyusunan dashboard akhir | Dalam proses |
| Eksperimen Machine Learning | Belum selesai |
| Evaluasi model | Belum dikerjakan |

## 12. Pengembangan Selanjutnya

Pengembangan proyek selanjutnya meliputi:

1. Penyempurnaan dashboard analisis harga pangan di Metabase.
2. Penyelesaian eksperimen Machine Learning.
3. Perbandingan performa beberapa algoritma prediksi.
4. Evaluasi hasil prediksi terhadap harga aktual.
5. Penyusunan kesimpulan dan rekomendasi berdasarkan hasil penelitian.

## 13. Penutup

Proyek PIHPS Kendari Food Price Intelligence diharapkan dapat memberikan gambaran mengenai dinamika harga komoditas pangan di Kota Kendari melalui penerapan Data Engineering, analisis data, visualisasi, dan Machine Learning.

Selain menghasilkan informasi analitis, proyek ini juga menjadi implementasi proses Data Science secara menyeluruh, mulai dari pengambilan data hingga pengembangan model prediksi.

---

**Proyek Data Science**

**PIHPS Kendari Food Price Intelligence**

Sumber Data: Pusat Informasi Harga Pangan Strategis (PIHPS)  
Lokasi Penelitian: Kota Kendari, Sulawesi Tenggara.