# Pengelola kendaraan dan transaksi rental.

from rentify.models import (
    Kendaraan,
    Pelanggan,
    Penyewaan,
    Tagihan
)

from rentify.exceptions import (
    DataTidakValidError,
    KendaraanTidakDitemukanError,
    PenyewaanTidakDitemukanError
)


class PengelolaRental:

    def __init__(self):
        self.__kendaraan = {}
        self.__penyewaan = {}
        self.__nomor_penyewaan_berikutnya = 1

    def daftarkan_kendaraan(self, kendaraan: Kendaraan) -> None:
        if not isinstance(kendaraan, Kendaraan):
            raise DataTidakValidError(
                "kendaraan",
                kendaraan,
                "Hanya objek kendaraan yang dapat didaftarkan."
            )

        if kendaraan.nomor_polisi in self.__kendaraan:
            raise DataTidakValidError(
                "nomor_polisi",
                kendaraan.nomor_polisi,
                "Kendaraan dengan nomor polisi tersebut sudah terdaftar."
            )

        self.__kendaraan[kendaraan.nomor_polisi] = kendaraan

    def cari_kendaraan(self, nomor_polisi: str) -> Kendaraan:
        try:
            return self.__kendaraan[nomor_polisi]
        except (KeyError, TypeError) as error:
            raise KendaraanTidakDitemukanError(
                nomor_polisi
            ) from error

    def lakukan_penyewaan(
        self,
        nomor_polisi: str,
        pelanggan: Pelanggan,
        lama_sewa: int
    ) -> Penyewaan:

        if not isinstance(pelanggan, Pelanggan):
            raise DataTidakValidError(
                "pelanggan",
                pelanggan,
                "Data pelanggan tidak valid."
            )

        kendaraan = self.cari_kendaraan(nomor_polisi)

        penyewaan = Penyewaan(
            f"R{self.__nomor_penyewaan_berikutnya:03d}",
            pelanggan,
            kendaraan,
            lama_sewa
        )

        penyewaan.mulai()

        self.__penyewaan[penyewaan.id_penyewaan] = penyewaan
        self.__nomor_penyewaan_berikutnya += 1

        return penyewaan

    def kembalikan_kendaraan(self, id_penyewaan: str) -> Penyewaan:
        penyewaan = self.__cari_penyewaan(id_penyewaan)
        penyewaan.kembalikan()
        return penyewaan

    def __cari_penyewaan(self, id_penyewaan: str) -> Penyewaan:
        try:
            return self.__penyewaan[id_penyewaan]
        except (KeyError, TypeError) as error:
            raise PenyewaanTidakDitemukanError(
                id_penyewaan
            ) from error

    def tampilkan_daftar_kendaraan(self) -> None:
        print("\n========== DAFTAR KENDARAAN ==========")

        for nomor, kendaraan in enumerate(
            self.__kendaraan.values(), start=1
        ):
            status = "Tersedia" if kendaraan.tersedia else "Disewa"

            print(f"{nomor}. {kendaraan}")
            print(
                f"   Harga: {Tagihan.format_rupiah(kendaraan.tarif_harian)}"
                f"/hari | Status: {status}"
            )

        print("======================================")

    def tampilkan_daftar_transaksi(self) -> None:
        print("\n========== DAFTAR TRANSAKSI ==========")

        for penyewaan in self.__penyewaan.values():
            print(
                f"{penyewaan} | Total: "
                f"{Tagihan.format_rupiah(penyewaan.total_pembayaran)}"
            )

        print("======================================")


# Alias sementara agar kode lama tetap kompatibel.
RentalManager = PengelolaRental

PengelolaRental.add_vehicle = PengelolaRental.daftarkan_kendaraan
PengelolaRental.find_vehicle = PengelolaRental.cari_kendaraan
PengelolaRental.rent_vehicle = PengelolaRental.lakukan_penyewaan
PengelolaRental.return_vehicle = PengelolaRental.kembalikan_kendaraan
PengelolaRental.show_vehicles = PengelolaRental.tampilkan_daftar_kendaraan
PengelolaRental.show_transactions = PengelolaRental.tampilkan_daftar_transaksi