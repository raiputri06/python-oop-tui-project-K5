from ..repositories.pelanggan_repository import PelangganRepository
from ..models.pelanggan import Pelanggan
from ..exceptions.kesalahan import DataTidakValidError


class PelangganService:
    """Mengatur proses bisnis pelanggan Rentify."""

    def __init__(self):
        self.repository = PelangganRepository()

    def tambah_pelanggan(self, pelanggan):
        """Menambahkan pelanggan baru."""

        if not isinstance(pelanggan, Pelanggan):
            raise DataTidakValidError(
                "pelanggan", pelanggan,
                "Objek pelanggan tidak valid."
            )

        if self.repository.cari(pelanggan.id_pelanggan):
            raise DataTidakValidError(
                "id_pelanggan",
                pelanggan.id_pelanggan,
                "ID pelanggan sudah terdaftar."
            )

        return self.repository.tambah(pelanggan)

    def daftar_pelanggan(self):
        """Menampilkan seluruh pelanggan."""
        return self.repository.semua()

    def cari_pelanggan(self, id_pelanggan):
        """Mencari pelanggan berdasarkan ID."""

        pelanggan = self.repository.cari(id_pelanggan)

        if pelanggan is None:
            raise DataTidakValidError(
                "id_pelanggan",
                id_pelanggan,
                "Pelanggan tidak ditemukan."
            )

        return pelanggan

    def ubah_pelanggan(self, pelanggan):
        """Mengubah data pelanggan."""

        if not isinstance(pelanggan, Pelanggan):
            raise DataTidakValidError(
                "pelanggan", pelanggan,
                "Objek pelanggan tidak valid."
            )

        self.cari_pelanggan(pelanggan.id_pelanggan)

        return self.repository.ubah(pelanggan)

    def hapus_pelanggan(self, id_pelanggan):
        """Menghapus pelanggan berdasarkan ID."""

        self.cari_pelanggan(id_pelanggan)

        return self.repository.hapus(id_pelanggan)