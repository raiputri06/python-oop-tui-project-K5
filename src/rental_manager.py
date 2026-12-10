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


class RentalManager:

    def __init__(self):
        self.__vehicles = {}
        self.__rentals = {}
        self.__next_rental_no = 1

    def add_vehicle(self, vehicle: Kendaraan) -> None:
        if not isinstance(vehicle, Kendaraan):
            raise DataTidakValidError(
                "kendaraan",
                vehicle,
                "Hanya objek kendaraan yang dapat didaftarkan."
            )

        if vehicle.nomor_polisi in self.__vehicles:
            raise DataTidakValidError(
                "nomor_polisi",
                vehicle.nomor_polisi,
                "Kendaraan dengan nomor polisi tersebut sudah terdaftar."
            )

        self.__vehicles[vehicle.nomor_polisi] = vehicle

    def find_vehicle(self, plate_number: str) -> Kendaraan:
        try:
            return self.__vehicles[plate_number]
        except (KeyError, TypeError) as error:
            raise KendaraanTidakDitemukanError(
                plate_number
            ) from error

    def rent_vehicle(
        self,
        plate_number: str,
        customer: Pelanggan,
        days: int
    ) -> Penyewaan:

        if not isinstance(customer, Pelanggan):
            raise DataTidakValidError(
                "pelanggan",
                customer,
                "Data pelanggan tidak valid."
            )

        vehicle = self.find_vehicle(plate_number)

        rental = Penyewaan(
            f"R{self.__next_rental_no:03d}",
            customer,
            vehicle,
            days
        )

        rental.mulai()

        self.__rentals[rental.id_penyewaan] = rental
        self.__next_rental_no += 1

        return rental

    def return_vehicle(self, rental_id: str) -> Penyewaan:
        rental = self.__find_rental(rental_id)
        rental.kembalikan()
        return rental

    def __find_rental(self, rental_id: str) -> Penyewaan:
        try:
            return self.__rentals[rental_id]
        except (KeyError, TypeError) as error:
            raise PenyewaanTidakDitemukanError(
                rental_id
            ) from error

    def show_vehicles(self) -> None:
        print("\n========== DAFTAR KENDARAAN ==========")

        for number, vehicle in enumerate(
            self.__vehicles.values(), start=1
        ):
            status = "Tersedia" if vehicle.tersedia else "Disewa"

            print(f"{number}. {vehicle}")
            print(
                f"   Harga: {Tagihan.format_rupiah(vehicle.tarif_harian)}"
                f"/hari | Status: {status}"
            )

        print("======================================")

    def show_transactions(self) -> None:
        print("\n========== DAFTAR TRANSAKSI ==========")

        for rental in self.__rentals.values():
            print(
                f"{rental} | Total: "
                f"{Tagihan.format_rupiah(rental.total_pembayaran)}"
            )

        print("======================================")