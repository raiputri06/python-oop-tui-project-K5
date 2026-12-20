from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

from ..exceptions import KesalahanRental
from ..models.tagihan import Tagihan

console = Console()


def rupiah(nilai):
    return Tagihan.format_rupiah(nilai)


class PenyewaanView:
    def __init__(self, service):
        self.service = service

    # ---------- komponen tampilan ----------

    def _info(self, pesan):
        console.print(Panel(pesan, title="Info", border_style="yellow", expand=False))

    def _tabel_kendaraan_tersedia(self, daftar):
        table = Table(title="Kendaraan Tersedia")
        table.add_column("Nomor Polisi")
        table.add_column("Jenis")
        table.add_column("Merek")
        table.add_column("Tarif/Hari", justify="right")
        table.add_column("Asuransi")

        for kendaraan in daftar:
            table.add_row(
                escape(kendaraan.nomor_polisi),
                type(kendaraan).__name__,
                escape(kendaraan.merek),
                rupiah(kendaraan.tarif_harian),
                "Tersedia" if self.service.punya_asuransi(kendaraan) else "-"
            )

        return table

    def _tabel_pelanggan(self, daftar):
        table = Table(title="Daftar Pelanggan")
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

    def _tabel_penyewaan(self, daftar, judul):
        table = Table(title=judul)
        table.add_column("ID", style="cyan")
        table.add_column("Pelanggan")
        table.add_column("Kendaraan")
        table.add_column("Lama (Hari)", justify="right")
        table.add_column("Total Biaya", justify="right")
        table.add_column("Status")

        for p in daftar:
            warna = "yellow" if p.aktif else "green"
            table.add_row(
                escape(p.id_penyewaan),
                escape(p.pelanggan.nama),
                escape(f"{p.kendaraan.merek} ({p.kendaraan.nomor_polisi})"),
                str(p.lama_sewa),
                rupiah(p.total_pembayaran),
                f"[{warna}]{p.status}[/]"
            )

        return table

    def _panel_tagihan(self, tagihan, judul):
        isi = (
            f"Biaya sewa     : {rupiah(tagihan.biaya_sewa)}\n"
            f"Biaya asuransi : {rupiah(tagihan.biaya_asuransi)}\n"
            f"Total bayar    : {rupiah(tagihan.total_pembayaran)}"
        )
        return Panel(isi, title=judul, border_style="green", expand=False)

    # ---------- menu ----------

    def menu(self):
        while True:
            console.print(
                Panel(
                    "1. Daftar Penyewaan\n2. Buat Penyewaan\n3. Kembalikan Kendaraan\n0. Kembali",
                    title="MENU PENYEWAAN",
                    expand=False,
                )
            )
            pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "3", "0"], default="0").strip()

            try:
                if pilihan == "0":
                    break
                if pilihan == "1":
                    self._tampilkan_daftar()
                elif pilihan == "2":
                    self._buat_penyewaan()
                elif pilihan == "3":
                    self._kembalikan_kendaraan()
            except KesalahanRental as error:
                console.print(
                    Panel(escape(str(error)), title="Gagal", border_style="red", expand=False)
                )

    # ---------- fitur ----------

    def _tampilkan_daftar(self):
        data = self.service.daftar_penyewaan()

        if not data:
            self._info("Belum ada data penyewaan.")
            return

        console.print(self._tabel_penyewaan(data, "Daftar Penyewaan"))

    def _buat_penyewaan(self):
        kendaraan_tersedia = self.service.daftar_kendaraan_tersedia()

        if not kendaraan_tersedia:
            self._info("Tidak ada kendaraan yang tersedia untuk disewa.")
            return

        pelanggan_list = self.service.daftar_pelanggan()

        if not pelanggan_list:
            self._info("Belum ada pelanggan. Tambahkan pelanggan terlebih dahulu.")
            return

        console.print(self._tabel_kendaraan_tersedia(kendaraan_tersedia))
        nomor_polisi = Prompt.ask("Nomor polisi kendaraan yang disewa")
        kendaraan = self.service.cari_kendaraan_tersedia(nomor_polisi)

        console.print(self._tabel_pelanggan(pelanggan_list))
        id_pelanggan = Prompt.ask("ID pelanggan")
        pelanggan = self.service.cari_pelanggan(id_pelanggan)

        lama_hari = IntPrompt.ask("Lama sewa (hari)")

        pakai_asuransi = False
        if self.service.punya_asuransi(kendaraan):
            pakai_asuransi = Confirm.ask("Pakai asuransi?", default=False)

        tagihan = self.service.hitung_tagihan(kendaraan, lama_hari, pakai_asuransi)

        console.print(
            f"Penyewa  : {escape(pelanggan.nama)}\n"
            f"Kendaraan: {escape(kendaraan.merek)} ({escape(kendaraan.nomor_polisi)})"
        )
        console.print(self._panel_tagihan(tagihan, "Estimasi Tagihan"))

        if not Confirm.ask("Proses penyewaan ini?", default=True):
            self._info("Penyewaan dibatalkan.")
            return

        penyewaan = self.service.buat_penyewaan(
            pelanggan.id_pelanggan,
            kendaraan.nomor_polisi,
            lama_hari,
            pakai_asuransi,
        )

        console.print(
            Panel(
                f"Penyewaan berhasil dibuat ({penyewaan.id_penyewaan}).",
                title="Berhasil",
                border_style="green",
                expand=False,
            )
        )

    def _kembalikan_kendaraan(self):
        aktif = self.service.daftar_aktif()

        if not aktif:
            self._info("Tidak ada penyewaan aktif yang perlu dikembalikan.")
            return

        console.print(self._tabel_penyewaan(aktif, "Penyewaan Aktif"))
        id_penyewaan = Prompt.ask("ID penyewaan yang dikembalikan")
        penyewaan = self.service.cari_penyewaan(id_penyewaan)

        if not penyewaan.aktif:
            self._info(f"Penyewaan {penyewaan.id_penyewaan} sudah selesai.")
            return

        console.print(self._panel_tagihan(penyewaan.tagihan, "Tagihan Penyewaan"))

        hari_terlambat = IntPrompt.ask("Hari terlambat", default=0)
        denda_per_hari = 50000
        if hari_terlambat > 0:
            denda_per_hari = IntPrompt.ask("Denda per hari (Rp)", default=50000)

        hasil = self.service.kembalikan_kendaraan(
            penyewaan.id_penyewaan,
            hari_terlambat,
            denda_per_hari,
        )

        console.print(
            Panel(
                f"Kendaraan dikembalikan.\n"
                f"Denda         : {rupiah(hasil['denda'])}\n"
                f"Tagihan akhir : {rupiah(hasil['tagihan_akhir'])}",
                title="Berhasil",
                border_style="green",
                expand=False,
            )
        )