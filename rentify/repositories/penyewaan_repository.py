
from contextlib import closing
from datetime import date

from ..database.koneksi import database
from ..models.penyewaan import Penyewaan
from ..models.pelanggan import Pelanggan
from ..models.tagihan import Tagihan
from ..models.mobil import Mobil
from ..models.motor import Motor
from ..models.van import Van


class PenyewaanRepository:
    """Mengelola data penyewaan pada database Rentify."""

    def tambah(self, penyewaan):
        """Menyimpan penyewaan baru."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    """
                    UPDATE kendaraan
                    SET status = 'Disewa'
                    WHERE nomor_polisi = ?
                    AND status = 'Tersedia'
                    """,
                    (penyewaan.kendaraan.nomor_polisi,)
                )

                if hasil.rowcount == 0:
                    raise ValueError(
                        "Kendaraan tidak tersedia atau tidak ditemukan."
                    )

                conn.execute(
                    """
                    INSERT INTO penyewaan (
                        id_penyewaan,
                        nomor_polisi,
                        id_pelanggan,
                        tanggal_sewa,
                        tanggal_pengembalian,
                        lama_sewa,
                        biaya_sewa,
                        biaya_asuransi,
                        total_biaya,
                        status
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        penyewaan.id_penyewaan,
                        penyewaan.kendaraan.nomor_polisi,
                        penyewaan.pelanggan.id_pelanggan,
                        date.today().isoformat(),
                        None,
                        penyewaan.lama_sewa,
                        penyewaan.tagihan.biaya_sewa,
                        penyewaan.tagihan.biaya_asuransi,
                        penyewaan.total_pembayaran,
                        penyewaan.status
                    )
                )

        return penyewaan

    def semua(self):
        """Mengambil seluruh data penyewaan."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute("""
                SELECT
                    p.*,
                    pl.nama AS nama_pelanggan,
                    pl.nomor_telepon,
                    k.merek,
                    k.tarif_harian,
                    k.jenis_kendaraan,
                    k.detail_jenis
                FROM penyewaan p
                JOIN pelanggan pl
                    ON p.id_pelanggan = pl.id_pelanggan
                JOIN kendaraan k
                    ON p.nomor_polisi = k.nomor_polisi
                ORDER BY p.id_penyewaan
            """).fetchall()

        return [self._buat_objek(data) for data in hasil]

    def cari(self, id_penyewaan):
        """Mencari penyewaan berdasarkan ID."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute("""
                SELECT
                    p.*,
                    pl.nama AS nama_pelanggan,
                    pl.nomor_telepon,
                    k.merek,
                    k.tarif_harian,
                    k.jenis_kendaraan,
                    k.detail_jenis
                FROM penyewaan p
                JOIN pelanggan pl
                    ON p.id_pelanggan = pl.id_pelanggan
                JOIN kendaraan k
                    ON p.nomor_polisi = k.nomor_polisi
                WHERE p.id_penyewaan = ?
            """, (id_penyewaan,)).fetchone()

        if hasil is None:
            return None

        return self._buat_objek(hasil)

    def _buat_objek(self, data):
        """Mengubah data database menjadi objek penyewaan."""

        pelanggan = Pelanggan(
            data["id_pelanggan"],
            data["nama_pelanggan"],
            data["nomor_telepon"]
        )

        jenis = data["jenis_kendaraan"]
        detail = data["detail_jenis"]

        if jenis == "Mobil":
            kendaraan = Mobil(
                data["nomor_polisi"],
                data["merek"],
                data["tarif_harian"],
                int(detail)
            )

        elif jenis == "Motor":
            kendaraan = Motor(
                data["nomor_polisi"],
                data["merek"],
                data["tarif_harian"],
                detail
            )

        elif jenis == "Van":
            kendaraan = Van(
                data["nomor_polisi"],
                data["merek"],
                data["tarif_harian"],
                int(detail)
            )

        else:
            raise ValueError(f"Jenis kendaraan tidak dikenal: {jenis}")

        penyewaan = Penyewaan(
            data["id_penyewaan"],
            pelanggan,
            kendaraan,
            data["lama_sewa"]
        )

        tagihan = Tagihan(
            data["biaya_sewa"],
            data["biaya_asuransi"]
        )

        penyewaan.atur_tagihan(tagihan)

        # Menyesuaikan status objek dengan data database.
        kendaraan.tandai_disewa()

        if data["status"] == "Selesai":
            penyewaan.kembalikan()

        return penyewaan

    def ubah(self, penyewaan):
        """Memperbarui lama sewa dan informasi tagihan."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute("""
                    UPDATE penyewaan
                    SET lama_sewa = ?,
                        biaya_sewa = ?,
                        biaya_asuransi = ?,
                        total_biaya = ?
                    WHERE id_penyewaan = ?
                    """,
                    (
                        penyewaan.lama_sewa,
                        penyewaan.tagihan.biaya_sewa,
                        penyewaan.tagihan.biaya_asuransi,
                        penyewaan.total_pembayaran,
                        penyewaan.id_penyewaan
                    )
                )

                if hasil.rowcount == 0:
                    return False

        return True

    def hapus(self, id_penyewaan):
        """Menghapus penyewaan yang sudah selesai."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute("""
                    DELETE FROM penyewaan
                    WHERE id_penyewaan = ?
                    AND status = 'Selesai'
                    """, (id_penyewaan,))

                if hasil.rowcount == 0:
                    return False

        return True

    def ubah_status(self, id_penyewaan, status):
        """Memperbarui status penyewaan dan kendaraan."""

        if status not in ("Aktif", "Selesai"):
            raise ValueError(
                "Status harus 'Aktif' atau 'Selesai'."
            )

        with closing(database.buat_koneksi()) as conn:
            with conn:
                data = conn.execute("""
                    SELECT nomor_polisi, status
                    FROM penyewaan
                    WHERE id_penyewaan = ?
                    """, (id_penyewaan,)).fetchone()

                if data is None:
                    return False

                status_lama = data["status"]
                nomor_polisi = data["nomor_polisi"]

                if status_lama == status:
                    return True

                if status == "Aktif":
                    # Pastikan tidak ada penyewaan aktif lain
                    # untuk kendaraan yang sama.
                    aktif_lain = conn.execute("""
                        SELECT COUNT(*)
                        FROM penyewaan
                        WHERE nomor_polisi = ?
                        AND status = 'Aktif'
                        AND id_penyewaan != ?
                        """, (nomor_polisi, id_penyewaan)).fetchone()[0]

                    if aktif_lain > 0:
                        raise ValueError(
                            "Kendaraan masih digunakan penyewaan lain."
                        )

                    kendaraan = conn.execute("""
                        UPDATE kendaraan
                        SET status = 'Disewa'
                        WHERE nomor_polisi = ?
                        AND status = 'Tersedia'
                        """, (nomor_polisi,))

                else:
                    kendaraan = conn.execute("""
                        UPDATE kendaraan
                        SET status = 'Tersedia'
                        WHERE nomor_polisi = ?
                        AND status = 'Disewa'
                        """, (nomor_polisi,))

                if kendaraan.rowcount == 0:
                    raise ValueError(
                        "Status kendaraan tidak sesuai dengan status penyewaan."
                    )

                conn.execute("""
                    UPDATE penyewaan
                    SET status = ?,
                        tanggal_pengembalian = ?
                    WHERE id_penyewaan = ?
                    """,
                    (
                        status,
                        date.today().isoformat() if status == "Selesai" else None,
                        id_penyewaan
                    )
                )

        return True
