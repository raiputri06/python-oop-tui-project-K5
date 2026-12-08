from ..exceptions.kesalahan import DataTidakValidError


class AsuransiMixin:
    TARIF_ASURANSI = 0.05

    def hitung_biaya_asuransi(self, lama_sewa: int) -> int:
        if isinstance(lama_sewa, bool) or not isinstance(lama_sewa, int) or lama_sewa <= 0:
            raise DataTidakValidError("lama_sewa", lama_sewa,
                "Lama sewa untuk perhitungan asuransi harus bilangan bulat positif.")
        return round(self.tarif_harian * self.TARIF_ASURANSI * lama_sewa)

    # Nama method lama tetap tersedia.
    insurance_fee = hitung_biaya_asuransi
