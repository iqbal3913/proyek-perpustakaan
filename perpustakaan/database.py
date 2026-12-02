import sqlite3
from pathlib import Path

DB_PATH = Path("perpustakaan.db")

SKEMA = """
CREATE TABLE IF NOT EXISTS koleksi (
    kode  TEXT PRIMARY KEY,
    judul TEXT NOT NULL,
    kategori TEXT NOT NULL,
    stok  INTEGER NOT NULL CHECK (stok >= 0)
);
CREATE TABLE IF NOT EXISTS peminjaman (
    id      INTEGER PRIMARY KEY AUTOINCREMENT,
    nim     TEXT NOT NULL,
    kode    TEXT NOT NULL REFERENCES koleksi(kode),
    tanggal TEXT NOT NULL,
    lama_hari INTEGER NOT NULL
);
"""

def buka_koneksi(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def siapkan_skema(conn):
    conn.executescript(SKEMA)