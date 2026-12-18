from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt, Confirm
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

    def hapus_kendaraan(self):
        nomor_polisi = Prompt.ask("Nomor polisi kendaraan yang dihapus")
        kendaraan = self.service.cari_kendaraan(nomor_polisi.strip().upper())

        if kendaraan is None:
            console.print(Panel("Kendaraan tidak ditemukan", title="Gagal", border_style="red"))
            return

        console.print(f"Kendaraan: {kendaraan.merek} ({kendaraan.nomor_polisi})")

        if not Confirm.ask("Yakin ingin menghapus kendaraan ini?", default=False):
            console.print(Panel("Penghapusan dibatalkan", border_style="yellow"))
            return

        self.service.hapus_kendaraan(kendaraan.nomor_polisi)
        console.print(Panel("Kendaraan berhasil dihapus", border_style="green"))

    def ubah_kendaraan(self):
        nomor_polisi = Prompt.ask("Nomor polisi kendaraan yang diubah")
        kendaraan = self.service.cari_kendaraan(nomor_polisi.strip().upper())

        if kendaraan is None:
            console.print(Panel("Kendaraan tidak ditemukan", title="Gagal", border_style="red"))
            return

        console.print(f"Kendaraan: {kendaraan.merek} ({kendaraan.nomor_polisi})")
        console.print("Tekan Enter untuk mempertahankan nilai saat ini.")

        merek = Prompt.ask("Merek", default=kendaraan.merek)
        tarif_harian = IntPrompt.ask("Tarif harian (Rp)", default=kendaraan.tarif_harian)

        jenis = type(kendaraan).__name__
        if jenis == "Mobil":
            detail = IntPrompt.ask("Jumlah kursi", default=kendaraan.jumlah_kursi)
        elif jenis == "Motor":
            detail = Prompt.ask("Jenis motor", default=kendaraan.jenis_motor)
        else:
            detail = IntPrompt.ask("Kapasitas penumpang", default=kendaraan.kapasitas_penumpang)

        self.service.ubah_kendaraan(kendaraan.nomor_polisi, merek, tarif_harian, detail)
        console.print(Panel("Kendaraan berhasil diubah", border_style="green"))

    def menu(self):
        while True:
            console.print(Panel("MENU KENDARAAN"))
            console.print("1. Tampilkan Kendaraan")
            console.print("2. Tambah Kendaraan")
            console.print("3. Hapus Kendaraan")
            console.print("4. Ubah Kendaraan")
            console.print("0. Kembali")
            pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "3", "4", "0"])
            
            try:
                if pilihan == "1":
                     self.tampilkan_kendaraan()
                elif pilihan == "2":
                     self.tambah_kendaraan()
                elif pilihan == "3":
                    self.hapus_kendaraan()
                elif pilihan == "4":
                    self.ubah_kendaraan()
                elif pilihan == "0":
                   break
            except KesalahanRental as error:
                 console.print(Panel(str(error), title="Gagal", border_style="red"))
