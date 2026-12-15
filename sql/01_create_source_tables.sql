
-- ============================================
-- DATABASE: kendari_food_price
-- SOURCE TABLES: PIHPS KOTA KENDARI
-- ============================================

-- TABEL 1: BERAS (6 SERI HARGA)
CREATE TABLE IF NOT EXISTS src_beras (
    tanggal DATE PRIMARY KEY,

    beras_bawah_i TEXT,
    beras_bawah_ii TEXT,
    beras_medium_i TEXT,
    beras_medium_ii TEXT,
    beras_super_i TEXT,
    beras_super_ii TEXT,

    extracted_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


-- TABEL 2: PROTEIN (2 SERI HARGA)
CREATE TABLE IF NOT EXISTS src_protein (
    tanggal DATE PRIMARY KEY,

    daging_ayam TEXT,
    telur_ayam TEXT,

    extracted_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


-- TABEL 3: KOMODITAS LAIN (4 SERI HARGA)
CREATE TABLE IF NOT EXISTS src_komoditas_lain (
    tanggal DATE PRIMARY KEY,

    cabai_rawit_hijau TEXT,
    cabai_rawit_merah TEXT,
    minyak_goreng TEXT,
    gula_pasir TEXT,

    extracted_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);


-- INDEX TANGGAL
CREATE INDEX IF NOT EXISTS idx_src_beras_tanggal
ON src_beras(tanggal);

CREATE INDEX IF NOT EXISTS idx_src_protein_tanggal
ON src_protein(tanggal);

CREATE INDEX IF NOT EXISTS idx_src_lain_tanggal
ON src_komoditas_lain(tanggal);
