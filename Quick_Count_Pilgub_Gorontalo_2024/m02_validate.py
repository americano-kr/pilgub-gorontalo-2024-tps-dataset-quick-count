"""Modul 02: Validasi kualitas data, duplikasi, aritmetika, dan kelengkapan."""

from __future__ import annotations

import pandas as pd

from config import PASLON_COLS


def validate_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Mengembalikan:
    - summary_df: Ringkasan pemeriksaan kualitas data (PASS/WARNING/FAIL)
    - issues_df: Daftar baris TPS yang perlu review manual (jika ada)
    """
    issues: list[dict] = []

    # 1. Cek null / kosong
    id_cols = ["kab_kota", "kecamatan", "desa_kelurahan", "no_tps"]
    for idx, row in df.iterrows():
        missing = [c for c in id_cols if not str(row[c]).strip()]
        if missing:
            issues.append({
                "tingkat": "FAIL",
                "kategori": "Identitas Kosong",
                "tps_key": row["tps_key"],
                "kab_kota": row["kab_kota"],
                "kecamatan": row["kecamatan"],
                "no_tps": row["no_tps"],
                "keterangan": f"Kolom kosong: {', '.join(missing)}",
            })

        if row["suara_sah"] <= 0:
            issues.append({
                "tingkat": "FAIL",
                "kategori": "Suara Sah <= 0",
                "tps_key": row["tps_key"],
                "kab_kota": row["kab_kota"],
                "kecamatan": row["kecamatan"],
                "no_tps": row["no_tps"],
                "keterangan": "Total suara sah bernilai 0 atau negatif",
            })

        if row["dpt"] <= 0:
            issues.append({
                "tingkat": "FAIL",
                "kategori": "DPT <= 0",
                "tps_key": row["tps_key"],
                "kab_kota": row["kab_kota"],
                "kecamatan": row["kecamatan"],
                "no_tps": row["no_tps"],
                "keterangan": "DPT bernilai 0 atau negatif",
            })

        if row["jumlah_suara"] != row["pengguna_hak_pilih"]:
            diff = int(row["jumlah_suara"] - row["pengguna_hak_pilih"])
            issues.append({
                "tingkat": "WARNING",
                "kategori": "Jumlah Suara != Pengguna Hak Pilih",
                "tps_key": row["tps_key"],
                "kab_kota": row["kab_kota"],
                "kecamatan": row["kecamatan"],
                "no_tps": row["no_tps"],
                "keterangan": f"jumlah_suara ({row['jumlah_suara']}) != pengguna_hak_pilih ({row['pengguna_hak_pilih']}), selisih {diff:+d}",
            })

        if row["dpt"] > 0 and row["pengguna_hak_pilih"] > row["dpt"]:
            issues.append({
                "tingkat": "WARNING",
                "kategori": "Pengguna Hak Pilih > DPT",
                "tps_key": row["tps_key"],
                "kab_kota": row["kab_kota"],
                "kecamatan": row["kecamatan"],
                "no_tps": row["no_tps"],
                "keterangan": f"pengguna_hak_pilih ({row['pengguna_hak_pilih']}) > DPT ({row['dpt']})",
            })

    # 2. Cek duplikasi key
    dup_mask = df.duplicated(subset=["tps_key"], keep=False)
    for _, row in df[dup_mask].iterrows():
        issues.append({
            "tingkat": "FAIL",
            "kategori": "Duplikat TPS Key",
            "tps_key": row["tps_key"],
            "kab_kota": row["kab_kota"],
            "kecamatan": row["kecamatan"],
            "no_tps": row["no_tps"],
            "keterangan": "Kombinasi kab_kota|kecamatan|desa_kelurahan|no_tps muncul > 1 kali",
        })

    issues_df = pd.DataFrame(issues)
    n_fail = int((issues_df["tingkat"] == "FAIL").sum()) if not issues_df.empty else 0
    n_warn = int((issues_df["tingkat"] == "WARNING").sum()) if not issues_df.empty else 0
    n_kab = df["kab_kota"].nunique()
    n_kec = df[["kab_kota", "kecamatan"]].drop_duplicates().shape[0]
    neg_count = int((df[PASLON_COLS + ["suara_tidak_sah", "dpt", "pengguna_hak_pilih"]] < 0).sum().sum())

    summary_rows = [
        {"Pemeriksaan": "Kelengkapan Populasi TPS", "Nilai": len(df), "Status": "PASS" if len(df) >= 2000 else "WARNING", "Catatan": f"{n_kab} Kab/Kota, {n_kec} Kecamatan"},
        {"Pemeriksaan": "Nilai Negatif pada Kolom Suara/DPT", "Nilai": neg_count, "Status": "PASS" if neg_count == 0 else "FAIL", "Catatan": "Harus 0"},
        {"Pemeriksaan": "Duplikasi Primary Key TPS", "Nilai": int(dup_mask.sum()), "Status": "PASS" if dup_mask.sum() == 0 else "FAIL", "Catatan": "Harus 0"},
        {"Pemeriksaan": "Temuan Kritis (FAIL)", "Nilai": n_fail, "Status": "PASS" if n_fail == 0 else "FAIL", "Catatan": "Identitas kosong / suara sah 0 / DPT 0 / duplikat"},
        {"Pemeriksaan": "Temuan Peringatan (WARNING)", "Nilai": n_warn, "Status": "PASS" if n_warn == 0 else "WARNING", "Catatan": "Selisih surat suara vs pemilih atau > DPT"},
    ]
    return pd.DataFrame(summary_rows), issues_df
