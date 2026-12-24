import sqlite3

from ..repositories.pelanggan_repository import PelangganRepository
from ..models.pelanggan import Pelanggan
from ..exceptions.kesalahan import DataTidakValidError, KesalahanRental

class PelangganService:
    """Mengatur proses bisnis pelanggan Rentify."""

    def __init__(self):
        self.repository = PelangganRepository()

    def tambah_pelanggan(self, nama, nomor_telepon):
        """Menambahkan pelanggan baru dengan ID otomatis."""

        id_pelanggan = self._buat_id_baru()
        nomor_telepon = nomor_telepon.replace(" ", "").replace("-", "")

        # Model memvalidasi ID, nama, dan nomor telepon
        pelanggan = Pelanggan(id_pelanggan, nama, nomor_telepon)

        return self.repository.tambah(pelanggan)

    def _buat_id_baru(self):
        """Membuat ID berurutan: P001, P002, dan seterusnya."""

        angka = []

        for pelanggan in self.repository.semua():
            id_lama = pelanggan.id_pelanggan
            if id_lama.startswith("P") and id_lama[1:].isdigit():
                angka.append(int(id_lama[1:]))

        return f"P{max(angka, default=0) + 1:03d}"
        
    def cari_nama(self, kata_kunci):
        """Mencari pelanggan berdasarkan nama atau ID."""

        kata = kata_kunci.strip().lower()

        if not kata:
            raise DataTidakValidError(
                "kata_kunci", kata_kunci,
                "Kata kunci pencarian tidak boleh kosong."
            )

        return [
            pelanggan
            for pelanggan in self.repository.semua()
            if kata in pelanggan.nama.lower()
            or kata in pelanggan.id_pelanggan.lower()
        ]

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

    def ubah_pelanggan(self, id_pelanggan, nama, nomor_telepon):
        """Mengubah data pelanggan."""

        pelanggan = self.cari_pelanggan(id_pelanggan)

        pelanggan.nama = nama
        pelanggan.nomor_telepon = nomor_telepon.replace(" ", "").replace("-", "")

        return self.repository.ubah(pelanggan)
        
    def hapus_pelanggan(self, id_pelanggan):
        """Menghapus pelanggan berdasarkan ID."""

        self.cari_pelanggan(id_pelanggan)

        try:
            return self.repository.hapus(id_pelanggan)
        except sqlite3.IntegrityError as error:
            raise KesalahanRental(
                f"Pelanggan {id_pelanggan} tidak dapat dihapus karena "
                "sudah memiliki riwayat penyewaan."
            ) from error

        def validasi_nomor_telepon(self, nomor_telepon):
            if not nomor_telepon.isdigit():
                raise DataTidakValidError(
                    "nomor_telepon",
                    nomor_telepon,
                    "Nomor telepon hanya boleh berisi angka."
                )

            if len(nomor_telepon) != 13:
                raise DataTidakValidError(
                    "nomor_telepon",
                    nomor_telepon,
                    "Nomor telepon harus tepat 13 angka."
                )