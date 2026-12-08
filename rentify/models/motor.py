from .kendaraan import Kendaraan
from ..exceptions.kesalahan import DataTidakValidError


class Motor(Kendaraan):
    TYPE_NAME = "Motor"
    def __init__(self, nomor_polisi, merek, tarif_harian, jenis_motor):
        super().__init__(nomor_polisi, merek, tarif_harian)
        self.jenis_motor = jenis_motor

    @property
    def jenis_motor(self):
        return self.__jenis_motor

    @jenis_motor.setter
    def jenis_motor(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise DataTidakValidError("jenis_motor", nilai, "Jenis motor tidak boleh kosong.")
        self.__jenis_motor = nilai.strip()

    def informasi_kendaraan(self):
        return f"Motor {self.merek} | Plat: {self.nomor_polisi} | Jenis: {self.jenis_motor}"

    motor_type = property(lambda self: self.jenis_motor, lambda self, v: setattr(self, "jenis_motor", v))
    _extra_info = lambda self: f"Jenis: {self.jenis_motor}"
