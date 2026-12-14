
from contextlib import closing

from ..database.koneksi import database
from ..models.mobil import Mobil
from ..models.motor import Motor
from ..models.van import Van


class KendaraanRepository:
    """Mengelola data kendaraan pada database Rentify."""

    def _ubah_ke_data(self, kendaraan):
        """Mengubah objek kendaraan menjadi data yang siap disimpan."""

        if isinstance(kendaraan, Mobil):
            jenis = "Mobil"
            detail = str(kendaraan.jumlah_kursi)

        elif isinstance(kendaraan, Motor):
            jenis = "Motor"
            detail = kendaraan.jenis_motor

        elif isinstance(kendaraan, Van):
            jenis = "Van"
            detail = str(kendaraan.kapasitas_penumpang)

        else:
            raise TypeError("Jenis objek kendaraan tidak dikenali.")

        status = "Tersedia" if kendaraan.tersedia else "Disewa"

        return (
            kendaraan.nomor_polisi,
            kendaraan.merek,
            kendaraan.tarif_harian,
            jenis,
            detail,
            status
        )

    def _buat_objek(self, data):
        """Mengubah data dari database menjadi objek kendaraan."""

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

        if data["status"] == "Disewa":
            kendaraan.tandai_disewa()

        return kendaraan

    def tambah(self, kendaraan):
        """Menambahkan kendaraan baru ke database."""

        data = self._ubah_ke_data(kendaraan)

        with closing(database.buat_koneksi()) as conn:
            with conn:
                conn.execute(
                    """
                    INSERT INTO kendaraan (
                        nomor_polisi,
                        merek,
                        tarif_harian,
                        jenis_kendaraan,
                        detail_jenis,
                        status
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                    """,
                    data
                )

        return kendaraan

    def semua(self):
        """Mengambil seluruh data kendaraan."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute(
                "SELECT * FROM kendaraan ORDER BY nomor_polisi"
            ).fetchall()

        return [self._buat_objek(data) for data in hasil]

    def cari(self, nomor_polisi):
        """Mencari kendaraan berdasarkan nomor polisi."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute(
                "SELECT * FROM kendaraan WHERE nomor_polisi = ?",
                (nomor_polisi,)
            ).fetchone()

        if hasil is None:
            return None

        return self._buat_objek(hasil)

    def ubah(self, kendaraan):
        """Memperbarui data kendaraan."""

        data = self._ubah_ke_data(kendaraan)

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    """
                    UPDATE kendaraan
                    SET merek = ?,
                        tarif_harian = ?,
                        jenis_kendaraan = ?,
                        detail_jenis = ?,
                        status = ?
                    WHERE nomor_polisi = ?
                    """,
                    (
                        data[1],
                        data[2],
                        data[3],
                        data[4],
                        data[5],
                        data[0]
                    )
                )

                if hasil.rowcount == 0:
                    return False

        return True

    def hapus(self, nomor_polisi):
        """Menghapus kendaraan berdasarkan nomor polisi."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    "DELETE FROM kendaraan WHERE nomor_polisi = ?",
                    (nomor_polisi,)
                )

                if hasil.rowcount == 0:
                    return False

        return True

    def ubah_status(self, nomor_polisi, status):
        """Mengubah status kendaraan menjadi Tersedia atau Disewa."""

        if isinstance(status, bool):
            status_db = "Tersedia" if status else "Disewa"
        elif status in ("Tersedia", "Disewa"):
            status_db = status
        else:
            raise ValueError(
                "Status harus berupa True, False, 'Tersedia', atau 'Disewa'."
            )

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    """
                    UPDATE kendaraan
                    SET status = ?
                    WHERE nomor_polisi = ?
                    """,
                    (status_db, nomor_polisi)
                )

                if hasil.rowcount == 0:
                    return False

        return True
