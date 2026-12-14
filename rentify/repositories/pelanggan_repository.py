
from contextlib import closing

from ..database.koneksi import database
from ..models.pelanggan import Pelanggan


class PelangganRepository:
    """Mengelola data pelanggan pada database Rentify."""

    def tambah(self, pelanggan):
        """Menambahkan pelanggan baru."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                conn.execute(
                    """
                    INSERT INTO pelanggan (
                        id_pelanggan,
                        nama,
                        nomor_telepon
                    )
                    VALUES (?, ?, ?)
                    """,
                    (
                        pelanggan.id_pelanggan,
                        pelanggan.nama,
                        pelanggan.nomor_telepon
                    )
                )

        return pelanggan

    def semua(self):
        """Mengambil seluruh data pelanggan."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute(
                "SELECT * FROM pelanggan ORDER BY id_pelanggan"
            ).fetchall()

        return [
            Pelanggan(
                data["id_pelanggan"],
                data["nama"],
                data["nomor_telepon"]
            )
            for data in hasil
        ]

    def cari(self, id_pelanggan):
        """Mencari pelanggan berdasarkan ID."""

        with closing(database.buat_koneksi()) as conn:
            hasil = conn.execute(
                """
                SELECT * FROM pelanggan
                WHERE id_pelanggan = ?
                """,
                (id_pelanggan,)
            ).fetchone()

        if hasil is None:
            return None

        return Pelanggan(
            hasil["id_pelanggan"],
            hasil["nama"],
            hasil["nomor_telepon"]
        )

    def ubah(self, pelanggan):
        """Memperbarui data pelanggan."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    """
                    UPDATE pelanggan
                    SET nama = ?,
                        nomor_telepon = ?
                    WHERE id_pelanggan = ?
                    """,
                    (
                        pelanggan.nama,
                        pelanggan.nomor_telepon,
                        pelanggan.id_pelanggan
                    )
                )

                if hasil.rowcount == 0:
                    return False

        return True

    def hapus(self, id_pelanggan):
        """Menghapus pelanggan berdasarkan ID."""

        with closing(database.buat_koneksi()) as conn:
            with conn:
                hasil = conn.execute(
                    """
                    DELETE FROM pelanggan
                    WHERE id_pelanggan = ?
                    """,
                    (id_pelanggan,)
                )

                if hasil.rowcount == 0:
                    return False

        return True
