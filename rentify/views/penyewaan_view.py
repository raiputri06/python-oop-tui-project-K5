from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm, IntPrompt, Prompt
from rich.table import Table

console = Console()


class PenyewaanView:
    def __init__(self, service):
        self.service = service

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
            if pilihan == "0":
                break
            if pilihan == "1":
                self._tampilkan_daftar()
            elif pilihan == "2":
                self._buat_penyewaan()
            elif pilihan == "3":
                self._kembalikan_kendaraan()

    def _tampilkan_daftar(self):
        data = self.service.daftar_penyewaan() if hasattr(self.service, "daftar_penyewaan") else []
        if not data:
            console.print(Panel("Belum ada data penyewaan.", title="Info", expand=False))
            return

        table = Table(title="Daftar Penyewaan")
        table.add_column("ID", style="cyan")
        table.add_column("Pelanggan")
        table.add_column("No. Polisi")
        table.add_column("Lama (Hari)", justify="right")
        table.add_column("Total Biaya", justify="right")
        table.add_column("Status")

        for item in data:
            if isinstance(item, dict):
                id_sewa = str(item.get("id_penyewaan", item.get("id", "-")))
                id_plg = str(item.get("id_pelanggan", "-"))
                plat = str(item.get("nomor_polisi", "-"))
                lama = str(item.get("lama_hari", "-"))
                biaya = str(item.get("total_biaya", "-"))
                status = str(item.get("status", "-"))
            else:
                id_sewa = str(getattr(item, "id_penyewaan", getattr(item, "id", "-")))
                id_plg = str(getattr(item, "id_pelanggan", "-"))
                plat = str(getattr(item, "nomor_polisi", "-"))
                lama = str(getattr(item, "lama_hari", "-"))
                biaya = str(getattr(item, "total_biaya", "-"))
                status = str(getattr(item, "status", "-"))

            table.add_row(id_sewa, id_plg, plat, lama, biaya, status)

        console.print(table)

    def _buat_penyewaan(self):
        id_pelanggan = Prompt.ask("ID pelanggan").strip()
        nomor_polisi = Prompt.ask("Nomor polisi").strip()
        lama_hari = IntPrompt.ask("Lama sewa (hari)")
        pakai_asuransi = Confirm.ask("Pakai asuransi?", default=False)

        try:
            hasil = self.service.buat_penyewaan(
                id_pelanggan=id_pelanggan,
                nomor_polisi=nomor_polisi,
                lama_hari=lama_hari,
                pakai_asuransi=pakai_asuransi,
            )
            id_baru = (
                hasil.get("id_penyewaan", hasil.get("id", hasil))
                if isinstance(hasil, dict)
                else getattr(hasil, "id_penyewaan", hasil)
            )
            console.print(
                Panel(f"Penyewaan berhasil dibuat ({id_baru}).", title="Berhasil", expand=False)
            )
        except Exception as exc:
            console.print(Panel(str(exc), title="Gagal", expand=False))

    def _kembalikan_kendaraan(self):
        id_penyewaan = Prompt.ask("ID penyewaan").strip()
        hari_terlambat = IntPrompt.ask("Hari terlambat", default=0)
        denda_per_hari = IntPrompt.ask("Denda per hari", default=50000)

        try:
            hasil = self.service.kembalikan_kendaraan(
                id_penyewaan=id_penyewaan,
                hari_terlambat=hari_terlambat,
                denda_per_hari=denda_per_hari,
            )
            denda = hasil.get("denda", 0) if isinstance(hasil, dict) else 0
            tagihan = hasil.get("tagihan_akhir", 0) if isinstance(hasil, dict) else 0
            console.print(
                Panel(
                    f"Kendaraan dikembalikan.\nDenda: {denda}\nTagihan akhir: {tagihan}",
                    title="Berhasil",
                    expand=False,
                )
            )
        except Exception as exc:
            console.print(Panel(str(exc), title="Gagal", expand=False))
