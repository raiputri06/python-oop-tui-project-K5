from ..exceptions.kesalahan import DataTidakValidError


class Tagihan:
    def __init__(self, biaya_sewa, biaya_asuransi=0):
        for label, nilai in (("Biaya sewa", biaya_sewa), ("Biaya asuransi", biaya_asuransi)):
            if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai < 0:
                raise DataTidakValidError(label, nilai,
                    f"{label} harus bilangan bulat dan tidak boleh negatif.")
        self.__biaya_sewa = biaya_sewa
        self.__biaya_asuransi = biaya_asuransi

    @property
    def biaya_sewa(self):
        return self.__biaya_sewa

    @property
    def biaya_asuransi(self):
        return self.__biaya_asuransi

    @property
    def total_pembayaran(self):
        return self.__biaya_sewa + self.__biaya_asuransi

    @staticmethod
    def format_rupiah(nilai):
        if isinstance(nilai, bool) or not isinstance(nilai, int) or nilai < 0:
            raise DataTidakValidError("nilai_rupiah", nilai, "Nilai Rupiah harus bilangan bulat nonnegatif.")
        return "Rp" + f"{nilai:,}".replace(",", ".")

    def __str__(self):
        return (f"Biaya Sewa   : {self.format_rupiah(self.biaya_sewa)}\n"
                f"Asuransi     : {self.format_rupiah(self.biaya_asuransi)}\n"
                f"Total Biaya  : {self.format_rupiah(self.total_pembayaran)}")

    # Alias kompatibilitas dengan Invoice.
    rent_cost = property(lambda self: self.biaya_sewa)
    insurance_cost = property(lambda self: self.biaya_asuransi)
    total = property(lambda self: self.total_pembayaran)
    to_rupiah = format_rupiah
