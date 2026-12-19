from .database.koneksi import KoneksiDatabase
from .exceptions import KesalahanRental
from .services.kendaraan_service import KendaraanService
from .services.pelanggan_service import PelangganService
from .services.penyewaan_service import PenyewaanService
from .views.kendaraan_view import KendaraanView
from .views.menu import tampil_error, tampil_menu_utama, tampil_sukses
from .views.pelanggan_view import PelangganView
from .views.penyewaan_view import PenyewaanView


def main():
    db = KoneksiDatabase()
    conn = db.koneksi if hasattr(db, "koneksi") else None

    kendaraan_view = KendaraanView(KendaraanService())
    pelanggan_view = PelangganView(PelangganService())
    penyewaan_view = PenyewaanView(PenyewaanService())

    try:
        while True:
            pilihan = tampil_menu_utama()
            try:
                if pilihan == "1":
                    kendaraan_view.menu()
                elif pilihan == "2":
                    pelanggan_view.menu()
                elif pilihan == "3":
                    penyewaan_view.menu()
                elif pilihan == "0":
                    break
            except KesalahanRental as err:
                tampil_error(str(err))
    except Exception as err:
        tampil_error(f"Terjadi kesalahan aplikasi: {err}")
    finally:
        if hasattr(db, "tutup"):
            db.tutup()
        elif conn is not None:
            conn.close()
        tampil_sukses("Koneksi database ditutup. Sampai jumpa.")


if __name__ == "__main__":
    main()
