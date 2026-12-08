from .kendaraan import Kendaraan
from .asuransi_mixin import AsuransiMixin
from ..exceptions.kesalahan import DataTidakValidError


class Mobil(AsuransiMixin, Kendaraan):
    TYPE_NAME = "Mobil"
    def __init__(self, nomor_polisi, merek, tarif_harian, jumlah_kursi):
        super().__init__(nomor_polisi, merek, tarif_harian)
        self.jumlah_kursi = jumlah_kursi

    @property
    def jumlah_kursi(self):
        return self.__jumlah_kursi

    @jumlah_kursi.setter
    def jumlah_kursi(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai <= 0:
            raise DataTidakValidError("jumlah_kursi", nilai, "Jumlah kursi harus bilangan bulat positif.")
        self.__jumlah_kursi = nilai

    def informasi_kendaraan(self):
        return f"Mobil {self.merek} | Plat: {self.nomor_polisi} | Kursi: {self.jumlah_kursi} orang"

    # Alias kompatibilitas.
    seats = property(lambda self: self.jumlah_kursi, lambda self, v: setattr(self, "jumlah_kursi", v))
    _extra_info = lambda self: f"Kursi: {self.jumlah_kursi} orang"
