import sqlite3

from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Prompt

from .exceptions import KesalahanRental
from .services.kendaraan_service import KendaraanService
from .services.pelanggan_service import PelangganService
from .services.penyewaan_service import PenyewaanService
from .views.kendaraan_view import KendaraanView
from .views.pelanggan_view import PelangganView
from .views.penyewaan_view import PenyewaanView

console = Console()


def main():
    kendaraan_view = KendaraanView(KendaraanService())
    pelanggan_view = PelangganView(PelangganService())
    penyewaan_view = PenyewaanView(PenyewaanService())

    while True:
        console.print(
            Panel(
                "1. Kelola Kendaraan\n"
                "2. Kelola Pelanggan\n"
                "3. Penyewaan\n"
                "0. Keluar",
                title="RENTIFY - MENU UTAMA",
                expand=False,
            )
        )
        pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "3", "0"], default="0")

        try:
            if pilihan == "0":
                console.print("[green]Terima kasih telah menggunakan Rentify.[/]")
                break
            if pilihan == "1":
                kendaraan_view.menu()
            elif pilihan == "2":
                pelanggan_view.menu()
            elif pilihan == "3":
                penyewaan_view.menu()
        except KesalahanRental as error:
            console.print(
                Panel(escape(str(error)), title="Gagal", border_style="red", expand=False)
            )
        except sqlite3.Error as error:
            console.print(
                Panel(escape(f"Kesalahan database: {error}"), title="Error",
                      border_style="red", expand=False)
            )


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        console.print("\n[yellow]Aplikasi dihentikan.[/]")