import numpy as np
import pandas as pd

def data_peminjaman(conn):
    query = """
        SELECT p.nim, p.kode, k.judul, k.kategori, p.tanggal, p.lama_hari
        FROM peminjaman p JOIN koleksi k ON k.kode = p.kode
    """
    df = pd.read_sql_query(query, conn, parse_dates=["tanggal"])
    return df

def rekap_per_kategori(df):
    rekap = (
        df.groupby("kategori")
          .agg(jumlah_pinjam=("kode", "count"),
               rata_lama=("lama_hari", "mean"),
               maks_lama=("lama_hari", "max"))
          .round(1)
          .sort_values("jumlah_pinjam", ascending=False)
          .reset_index()
    )
    return rekap

def tandai_terlambat(df, batas_hari=7):
    df = df.copy()
    df["terlambat"] = np.where(df["lama_hari"] > batas_hari, "Ya", "Tidak")
    df["denda"] = np.maximum(df["lama_hari"] - batas_hari, 0) * 1000
    return df