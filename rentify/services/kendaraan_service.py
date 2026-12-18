from ..exceptions import (
    DataTidakValidError,
    KendaraanTidakDitemukanError,
    KendaraanTidakTersediaError,
)
from ..models import Mobil, Motor, Van
from ..repositories.kendaraan_repository import KendaraanRepository

class KendaraanService:

    def __init__(self):
        self.repository = KendaraanRepository()

    def tambah_kendaraan(self, jenis, nomor_polisi, merek, tarif_harian, detail):
        nomor_polisi = nomor_polisi.strip().upper()

        # Aturan bisnis: plat tidak boleh kembar
        if self.repository.cari(nomor_polisi) is not None:
            raise DataTidakValidError(
                "nomor_polisi", nomor_polisi,
                f"Nomor polisi {nomor_polisi} sudah terdaftar."
            )

        # Service yang membuat objek model sesuai jenisnya
        if jenis == "Mobil":
            kendaraan = Mobil(nomor_polisi, merek, tarif_harian, detail)
        elif jenis == "Motor":
            kendaraan = Motor(nomor_polisi, merek, tarif_harian, detail)
        elif jenis == "Van":
            kendaraan = Van(nomor_polisi, merek, tarif_harian, detail)
        else:
            raise DataTidakValidError(
                "jenis", jenis, "Jenis harus Mobil, Motor, atau Van."
            )

        return self.repository.tambah(kendaraan)
    def daftar_kendaraan(self):
        return self.repository.semua()

    def cari_kendaraan(self, nomor_polisi):
        return self.repository.cari(nomor_polisi)

    def ubah_kendaraan(self, nomor_polisi, merek, tarif_harian, detail):
        nomor_polisi = nomor_polisi.strip().upper()
        kendaraan = self.repository.cari(nomor_polisi)

        if kendaraan is None:
            raise KendaraanTidakDitemukanError(nomor_polisi)

        if not kendaraan.tersedia:
            raise KendaraanTidakTersediaError(
                nomor_polisi,
                f"Kendaraan {nomor_polisi} sedang disewa dan tidak dapat diubah."
            )

        kendaraan.merek = merek
        kendaraan.tarif_harian = tarif_harian

        if isinstance(kendaraan, Mobil):
            kendaraan.jumlah_kursi = detail
        elif isinstance(kendaraan, Motor):
            kendaraan.jenis_motor = detail
        elif isinstance(kendaraan, Van):
            kendaraan.kapasitas_penumpang = detail

        return self.repository.ubah(kendaraan)

    def hapus_kendaraan(self, nomor_polisi):
        nomor_polisi = nomor_polisi.strip().upper()
        kendaraan = self.repository.cari(nomor_polisi)

        if kendaraan is None:
            raise KendaraanTidakDitemukanError(nomor_polisi)

        if not kendaraan.tersedia:
            raise KendaraanTidakTersediaError(
                nomor_polisi,
                f"Kendaraan {nomor_polisi} sedang disewa dan tidak dapat dihapus."
            )

        return self.repository.hapus(nomor_polisi)
        