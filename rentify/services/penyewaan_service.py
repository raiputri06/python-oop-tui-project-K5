from ..repositories.penyewaan_repository import PenyewaanRepository
from ..exceptions.kesalahan import (
    PenyewaanTidakDitemukanError,
    StatusPenyewaanError
)


class PenyewaanService:
    """Mengelola proses penyewaan kendaraan."""

    def __init__(self):
        self.repository = PenyewaanRepository()

    def tambah_penyewaan(self, penyewaan):
        """Menambahkan penyewaan baru."""
        return self.repository.tambah(penyewaan)

    def daftar_penyewaan(self):
        """Mengambil seluruh daftar penyewaan."""
        return self.repository.semua()

    def cari_penyewaan(self, id_penyewaan):
        """Mencari penyewaan berdasarkan ID."""
        penyewaan = self.repository.cari(id_penyewaan)

        if penyewaan is None:
            raise PenyewaanTidakDitemukanError(id_penyewaan)

        return penyewaan

    def ubah_penyewaan(self, penyewaan):
        """Memperbarui data penyewaan."""
        self.cari_penyewaan(penyewaan.id_penyewaan)
        return self.repository.ubah(penyewaan)

    def kembalikan_kendaraan(self, id_penyewaan):
        """Menyelesaikan proses penyewaan."""
        penyewaan = self.cari_penyewaan(id_penyewaan)

        if penyewaan.status == "Selesai":
            raise StatusPenyewaanError(
                id_penyewaan,
                penyewaan.status
            )

        return self.repository.ubah_status(
            id_penyewaan,
            "Selesai"
        )

    def hapus_penyewaan(self, id_penyewaan):
        """Menghapus data penyewaan yang sudah selesai."""
        self.cari_penyewaan(id_penyewaan)

        return self.repository.hapus(id_penyewaan)