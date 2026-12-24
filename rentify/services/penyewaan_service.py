
import sqlite3

from ..exceptions.kesalahan import (
    DataTidakValidError,
    KendaraanTidakDitemukanError,
    KendaraanTidakTersediaError,
    KesalahanRental,
    PenyewaanTidakDitemukanError,
)
from ..models.asuransi_mixin import AsuransiMixin
from ..models.penyewaan import Penyewaan
from ..models.tagihan import Tagihan
from ..repositories.kendaraan_repository import KendaraanRepository
from ..repositories.pelanggan_repository import PelangganRepository
from ..repositories.penyewaan_repository import PenyewaanRepository


class PenyewaanService:
    """Mengelola proses penyewaan dan pengembalian kendaraan."""

    def __init__(self):
        self.repository = PenyewaanRepository()
        self.kendaraan_repo = KendaraanRepository()
        self.pelanggan_repo = PelangganRepository()

    # ---------- membaca data ----------

    def daftar_penyewaan(self):
        return self.repository.semua()

    def daftar_aktif(self):
        return [
            p for p in self.repository.semua()
            if p.aktif
        ]

    def daftar_kendaraan_tersedia(self):
        return [
            k for k in self.kendaraan_repo.semua()
            if k.tersedia
        ]

    def daftar_semua_kendaraan(self):
        """Mengambil semua kendaraan beserta statusnya."""
        return self.kendaraan_repo.semua()

    def daftar_pelanggan(self):
        return self.pelanggan_repo.semua()

    def cari_penyewaan(self, id_penyewaan):
        id_bersih = id_penyewaan.strip().upper()
        data = self.repository.cari(id_bersih)

        if data is None:
            raise PenyewaanTidakDitemukanError(id_bersih)

        return data

    def cari_pelanggan(self, id_pelanggan):
        id_bersih = id_pelanggan.strip().upper()
        pelanggan = self.pelanggan_repo.cari(id_bersih)

        if pelanggan is None:
            raise DataTidakValidError(
                "id_pelanggan",
                id_pelanggan,
                "Pelanggan tidak ditemukan."
            )

        return pelanggan

    def cari_kendaraan_tersedia(self, nomor_polisi):
        plat = nomor_polisi.strip().upper()
        kendaraan = self.kendaraan_repo.cari(plat)

        if kendaraan is None:
            raise KendaraanTidakDitemukanError(plat)

        if not kendaraan.tersedia:
            raise KendaraanTidakTersediaError(
                plat,
                f"Kendaraan {plat} sedang disewa."
            )

        return kendaraan

    # ---------- perhitungan biaya ----------

    def punya_asuransi(self, kendaraan):
        return isinstance(kendaraan, AsuransiMixin)

    def hitung_tagihan(
        self,
        kendaraan,
        lama_hari,
        pakai_asuransi=False
    ):
        if lama_hari <= 0:
            raise DataTidakValidError(
                "lama_hari",
                lama_hari,
                "Lama sewa harus lebih dari 0 hari."
            )

        biaya_sewa = kendaraan.tarif_harian * lama_hari
        biaya_asuransi = 0

        if pakai_asuransi and self.punya_asuransi(kendaraan):
            biaya_asuransi = kendaraan.hitung_biaya_asuransi(
                lama_hari
            )

        return Tagihan(biaya_sewa, biaya_asuransi)

    def _buat_id_baru(self):
        angka = []

        for penyewaan in self.repository.semua():
            id_lama = penyewaan.id_penyewaan

            if id_lama.startswith("R") and id_lama[1:].isdigit():
                angka.append(int(id_lama[1:]))

        return f"R{max(angka, default=0) + 1:03d}"

    # ---------- proses penyewaan ----------

    def buat_penyewaan(
        self,
        id_pelanggan,
        nomor_polisi,
        lama_hari,
        pakai_asuransi=False
    ):
        pelanggan = self.cari_pelanggan(id_pelanggan)
        kendaraan = self.cari_kendaraan_tersedia(nomor_polisi)

        tagihan = self.hitung_tagihan(
            kendaraan,
            lama_hari,
            pakai_asuransi
        )

        penyewaan = Penyewaan(
            self._buat_id_baru(),
            pelanggan,
            kendaraan,
            lama_hari
        )

        penyewaan.atur_tagihan(tagihan)
        penyewaan.mulai()

        try:
            return self.repository.tambah(penyewaan)

        except ValueError as error:
            raise KendaraanTidakTersediaError(
                kendaraan.nomor_polisi,
                str(error)
            ) from error

        except sqlite3.Error as error:
            raise KesalahanRental(
                "Terjadi kesalahan database saat membuat penyewaan."
            ) from error

    def kembalikan_kendaraan(
        self,
        id_penyewaan,
        hari_terlambat=0,
        denda_per_hari=50000
    ):
        penyewaan = self.cari_penyewaan(id_penyewaan)
        penyewaan.kembalikan()

        try:
            self.repository.ubah_status(
                penyewaan.id_penyewaan,
                "Selesai"
            )

        except ValueError as error:
            raise KesalahanRental(
                f"Pengembalian {penyewaan.id_penyewaan} gagal: {error}"
            ) from error

        except sqlite3.Error as error:
            raise KesalahanRental(
                "Terjadi kesalahan database saat mengembalikan kendaraan."
            ) from error

        denda = max(0, hari_terlambat) * denda_per_hari

        return {
            "transaksi": penyewaan,
            "denda": denda,
            "tagihan_akhir": penyewaan.total_pembayaran + denda,
        }
