from .kendaraan import Kendaraan
from .asuransi_mixin import AsuransiMixin
from .pelanggan import Pelanggan
from .tagihan import Tagihan
from ..exceptions.kesalahan import DataTidakValidError, StatusPenyewaanError


class Penyewaan:
    STATUS_AKTIF = "Aktif"
    STATUS_SELESAI = "Selesai"

    def __init__(self, id_penyewaan, pelanggan, kendaraan, lama_sewa):
        if not isinstance(id_penyewaan, str) or not id_penyewaan.strip():
            raise DataTidakValidError("id_penyewaan", id_penyewaan, "ID penyewaan tidak boleh kosong.")
        if not isinstance(pelanggan, Pelanggan):
            raise DataTidakValidError("pelanggan", pelanggan, "Data pelanggan tidak valid.")
        if not isinstance(kendaraan, Kendaraan):
            raise DataTidakValidError("kendaraan", kendaraan, "Data kendaraan tidak valid.")
        if isinstance(lama_sewa, bool) or not isinstance(lama_sewa, int) or lama_sewa <= 0:
            raise DataTidakValidError("lama_sewa", lama_sewa, "Lama sewa harus bilangan bulat lebih dari 0 hari.")
        self.__id_penyewaan = id_penyewaan.strip()
        self.__pelanggan, self.__kendaraan = pelanggan, kendaraan
        self.__lama_sewa = lama_sewa
        self.__status = self.STATUS_AKTIF
        asuransi = kendaraan.hitung_biaya_asuransi(lama_sewa) if isinstance(kendaraan, AsuransiMixin) else 0
        self.__tagihan = Tagihan(kendaraan.tarif_harian * lama_sewa, asuransi)

    @property
    def id_penyewaan(self): return self.__id_penyewaan
    @property
    def pelanggan(self): return self.__pelanggan
    @property
    def kendaraan(self): return self.__kendaraan
    @property
    def lama_sewa(self): return self.__lama_sewa
    @property
    def status(self): return self.__status
    @property
    def tagihan(self): return self.__tagihan
    @property
    def total_pembayaran(self): return self.__tagihan.total_pembayaran
    @property
    def aktif(self): return self.__status == self.STATUS_AKTIF

# TAMBAHKAN METHOD INI
    def atur_tagihan(self, tagihan):
        if not isinstance(tagihan, Tagihan):
            raise DataTidakValidError(
                "tagihan", tagihan, "Objek tagihan tidak valid."
         )
        self.__tagihan = tagihan

    def mulai(self):
        if not self.aktif:
            raise StatusPenyewaanError(
                self.id_penyewaan,
                self.status,
                f"Penyewaan {self.id_penyewaan} tidak dapat dimulai karena statusnya bukan Aktif."
            )
        self.__kendaraan.tandai_disewa()

    def kembalikan(self):
        if not self.aktif:
            raise StatusPenyewaanError(self.id_penyewaan, self.status,
                f"Penyewaan {self.id_penyewaan} sudah selesai dan tidak dapat dikembalikan lagi.")
        self.__kendaraan.tandai_dikembalikan()
        self.__status = self.STATUS_SELESAI

    def struk(self):
        return "\n".join([
            "========== STRUK RENTAL ==========",
            f"ID Rental    : {self.id_penyewaan}",
            f"Pelanggan    : {self.pelanggan.nama}",
            f"Kendaraan    : {self.kendaraan.merek} ({self.kendaraan.nomor_polisi})",
            f"Lama Sewa    : {self.lama_sewa} hari",
            str(self.tagihan),
            f"Status       : {self.status}",
            "==================================",
        ])

    def __str__(self):
        return f"[{self.id_penyewaan}] {self.pelanggan.nama} - {self.kendaraan.merek} ({self.status})"

    # Alias agar RentalManager/main lama tetap kompatibel.
    rental_id = property(lambda self: self.id_penyewaan)
    customer = property(lambda self: self.pelanggan)
    vehicle = property(lambda self: self.kendaraan)
    is_active = property(lambda self: self.aktif)
    total_price = property(lambda self: self.total_pembayaran)
    start = mulai
    finish = kembalikan
    receipt = struk
