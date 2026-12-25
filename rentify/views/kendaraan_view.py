from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

from ..exceptions import KesalahanRental
from ..models import Mobil, Motor, Van

console = Console()


def format_rupiah(nilai):
    return f"Rp{nilai:,.0f}".replace(",", ".")


class KendaraanView:
    def __init__(self, service):
        self.service = service

    def _info(self, pesan):
        console.print(
            Panel(pesan, title="Info", border_style="yellow", expand=False)
        )

    def _minta_detail(self, jenis):
        if jenis == "mobil":
            return IntPrompt.ask("Jumlah kursi")
        if jenis == "motor":
            return Prompt.ask("Jenis motor (contoh: matic/sport)")
        return IntPrompt.ask("Kapasitas penumpang")

    def _minta_detail_ubah(self, kendaraan):
        if isinstance(kendaraan, Mobil):
            return IntPrompt.ask(
                "Jumlah kursi baru",
                default=kendaraan.jumlah_kursi
            )
        if isinstance(kendaraan, Motor):
            return Prompt.ask(
                "Jenis motor baru",
                default=kendaraan.jenis_motor
            )
        if isinstance(kendaraan, Van):
            return IntPrompt.ask(
                "Kapasitas penumpang baru",
                default=kendaraan.kapasitas_penumpang
            )
        return None

    def tampilkan_daftar(self):
        daftar = self.service.daftar_kendaraan()

        if not daftar:
            self._info("Belum ada data kendaraan.")
            return

        table = Table(title="Daftar Kendaraan")
        table.add_column("Nomor Polisi")
        table.add_column("Jenis")
        table.add_column("Merek")
        table.add_column("Tarif/Hari", justify="right")
        table.add_column("Status")

        for kendaraan in daftar:
            status = (
                "[green]Tersedia[/]"
                if kendaraan.tersedia
                else "[yellow]Disewa[/]"
            )

            table.add_row(
                escape(kendaraan.nomor_polisi),
                type(kendaraan).__name__,
                escape(kendaraan.merek),
                format_rupiah(kendaraan.tarif_harian),
                status,
            )

        console.print(table)

    def cari_kendaraan(self):
        kata_kunci = Prompt.ask(
            "Kata kunci (plat/merek/jenis/status/detail, kosongkan jika pakai tarif)",
            default="",
        ).strip()
        tarif_raw = Prompt.ask(
            "Tarif/hari maksimal (kosongkan jika tidak dibatasi)",
            default="",
        ).strip()

        tarif_maks = None
        if tarif_raw:
            try:
                tarif_maks = int(tarif_raw)
            except ValueError:
                self._info("Tarif maksimal harus berupa angka.")
                return

        hasil = self.service.cari_kendaraan_kata_kunci(
            kata_kunci=kata_kunci,
            tarif_maks=tarif_maks,
        )

        if not hasil:
            self._info("Kendaraan tidak ditemukan.")
            return

        table = Table(title="Hasil Pencarian Kendaraan")
        table.add_column("Nomor Polisi")
        table.add_column("Jenis")
        table.add_column("Merek")
        table.add_column("Tarif/Hari", justify="right")
        table.add_column("Status")

        for kendaraan in hasil:
            status = (
                "[green]Tersedia[/]"
                if kendaraan.tersedia
                else "[yellow]Disewa[/]"
            )

            table.add_row(
                escape(kendaraan.nomor_polisi),
                type(kendaraan).__name__,
                escape(kendaraan.merek),
                format_rupiah(kendaraan.tarif_harian),
                status,
            )

        console.print(table)

    def tambah_kendaraan(self):
        jenis = Prompt.ask(
            "Jenis kendaraan",
            choices=["mobil", "motor", "van"],
            case_sensitive=False,
        ).lower()

        nomor_polisi = Prompt.ask("Nomor polisi")
        merek = Prompt.ask("Merek")
        tarif_harian = IntPrompt.ask("Tarif harian (Rp)")
        detail = self._minta_detail(jenis)

        self.service.tambah_kendaraan(
            jenis.capitalize(),
            nomor_polisi,
            merek,
            tarif_harian,
            detail
        )

        console.print(
            Panel(
                "Kendaraan berhasil ditambahkan.",
                title="Berhasil",
                border_style="green",
                expand=False
            )
        )

    def hapus_kendaraan(self):
        self.tampilkan_daftar()
        nomor_polisi = Prompt.ask("Nomor polisi yang dihapus")

        if not Confirm.ask(
            f"Yakin hapus {escape(nomor_polisi.upper())}?",
            default=False
        ):
            self._info("Penghapusan dibatalkan.")
            return

        self.service.hapus_kendaraan(nomor_polisi)

        console.print(
            Panel(
                "Kendaraan berhasil dihapus.",
                title="Berhasil",
                border_style="green",
                expand=False
            )
        )

    def ubah_kendaraan(self):
        self.tampilkan_daftar()
        nomor_polisi = Prompt.ask("Nomor polisi yang diubah")

        kendaraan = self.service.cari_kendaraan(
            nomor_polisi.strip().upper()
        )

        if kendaraan is None:
            self._info("Kendaraan tidak ditemukan.")
            return

        merek = Prompt.ask(
            "Merek baru",
            default=kendaraan.merek
        )

        tarif_harian = IntPrompt.ask(
            "Tarif harian baru (Rp)",
            default=int(kendaraan.tarif_harian)
        )

        detail = self._minta_detail_ubah(kendaraan)

        self.service.ubah_kendaraan(
            nomor_polisi,
            merek,
            tarif_harian,
            detail
        )

        console.print(
            Panel(
                "Kendaraan berhasil diubah.",
                title="Berhasil",
                border_style="green",
                expand=False
            )
        )

    def menu(self):
        while True:
            console.print(
                Panel(
                    "1. Tampilkan Kendaraan\n"
                    "2. Cari Kendaraan\n"
                    "3. Tambah Kendaraan\n"
                    "4. Hapus Kendaraan\n"
                    "5. Ubah Kendaraan\n"
                    "0. Kembali",
                    title="MENU KENDARAAN",
                    expand=False,
                )
            )

            pilihan = Prompt.ask(
                "Pilih menu",
                choices=["1", "2", "3", "4", "5", "0"],
                default="0"
            ).strip()

            try:
                if pilihan == "0":
                    break
                elif pilihan == "1":
                    self.tampilkan_daftar()
                elif pilihan == "2":
                    self.cari_kendaraan()
                elif pilihan == "3":
                    self.tambah_kendaraan()
                elif pilihan == "4":
                    self.hapus_kendaraan()
                elif pilihan == "5":
                    self.ubah_kendaraan()

            except KesalahanRental as error:
                console.print(
                    Panel(
                        escape(str(error)),
                        title="Gagal",
                        border_style="red",
                        expand=False
                    )
                )
