
from rich.console import Console
from rich.panel import Panel

console = Console()

console.print(
    Panel(
        "[bold green]RENTIFY CLI[/]\nSistem Informasi Rental Kendaraan",
        title="Selamat Datang",
        border_style="green"
    )
)

console.print("[bold cyan]Rich berhasil dipasang![/]")
