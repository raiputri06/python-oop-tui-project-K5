
import sqlite3
from pathlib import Path


# Menentukan lokasi database di folder utama UAS
BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "rentify.db"


class KoneksiDatabase:
    """Mengatur koneksi dan pembuatan tabel database Rentify."""

    def __init__(self):
        self.database_path = DATABASE_PATH
        self.inisialisasi_database()

    def buat_koneksi(self):
        """Membuka koneksi ke database SQLite."""
        conn = sqlite3.connect(self.database_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def inisialisasi_database(self):
        """Membuat database dan tabel jika belum tersedia."""

        conn = self.buat_koneksi()

        try:
            with conn:

                # Tabel kendaraan
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS kendaraan (
                        nomor_polisi TEXT PRIMARY KEY,
                        merek TEXT NOT NULL,
                        tarif_harian INTEGER NOT NULL CHECK (tarif_harian > 0),
                        jenis_kendaraan TEXT NOT NULL,
                        detail_jenis TEXT NOT NULL,
                        status TEXT NOT NULL DEFAULT 'Tersedia'
                            CHECK (status IN ('Tersedia', 'Disewa'))
                    )
                """)

                # Tabel pelanggan
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS pelanggan (
                        id_pelanggan TEXT PRIMARY KEY,
                        nama TEXT NOT NULL,
                         nomor_telepon TEXT NOT NULL
                            CHECK (
                                length(nomor_telepon) = 13
                                AND nomor_telepon NOT GLOB '*[^0-9]*'
                            )
                    )
                """)

                # Tabel penyewaan
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS penyewaan (
                        id_penyewaan TEXT PRIMARY KEY,
                        nomor_polisi TEXT NOT NULL,
                        id_pelanggan TEXT NOT NULL,
                        tanggal_sewa TEXT NOT NULL,
                        tanggal_pengembalian TEXT,
                        lama_sewa INTEGER NOT NULL CHECK (lama_sewa > 0),
                        biaya_sewa INTEGER NOT NULL CHECK (biaya_sewa >= 0),
                        biaya_asuransi INTEGER NOT NULL DEFAULT 0
                            CHECK (biaya_asuransi >= 0),
                        total_biaya INTEGER NOT NULL CHECK (total_biaya >= 0),
                        status TEXT NOT NULL DEFAULT 'Aktif'
                            CHECK (status IN ('Aktif', 'Selesai')),

                        FOREIGN KEY (nomor_polisi)
                            REFERENCES kendaraan(nomor_polisi),

                        FOREIGN KEY (id_pelanggan)
                            REFERENCES pelanggan(id_pelanggan)
                    )
                """)

        finally:
            conn.close()


# Membuat objek database
database = KoneksiDatabase()
