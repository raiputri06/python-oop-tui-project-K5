class KesalahanRental(Exception):
    """Induk seluruh kesalahan pada sistem rental."""

    def __init__(self, message="Terjadi kesalahan pada proses rental."):
        self.message = message
        super().__init__(message)


class DataTidakValidError(KesalahanRental):
    def __init__(self, field, value, message):
        self.field, self.value = field, value
        super().__init__(message)


class KendaraanTidakDitemukanError(KesalahanRental):
    def __init__(self, nomor_polisi, message=""):
        self.nomor_polisi = nomor_polisi
        self.plate_number = nomor_polisi  # kompatibilitas kode lama
        super().__init__(message or f"Kendaraan dengan plat {nomor_polisi} tidak ditemukan.")


class KendaraanTidakTersediaError(KesalahanRental):
    def __init__(self, nomor_polisi, message=""):
        self.nomor_polisi = nomor_polisi
        self.plate_number = nomor_polisi
        super().__init__(message or f"Kendaraan {nomor_polisi} tidak tersedia.")


class PenyewaanTidakDitemukanError(KesalahanRental):
    def __init__(self, id_penyewaan, message=""):
        self.id_penyewaan = id_penyewaan
        self.rental_id = id_penyewaan
        super().__init__(message or f"Penyewaan {id_penyewaan} tidak ditemukan.")


class StatusPenyewaanError(KesalahanRental):
    def __init__(self, id_penyewaan, status, message=""):
        self.id_penyewaan, self.status = id_penyewaan, status
        self.rental_id = id_penyewaan
        super().__init__(message or f"Penyewaan {id_penyewaan} berstatus {status}; operasi tidak dapat dilakukan.")


# Alias agar modul service/repository lama tetap dapat berjalan.
RentalError = KesalahanRental
InvalidDataError = DataTidakValidError
VehicleNotFoundError = KendaraanTidakDitemukanError
VehicleUnavailableError = KendaraanTidakTersediaError
RentalNotFoundError = PenyewaanTidakDitemukanError
RentalStateError = StatusPenyewaanError
