import unittest

from rentify.models import (
    Mobil,
    Motor,
    Van,
    Pelanggan,
    Penyewaan,
    Tagihan
)

from rentify.exceptions.kesalahan import DataTidakValidError


class TestRentify(unittest.TestCase):

    def setUp(self):
        self.mobil = Mobil(
            "DK 1234 AB",
            "Toyota Avanza",
            200000,
            7
        )

        self.pelanggan = Pelanggan(
            "P001",
            "Devi",
            "081234567890"
        )

    def test_mobil(self):
        self.assertEqual(self.mobil.merek, "Toyota Avanza")
        self.assertEqual(self.mobil.jumlah_kursi, 7)

    def test_motor(self):
        motor = Motor(
            "DK 1234 CD",
            "Honda Vario",
            100000,
            "Matic"
        )
        self.assertEqual(motor.jenis_motor, "Matic")

    def test_van(self):
        van = Van(
            "DK 5555 AB",
            "Toyota Hiace",
            350000,
            15
        )
        self.assertEqual(van.kapasitas_penumpang, 15)

    def test_pelanggan(self):
        self.assertEqual(self.pelanggan.nama, "Devi")
        self.assertEqual(
            self.pelanggan.nomor_telepon,
            "081234567890"
        )

    def test_penyewaan(self):
        penyewaan = Penyewaan(
            "R001",
            self.pelanggan,
            self.mobil,
            2
        )

        self.assertEqual(penyewaan.status, "Aktif")

        penyewaan.mulai()
        self.assertFalse(self.mobil.tersedia)

        penyewaan.kembalikan()
        self.assertTrue(self.mobil.tersedia)

        self.assertEqual(penyewaan.status, "Selesai")

    def test_tagihan(self):
        tagihan = Tagihan(400000, 20000)

        self.assertEqual(tagihan.total_pembayaran, 420000)

    def test_asuransi(self):
        biaya = self.mobil.hitung_biaya_asuransi(2)
        self.assertEqual(biaya, 20000)

    def test_validasi_data(self):
        with self.assertRaises(DataTidakValidError):
            Mobil(
                "DK 1234 AB",
                "Toyota",
                -100,
                7
            )

    def test_format_rupiah(self):
        hasil = Tagihan.format_rupiah(100000)
        self.assertEqual(hasil, "Rp100.000")


if __name__ == "__main__":
    unittest.main(verbosity=2)
    