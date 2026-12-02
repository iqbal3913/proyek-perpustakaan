from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markup import escape

console = Console()

def tabel_koleksi(daftar):
    tabel = Table(title="Daftar Koleksi", header_style="bold cyan")
    tabel.add_column("Kode", style="bold")
    tabel.add_column("Judul")
    tabel.add_column("Kategori")
    tabel.add_column("Stok", justify="right")
    for k in daftar:
        warna = "red" if k["stok"] == 0 else "green"
        tabel.add_row(
            escape(str(k["kode"])),
            escape(str(k["judul"])),
            escape(str(k["kategori"])),
            f"[{warna}]{escape(str(k['stok']))}[/]",
        )
    return tabel

def tabel_dari_dataframe(df, judul):
    tabel = Table(title=judul, header_style="bold magenta")
    for kolom in df.columns:
        tabel.add_column(escape(str(kolom)))
    for baris in df.itertuples(index=False):
        tabel.add_row(*[escape(str(nilai)) for nilai in baris])
    return tabel

def pesan_error(teks):
    console.print(Panel(escape(str(teks)), title="Gagal", border_style="red"))