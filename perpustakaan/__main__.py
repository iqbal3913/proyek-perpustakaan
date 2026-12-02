from rich.prompt import Prompt, IntPrompt
from rich.panel import Panel

from perpustakaan.database import buka_koneksi, siapkan_skema
from perpustakaan.repository import KoleksiRepository
from perpustakaan.exceptions import PerpustakaanError
from perpustakaan import laporan
from perpustakaan.tampilan import console, tabel_koleksi, tabel_dari_dataframe, pesan_error

MENU = """[bold]1[/] Lihat koleksi
[bold]2[/] Tambah koleksi
[bold]3[/] Pinjam koleksi
[bold]4[/] Laporan per kategori
[bold]0[/] Keluar"""

def main():
    conn = buka_koneksi()
    siapkan_skema(conn)
    repo = KoleksiRepository(conn)
    try:
        while True:
            console.print(Panel(MENU, title="Perpustakaan Primakara", border_style="cyan"))
            pilihan = Prompt.ask("Pilih menu", choices=["1", "2", "3", "4", "0"])
            try:
                if pilihan == "1":
                    console.print(tabel_koleksi(repo.semua()))
                elif pilihan == "2":
                    repo.tambah(
                        Prompt.ask("Kode"), Prompt.ask("Judul"),
                        Prompt.ask("Kategori"), IntPrompt.ask("Stok"),
                    )
                    console.print("[green]Koleksi tersimpan.[/]")
                elif pilihan == "3":
                    repo.pinjam(
                        Prompt.ask("NIM"), Prompt.ask("Kode koleksi"),
                        Prompt.ask("Tanggal (YYYY-MM-DD)"), IntPrompt.ask("Lama pinjam (hari)"),
                    )
                    console.print("[green]Peminjaman tercatat.[/]")
                elif pilihan == "4":
                    df = laporan.data_peminjaman(conn)
                    if df.empty:
                        console.print("[yellow]Belum ada data peminjaman.[/]")
                    else:
                        console.print(tabel_dari_dataframe(laporan.rekap_per_kategori(df), "Rekap per Kategori"))
                else:
                    break
            except PerpustakaanError as e:
                pesan_error(str(e))
    finally:
        conn.close()
        console.print("Sampai jumpa!")

if __name__ == "__main__":
    main()