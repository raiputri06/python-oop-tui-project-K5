from ..exceptions.kesalahan import (
    DataTidakValidError,
    KendaraanTidakDitemukanError,
    KendaraanTidakTersediaError,
    PenyewaanTidakDitemukanError,
    StatusPenyewaanError,
)
from ..models.penyewaan import Penyewaan
from ..repositories.kendaraan_repository import KendaraanRepository
from ..repositories.pelanggan_repository import PelangganRepository
from ..repositories.penyewaan_repository import PenyewaanRepository


class PenyewaanService:
    """Mengelola proses penyewaan dan pengembalian kendaraan."""

    def __init__(self):
        self.repository = PenyewaanRepository()
        self.kendaraan_repo = KendaraanRepository()
        self.pelanggan_repo = PelangganRepository()

    def daftar_penyewaan(self):
        return self.repository.semua()

    def cari_penyewaan(self, id_penyewaan):
        data = self.repository.cari(id_penyewaan)
        if data is None:
            raise PenyewaanTidakDitemukanError(id_penyewaan)
        return data

    def buat_penyewaan(self, id_pelanggan, nomor_polisi, lama_hari, pakai_asuransi=False):
        if lama_hari <= 0:
            raise DataTidakValidError("lama_hari", lama_hari, "Lama sewa harus lebih dari 0.")

        pelanggan = self.pelanggan_repo.cari(id_pelanggan.strip().upper())
        if pelanggan is None:
            raise DataTidakValidError("id_pelanggan", id_pelanggan, "Pelanggan tidak ditemukan.")

        plat = nomor_polisi.strip().upper()
        kendaraan = self.kendaraan_repo.cari(plat)
        if kendaraan is None:
            raise KendaraanTidakDitemukanError(plat)
        if not kendaraan.tersedia:
            raise KendaraanTidakTersediaError(plat, f"Kendaraan {plat} sedang disewa.")

        biaya_dasar = kendaraan.tarif_harian * lama_hari
        biaya_asuransi = (
            kendaraan.hitung_asuransi(lama_hari)
            if pakai_asuransi and hasattr(kendaraan, "hitung_asuransi")
            else 0
        )
        total_biaya = biaya_dasar + biaya_asuransi

        transaksi = Penyewaan(
            id_pelanggan=pelanggan.id_pelanggan,
            nomor_polisi=plat,
            lama_hari=lama_hari,
            total_biaya=total_biaya,
            status="Aktif",
        )
        kendaraan.tersedia = False
        self.kendaraan_repo.ubah(kendaraan)
        return self.repository.tambah(transaksi)

    def kembalikan_kendaraan(self, id_penyewaan, hari_terlambat=0, denda_per_hari=50000):
        transaksi = self.cari_penyewaan(id_penyewaan)
        if transaksi.status == "Selesai":
            raise StatusPenyewaanError(id_penyewaan, transaksi.status)

        denda = max(0, hari_terlambat) * denda_per_hari
        tagihan_akhir = transaksi.total_biaya + denda

        kendaraan = self.kendaraan_repo.cari(transaksi.nomor_polisi)
        if kendaraan is not None:
            kendaraan.tersedia = True
            self.kendaraan_repo.ubah(kendaraan)

        self.repository.ubah_status(id_penyewaan, "Selesai")
        return {
            "transaksi": transaksi,
            "denda": denda,
            "tagihan_akhir": tagihan_akhir,
        }
