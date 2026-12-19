from rich.console import Console
from rich.markup import escape
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, Confirm
from ..exceptions import KesalahanRental

console = Console()


class PelangganView:
    def __init__(self, service):
        self.service = service

    def _buat_tabel(self, daftar, judul):
        table = Table(title=judul)
        table.add_column("ID")
        table.add_column("Nama")
        table.add_column("Nomor Telepon")

        for pelanggan in daftar:
            table.add_row(
                escape(pelanggan.id_pelanggan),
                escape(pelanggan.nama),
                escape(pelanggan.nomor_telepon)
            )

        return table

    def tampilkan_pelanggan(self):
        daftar = self.service.daftar_pelanggan()

        if not daftar:
            console.print(Panel("Belum ada data pelanggan", border_style="yellow"))
            return

        console.print(self._buat_tabel(daftar, "Daftar Pelanggan"))

    def cari_pelanggan(self):
        kata = Prompt.ask("Cari berdasarkan nama atau ID")
        hasil = self.service.cari_nama(kata)

        if not hasil:
            console.print(Panel("Tidak ada pelanggan yang cocok", border_style="yellow"))
            return

        console.print(self._buat_tabel(hasil, "Hasil Pencarian"))

    def detail_pelanggan(self):
        id_pelanggan = Prompt.ask("ID pelanggan")
        pelanggan = self.service.cari_pelanggan(id_pelanggan.strip().upper())

        isi = (
            f"ID            : {escape(pelanggan.id_pelanggan)}\n"
            f"Nama          : {escape(pelanggan.nama)}\n"
            f"Nomor telepon : {escape(pelanggan.nomor_telepon)}"
        )
        console.print(Panel(isi, title="Detail Pelanggan", border_style="cyan"))

    def tambah_pelanggan(self):
        nama = Prompt.ask("Nama lengkap")
        nomor_telepon = Prompt.ask("Nomor telepon (10-13 digit)")

        pelanggan = self.service.tambah_pelanggan(nama, nomor_telepon)
        console.print(
            Panel(
                f"Pelanggan berhasil ditambahkan dengan ID {pelanggan.id_pelanggan}",
                border_style="green"
            )
        )

    def ubah_pelanggan(self):
        id_pelanggan = Prompt.ask("ID pelanggan yang diubah")
        pelanggan = self.service.cari_pelanggan(id_pelanggan.strip().upper())

        console.print("Tekan Enter untuk mempertahankan nilai saat ini.")
        nama = Prompt.ask("Nama lengkap", default=pelanggan.nama)
        nomor_telepon = Prompt.ask("Nomor telepon", default=pelanggan.nomor_telepon)

        self.service.ubah_pelanggan(pelanggan.id_pelanggan, nama, nomor_telepon)
        console.print(Panel("Data pelanggan berhasil diubah", border_style="green"))

    def hapus_pelanggan(self):
        id_pelanggan = Prompt.ask("ID pelanggan yang dihapus")
        pelanggan = self.service.cari_pelanggan(id_pelanggan.strip().upper())

        console.print(f"Pelanggan: {escape(pelanggan.nama)} ({escape(pelanggan.id_pelanggan)})")

        if not Confirm.ask("Yakin ingin menghapus pelanggan ini?", default=False):
            console.print(Panel("Penghapusan dibatalkan", border_style="yellow"))
            return

        self.service.hapus_pelanggan(pelanggan.id_pelanggan)
        console.print(Panel("Pelanggan berhasil dihapus", border_style="green"))

    def menu(self):
        while True:
            console.print(Panel("MENU PELANGGAN"))
            console.print("1. Tampilkan Pelanggan")
            console.print("2. Cari Pelanggan")
            console.print("3. Detail Pelanggan")
            console.print("4. Tambah Pelanggan")
            console.print("5. Ubah Pelanggan")
            console.print("6. Hapus Pelanggan")
            console.print("0. Kembali")
            pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "3", "4", "5", "6", "0"])

            try:
                if pilihan == "1":
                    self.tampilkan_pelanggan()
                elif pilihan == "2":
                    self.cari_pelanggan()
                elif pilihan == "3":
                    self.detail_pelanggan()
                elif pilihan == "4":
                    self.tambah_pelanggan()
                elif pilihan == "5":
                    self.ubah_pelanggan()
                elif pilihan == "6":
                    self.hapus_pelanggan()
                elif pilihan == "0":
                    break
            except KesalahanRental as error:
                console.print(Panel(escape(str(error)), title="Gagal", border_style="red"))