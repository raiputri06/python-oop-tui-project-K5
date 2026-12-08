from .kendaraan import Kendaraan
from .asuransi_mixin import AsuransiMixin
from ..exceptions.kesalahan import DataTidakValidError


class Van(AsuransiMixin, Kendaraan):
    TYPE_NAME = "Van"
    def __init__(self, nomor_polisi, merek, tarif_harian, kapasitas_penumpang):
        super().__init__(nomor_polisi, merek, tarif_harian)
        self.kapasitas_penumpang = kapasitas_penumpang

    @property
    def kapasitas_penumpang(self):
        return self.__kapasitas_penumpang

    @kapasitas_penumpang.setter
    def kapasitas_penumpang(self, nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai <= 0:
            raise DataTidakValidError("kapasitas_penumpang", nilai, "Kapasitas penumpang harus bilangan bulat positif.")
        self.__kapasitas_penumpang = nilai

    def informasi_kendaraan(self):
        return f"Van {self.merek} | Plat: {self.nomor_polisi} | Kapasitas: {self.kapasitas_penumpang} orang"

    capacity = property(lambda self: self.kapasitas_penumpang, lambda self, v: setattr(self, "kapasitas_penumpang", v))
    _extra_info = lambda self: f"Kapasitas: {self.kapasitas_penumpang} orang"
