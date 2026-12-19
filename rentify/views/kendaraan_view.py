from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt
from ..exceptions import KesalahanRental

console = Console()


class KendaraanView:
    def __init__(self, service):
        self.service = service

    def tampilkan_kendaraan(self):
        kendaraan_list = self.service.daftar_kendaraan()

        table = Table(title="Daftar Kendaraan")
        table.add_column("Nomor Polisi")
        table.add_column("Merek")
        table.add_column("Tarif/Hari")
        table.add_column("Status")

        for kendaraan in kendaraan_list:
            status = "Tersedia" if kendaraan.tersedia else "Disewa"
            table.add_row(
                kendaraan.nomor_polisi,
                kendaraan.merek,
                str(kendaraan.tarif_harian),
                status
            )

        console.print(table)

    def tambah_kendaraan(self):
        jenis = Prompt.ask("Jenis kendaraan", choices=["Mobil", "Motor", "Van"])
        nomor_polisi = Prompt.ask("Nomor polisi (contoh: DK 1234 AB)")
        merek = Prompt.ask("Merek")
        tarif_harian = IntPrompt.ask("Tarif harian (Rp)")

        if jenis == "Mobil":
            detail = IntPrompt.ask("Jumlah kursi")
        elif jenis == "Motor":
            detail = Prompt.ask("Jenis motor (contoh: Matic)")
        else:
            detail = IntPrompt.ask("Kapasitas penumpang")

        self.service.tambah_kendaraan(jenis, nomor_polisi, merek, tarif_harian, detail)
        console.print(Panel("Kendaraan berhasil ditambahkan", border_style="green"))

    def menu(self):
        while True:
            console.print(Panel("MENU KENDARAAN"))
            console.print("1. Tampilkan Kendaraan")
            console.print("2. Tambah Kendaraan")
            console.print("0. Kembali")
            pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "0"])
            
            try:
                if pilihan == "1":
                     self.tampilkan_kendaraan()
                elif pilihan == "2":
                     self.tambah_kendaraan()
                elif pilihan == "0":
                   break
            except KesalahanRental as error:
                 console.print(Panel(str(error), title="Gagal", border_style="red"))
