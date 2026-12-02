import sqlite3
from perpustakaan.exceptions import KoleksiTidakDitemukanError, StokHabisError, KodeDuplikatError

class KoleksiRepository:
    def __init__(self, conn):
        self.conn = conn

    def tambah(self, kode, judul, kategori, stok):
        try:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO koleksi (kode, judul, kategori, stok) VALUES (?, ?, ?, ?)",
                    (kode, judul, kategori, stok),
                )
        except sqlite3.IntegrityError as e:
            raise KodeDuplikatError(kode) from e

    def cari(self, kode):
        baris = self.conn.execute(
            "SELECT kode, judul, kategori, stok FROM koleksi WHERE kode = ?", (kode,)
        ).fetchone()
        if baris is None:
            raise KoleksiTidakDitemukanError(kode)
        return baris

    def semua(self):
        return self.conn.execute(
            "SELECT kode, judul, kategori, stok FROM koleksi ORDER BY kode"
        ).fetchall()

    def pinjam(self, nim, kode, tanggal, lama_hari):
        koleksi = self.cari(kode)
        if koleksi["stok"] == 0:
            raise StokHabisError(koleksi["judul"])
        with self.conn:
            self.conn.execute("UPDATE koleksi SET stok = stok - 1 WHERE kode = ?", (kode,))
            self.conn.execute(
                "INSERT INTO peminjaman (nim, kode, tanggal, lama_hari) VALUES (?, ?, ?, ?)",
                (nim, kode, tanggal, lama_hari),
            )