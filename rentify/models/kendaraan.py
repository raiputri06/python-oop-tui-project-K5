import re
from abc import ABC, abstractmethod
from ..exceptions.kesalahan import DataTidakValidError, KendaraanTidakTersediaError


class Kendaraan(ABC):
    """Kelas abstrak dasar untuk semua jenis kendaraan."""
    _total_dibuat = 0

    def __init__(self, nomor_polisi: str, merek: str, tarif_harian: int):
        if not self.validasi_nomor_polisi(nomor_polisi):
            raise DataTidakValidError("nomor_polisi", nomor_polisi,
                f"Format nomor polisi tidak valid: {nomor_polisi!r}. Contoh: DK 1234 AB.")
        self._nomor_polisi = nomor_polisi.strip()
        self.merek = merek
        self.tarif_harian = tarif_harian
        self.__tersedia = True
        Kendaraan._total_dibuat += 1

    @property
    def nomor_polisi(self):
        return self._nomor_polisi

    @property
    def merek(self):
        return self.__merek

    @merek.setter
    def merek(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise DataTidakValidError("merek", nilai, "Merek kendaraan tidak boleh kosong.")
        self.__merek = nilai.strip()

    @property
    def tarif_harian(self):
        return self.__tarif_harian

    @tarif_harian.setter
    def tarif_harian(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai <= 0:
            raise DataTidakValidError("tarif_harian", nilai, "Tarif harian harus bilangan bulat positif.")
        self.__tarif_harian = nilai

    @property
    def tersedia(self):
        return self.__tersedia

    def tandai_disewa(self):
        if not self.__tersedia:
            raise KendaraanTidakTersediaError(self.nomor_polisi,
                f"{self.merek} ({self.nomor_polisi}) sedang disewa.")
        self.__tersedia = False

    def tandai_dikembalikan(self):
        if self.__tersedia:
            raise KendaraanTidakTersediaError(self.nomor_polisi,
                f"{self.merek} ({self.nomor_polisi}) tidak sedang disewa.")
        self.__tersedia = True

    @staticmethod
    def validasi_nomor_polisi(nomor):
        return isinstance(nomor, str) and re.fullmatch(r"[A-Z]{1,2} \d{1,4} [A-Z]{1,3}", nomor.strip()) is not None

    @classmethod
    def jumlah_kendaraan_dibuat(cls):
        return Kendaraan._total_dibuat

    @abstractmethod
    def informasi_kendaraan(self):
        """Mengembalikan informasi khusus sesuai jenis kendaraan."""

    def __str__(self):
        return self.informasi_kendaraan()

    def __repr__(self):
        return f"{type(self).__name__}(nomor_polisi={self.nomor_polisi!r}, merek={self.merek!r})"

    def __eq__(self, other):
        if not isinstance(other, Kendaraan):
            return NotImplemented
        return self.nomor_polisi == other.nomor_polisi

    def __hash__(self):
        return hash(self.nomor_polisi)

    # Properti alias untuk menjaga kompatibilitas dengan kode lama.
    plate_number = property(lambda self: self.nomor_polisi)
    brand = property(lambda self: self.merek, lambda self, v: setattr(self, "merek", v))
    daily_rate = property(lambda self: self.tarif_harian, lambda self, v: setattr(self, "tarif_harian", v))
    is_available = property(lambda self: self.tersedia)
    is_valid_plate = validasi_nomor_polisi
    get_total_created = jumlah_kendaraan_dibuat
    mark_rented = tandai_disewa
    mark_returned = tandai_dikembalikan
    def describe(self):
        return self.informasi_kendaraan()
