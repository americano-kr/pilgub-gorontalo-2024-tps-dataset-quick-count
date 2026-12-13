"""Modul 01: Memuat dan menormalisasi dataset TPS Provinsi Gorontalo 2024."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import openpyxl
import pandas as pd

from config import PASLON_COLS


def _to_int(val: Any) -> int:
    if val is None or val == "":
        return 0
    if isinstance(val, (int, float)):
        return int(round(val))
    text = str(val).strip().replace(",", "").replace(".", "")
    if not text or text.startswith("="):
        return 0
    try:
        return int(float(text))
    except ValueError:
        return 0


def load_tps_dataset(excel_path: Path) -> pd.DataFrame:
    """Membaca sheet Gabungan_TPS / Data_TPS dari file Excel gabungan provinsi."""
    if not excel_path.exists():
        raise FileNotFoundError(f"File input tidak ditemukan: {excel_path}")

    wb = openpyxl.load_workbook(excel_path, data_only=True, read_only=True)
    try:
        if "Gabungan_TPS" in wb.sheetnames:
            sheet_name = "Gabungan_TPS"
        elif "Data_TPS" in wb.sheetnames:
            sheet_name = "Data_TPS"
        else:
            sheet_name = wb.sheetnames[0]

        ws = wb[sheet_name]
        rows_iter = ws.iter_rows(values_only=True)
        header = next(rows_iter, None)
        if not header:
            raise ValueError(f"Sheet {sheet_name} kosong.")

        hmap = {
            str(col).strip().lower(): idx
            for idx, col in enumerate(header)
            if col is not None
        }

        records: list[dict[str, Any]] = []
        for row_idx, row in enumerate(rows_iter, start=2):
            if not row or all(v is None or str(v).strip() == "" for v in row):
                continue
            kab_raw = row[hmap.get("kab_kota", 0)] if len(row) > 0 else None
            if kab_raw is not None and str(kab_raw).strip().upper().startswith("TOTAL"):
                continue

            tps_raw = row[hmap.get("no_tps", 3)] if hmap.get("no_tps", 3) < len(row) else None
            if tps_raw is None or str(tps_raw).strip() == "":
                continue

            kab = str(kab_raw or "").strip().upper()
            kec = str(row[hmap.get("kecamatan", 1)] or "").strip().upper()
            desa = str(row[hmap.get("desa_kelurahan", 2)] or "").strip().upper()
            no_tps = str(tps_raw).strip().upper()

            p1 = _to_int(row[hmap.get("paslon_1", 4)])
            p2 = _to_int(row[hmap.get("paslon_2", 5)])
            p3 = _to_int(row[hmap.get("paslon_3", 6)])
            p4 = _to_int(row[hmap.get("paslon_4", 7)])
            sah = p1 + p2 + p3 + p4
            sts = _to_int(row[hmap.get("suara_tidak_sah", 9)])
            jml = sah + sts
            dpt = _to_int(row[hmap.get("dpt", 11)])
            php = _to_int(row[hmap.get("pengguna_hak_pilih", 12)])

            tps_key = f"{kab}|{kec}|{desa}|{no_tps}"
            records.append(
                {
                    "row_excel": row_idx,
                    "tps_key": tps_key,
                    "kab_kota": kab,
                    "kecamatan": kec,
                    "desa_kelurahan": desa,
                    "no_tps": no_tps,
                    "paslon_1": p1,
                    "paslon_2": p2,
                    "paslon_3": p3,
                    "paslon_4": p4,
                    "suara_sah": sah,
                    "suara_tidak_sah": sts,
                    "jumlah_suara": jml,
                    "dpt": dpt,
                    "pengguna_hak_pilih": php,
                }
            )
    finally:
        wb.close()

    df = pd.DataFrame(records)
    # Urutan geografis standar untuk Systematic Sampling
    df = df.sort_values(
        ["kab_kota", "kecamatan", "desa_kelurahan", "no_tps"], kind="mergesort"
    ).reset_index(drop=True)
    return df


def compute_ground_truth(df: pd.DataFrame) -> dict[str, Any]:
    """Menghitung proporsi suara sah sejati (Ground Truth) dari populasi kerja."""
    totals = {col: int(df[col].sum()) for col in PASLON_COLS}
    total_sah = int(df["suara_sah"].sum())
    props = {col: totals[col] / total_sah for col in PASLON_COLS}
    winner = max(PASLON_COLS, key=lambda c: props[c])
    return {
        "N_tps": len(df),
        "n_kab_kota": df["kab_kota"].nunique(),
        "n_kecamatan": df[["kab_kota", "kecamatan"]].drop_duplicates().shape[0],
        "totals": totals,
        "total_sah": total_sah,
        "total_tidak_sah": int(df["suara_tidak_sah"].sum()),
        "total_suara": int(df["jumlah_suara"].sum()),
        "total_dpt": int(df["dpt"].sum()),
        "total_pengguna_hak_pilih": int(df["pengguna_hak_pilih"].sum()),
        "props": props,
        "winner": winner,
    }
