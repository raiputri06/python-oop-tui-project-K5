from ..exceptions.kesalahan import DataTidakValidError


class Pelanggan:
    def __init__(self, id_pelanggan, nama, nomor_telepon):
        if not isinstance(id_pelanggan, str) or not id_pelanggan.strip():
            raise DataTidakValidError("id_pelanggan", id_pelanggan, "ID pelanggan tidak boleh kosong.")
        self.__id_pelanggan = id_pelanggan.strip()
        self.nama = nama
        self.nomor_telepon = nomor_telepon

    @property
    def id_pelanggan(self):
        return self.__id_pelanggan

    @property
    def nama(self):
        return self.__nama

    @nama.setter
    def nama(self, nilai):
        if not isinstance(nilai, str) or not nilai.strip():
            raise DataTidakValidError("nama", nilai, "Nama pelanggan tidak boleh kosong.")
        self.__nama = nilai.strip()

    @property
    def nomor_telepon(self):
        return self.__nomor_telepon

    @nomor_telepon.setter
    def nomor_telepon(self, nilai):
        if not self.validasi_telepon(nilai):
            raise DataTidakValidError("nomor_telepon", nilai,
                "Nomor telepon harus terdiri dari 10-13 digit angka.")
        self.__nomor_telepon = nilai

    @staticmethod
    def validasi_telepon(nilai):
        return isinstance(nilai, str) and nilai.isdigit() and 10 <= len(nilai) <= 13

    @classmethod
    def dari_string(cls, id_pelanggan, teks):
        if not isinstance(teks, str) or teks.count(";") != 1:
            raise DataTidakValidError("teks_pelanggan", teks, "Format harus 'Nama;NomorTelepon'.")
        nama, telepon = teks.split(";")
        return cls(id_pelanggan, nama.strip(), telepon.strip())

    def __str__(self):
        return f"{self.id_pelanggan} - {self.nama} ({self.nomor_telepon})"

    def __repr__(self):
        return f"Pelanggan(id_pelanggan={self.id_pelanggan!r}, nama={self.nama!r})"

    # Alias untuk kode lama.
    customer_id = property(lambda self: self.id_pelanggan)
    name = property(lambda self: self.nama, lambda self, v: setattr(self, "nama", v))
    phone = property(lambda self: self.nomor_telepon, lambda self, v: setattr(self, "nomor_telepon", v))
    is_valid_phone = validasi_telepon
    from_string = dari_string
