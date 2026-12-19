from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()


def tampil_menu_utama() -> str:
    console.print(
        Panel(
            "1. Kelola Kendaraan\n2. Kelola Pelanggan\n3. Kelola Penyewaan\n0. Keluar",
            title="RENTIFY TUI",
            expand=False,
        )
    )
    return Prompt.ask("Pilih menu", choices=["1", "2", "3", "0"], default="0").strip()


def tampil_error(pesan: str) -> None:
    console.print(Panel(pesan, title="Error", style="bold red", expand=False))


def tampil_sukses(pesan: str) -> None:
    console.print(Panel(pesan, title="Info", style="bold green", expand=False))
