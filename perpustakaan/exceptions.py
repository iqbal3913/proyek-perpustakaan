class PerpustakaanError(Exception):
    """Base exception untuk domain perpustakaan."""

class KoleksiTidakDitemukanError(PerpustakaanError):
    def __init__(self, kode):
        self.kode = kode
        super().__init__(f"Koleksi dengan kode '{kode}' tidak ditemukan")

class StokHabisError(PerpustakaanError):
    def __init__(self, judul):
        self.judul = judul
        super().__init__(f"Stok '{judul}' habis")

class KodeDuplikatError(PerpustakaanError):
    def __init__(self, kode):
        self.kode = kode
        super().__init__(f"Kode '{kode}' sudah terdaftar")