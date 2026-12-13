#!/usr/bin/env python3
"""
Script Audit Kualitas Data & Rekonsiliasi Pilkada Gorontalo 2024.

Mengecek:
1. Kelengkapan file per Kab/Kota dan Kecamatan.
2. Nilai kosong / null / None, nilai 0 mencurigakan, nilai negatif / non-numerik
   pada file kecamatan asli maupun file gabungan provinsi.
3. Keambiguan & inkonsistensi hitungan TPS:
   - suara_sah != paslon_1 + paslon_2 + paslon_3 + paslon_4 (jika nilai statis ada)
   - jumlah_suara != suara_sah + suara_tidak_sah (jika nilai statis ada)
   - jumlah_suara != pengguna_hak_pilih
   - pengguna_hak_pilih > dpt atau jumlah_suara > dpt
   - partisipasi ekstrem (< 20%)
   - duplikat (kab_kota, kecamatan, desa_kelurahan, no_tps)
4. Rekonsiliasi silang terhadap Ground Truth Provinsi (Ground_Truth_Pilgub_Gorontalo_2024.xlsx)
   dan Ground Truth Kab/Kota (Rekapitulasi_Pilkada_*.xlsx) jika tersedia.
5. Menyertakan kolom `status` (dropdown Valid / Check) pada sheet Audit_Baris_TPS,
   mempertahankan isian status dari laporan sebelumnya jika file sudah ada,
   serta menerapkan Conditional Formatting sebaris penuh sesuai kolom `tingkat`.

Output: Laporan_Audit_Pilkada_Gorontalo_2024.xlsx di root folder Gorontalo.
"""

from __future__ import annotations

import argparse
import re
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import openpyxl
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

METRIC_FIELDS = [
    "paslon_1",
    "paslon_2",
    "paslon_3",
    "paslon_4",
    "suara_sah",
    "suara_tidak_sah",
    "jumlah_suara",
    "dpt",
    "pengguna_hak_pilih",
]

INPUT_NUMERIC_FIELDS = [
    "paslon_1",
    "paslon_2",
    "paslon_3",
    "paslon_4",
    "suara_tidak_sah",
    "dpt",
    "pengguna_hak_pilih",
]


def norm_text(val: Any) -> str:
    if val is None:
        return ""
    return re.sub(r"\s+", " ", str(val).strip())


def norm_key(val: Any) -> str:
    text = norm_text(val).upper()
    text = re.sub(r"^(KAB\.?|KABUPATEN|KOTA|KEC\.?|KECAMATAN)\s+", "", text)
    return re.sub(r"[^A-Z0-9]", "", text)


def parse_number(val: Any) -> tuple[int | None, bool]:
    """
    Mengembalikan (angka_int_atau_None, is_formula_atau_non_numerik).
    """
    if val is None or (isinstance(val, str) and val.strip() == ""):
        return None, False
    if isinstance(val, bool):
        return None, True
    if isinstance(val, (int, float)):
        return int(round(val)), False
    text = str(val).strip()
    if text.startswith("="):
        return None, True
    cleaned = text.replace(",", "").replace(".", "")
    try:
        return int(float(cleaned)), False
    except ValueError:
        return None, True


def find_kecamatan_excel(kec_dir: Path) -> Path | None:
    candidates = [
        p for p in sorted(kec_dir.glob("Hasil_Pilkada_Kecamatan_*.xlsx"))
        if not p.name.startswith("~$")
    ]
    if candidates:
        return candidates[0]
    fallback = [
        p for p in sorted(kec_dir.glob("*.xlsx"))
        if not p.name.startswith("~$")
    ]
    return fallback[0] if fallback else None


def find_ground_truth_kab_excel(kab_dir: Path) -> Path | None:
    candidates = [
        p for p in sorted(kab_dir.glob("*.xlsx"))
        if not p.name.startswith("~$")
        and not p.name.startswith("Gabungan_Hasil_Pilkada_")
        and "rekap" in p.name.lower()
    ]
    return candidates[0] if candidates else None


def load_existing_status_map(report_path: Path) -> tuple[dict[tuple[str, str, int], str], dict[tuple[str, str, str, str, str], str]]:
    """
    Membaca kolom `status` dari Laporan_Audit_Pilkada_Gorontalo_2024.xlsx yang sudah ada
    agar catatan 'Valid' / 'Check' pengguna tidak hilang saat audit dijalankan ulang.
    """
    by_file_row: dict[tuple[str, str, int], str] = {}
    by_tps_key: dict[tuple[str, str, str, str, str], str] = {}

    if not report_path.exists():
        return by_file_row, by_tps_key

    wb = openpyxl.load_workbook(report_path, data_only=True, read_only=True)
    try:
        if "Audit_Baris_TPS" not in wb.sheetnames:
            return by_file_row, by_tps_key
        ws = wb["Audit_Baris_TPS"]
        rows_iter = ws.iter_rows(values_only=True)
        header_row = next(rows_iter, None)
        if not header_row:
            return by_file_row, by_tps_key

        hmap = {str(c).strip().lower(): i for i, c in enumerate(header_row) if c is not None}
        if "status" not in hmap:
            return by_file_row, by_tps_key

        for row in rows_iter:
            if not row:
                continue
            status_val = norm_text(row[hmap["status"]] if hmap["status"] < len(row) else "")
            if not status_val:
                continue

            kategori = norm_text(row[hmap.get("kategori", 1)] if hmap.get("kategori", 1) < len(row) else "")
            file_sumber = norm_text(row[hmap.get("file_sumber", 6)] if hmap.get("file_sumber", 6) < len(row) else "")
            baris_excel, _ = parse_number(row[hmap.get("baris_excel", 7)] if hmap.get("baris_excel", 7) < len(row) else None)
            if kategori and file_sumber and baris_excel is not None:
                by_file_row[(kategori, file_sumber, baris_excel)] = status_val

            kab = norm_key(row[hmap.get("kab_kota", 2)] if hmap.get("kab_kota", 2) < len(row) else "")
            kec = norm_key(row[hmap.get("kecamatan", 3)] if hmap.get("kecamatan", 3) < len(row) else "")
            desa = norm_text(row[hmap.get("desa_kelurahan", 4)] if hmap.get("desa_kelurahan", 4) < len(row) else "").upper()
            tps = norm_text(row[hmap.get("no_tps", 5)] if hmap.get("no_tps", 5) < len(row) else "").upper()
            if kategori and kab and tps:
                by_tps_key[(kategori, kab, kec, desa, tps)] = status_val
    finally:
        wb.close()

    return by_file_row, by_tps_key


def read_sheet_rows_raw(xlsx_path: Path, preferred_sheets: list[str]) -> tuple[str, list[tuple[int, dict[str, Any]]]]:
    """
    Membaca baris data dari sheet dengan mengembalikan nilai mentah (data_only=True)
    sekaligus mendeteksi sel kosong/null.
    """
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    try:
        sheet_name = next((s for s in preferred_sheets if s in wb.sheetnames), wb.sheetnames[0])
        ws = wb[sheet_name]
        rows_iter = ws.iter_rows(values_only=True)
        header_row = next(rows_iter, None)
        if not header_row:
            return sheet_name, []

        header_map: dict[str, int] = {}
        for idx, col in enumerate(header_row):
            if col is not None:
                header_map[str(col).strip().lower()] = idx

        results: list[tuple[int, dict[str, Any]]] = []
        for excel_row_idx, row in enumerate(rows_iter, start=2):
            if not row or all(v is None or str(v).strip() == "" for v in row):
                continue
            first_cell = norm_text(row[0] if len(row) > 0 else "")
            if first_cell.upper().startswith("TOTAL"):
                continue

            row_dict: dict[str, Any] = {}
            for field, col_idx in header_map.items():
                row_dict[field] = row[col_idx] if col_idx < len(row) else None
            results.append((excel_row_idx, row_dict))

        return sheet_name, results
    finally:
        wb.close()


def audit_tps_sources(
    base_dir: Path,
    status_by_file_row: dict[tuple[str, str, int], str],
    status_by_tps_key: dict[tuple[str, str, str, str, str], str],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """
    Mengembalikan:
    - file_status_rows: status kelengkapan per Kab/Kota dan Kecamatan
    - tps_findings: temuan anomali per baris TPS
    - tps_clean_records: seluruh baris TPS yang terbaca untuk agregasi rekonsiliasi
    """
    kab_dirs = sorted(
        p for p in base_dir.iterdir()
        if p.is_dir() and (p.name.lower().startswith("kab ") or p.name.lower().startswith("kota "))
    )

    file_status_rows: list[dict[str, Any]] = []
    tps_findings: list[dict[str, Any]] = []
    tps_clean_records: list[dict[str, Any]] = []

    prov_global_path = base_dir / "Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx"

    has_any_kec_dir = any(
        any(sub.is_dir() and sub.name.lower().startswith("kec ") for sub in kd.iterdir())
        for kd in kab_dirs
    )

    source_files: list[tuple[str, str, Path]] = []

    if has_any_kec_dir:
        for kab_dir in kab_dirs:
            gab_kab = next(
                (p for p in sorted(kab_dir.glob("Gabungan_Hasil_Pilkada_*.xlsx")) if not p.name.startswith("~$")),
                None,
            )
            gt_kab = find_ground_truth_kab_excel(kab_dir)
            kec_dirs = sorted(
                p for p in kab_dir.iterdir()
                if p.is_dir() and p.name.lower().startswith("kec ")
            )
            file_status_rows.append({
                "level": "Kab/Kota",
                "kab_kota": kab_dir.name,
                "kecamatan": "-",
                "file_sumber": gab_kab.name if gab_kab else "(BELUM ADA)",
                "ground_truth": gt_kab.name if gt_kab else "(TIDAK ADA)",
                "jumlah_tps": "-",
                "status": "OK" if gab_kab else "PERINGATAN: Gabungan Kab/Kota belum dibuat",
            })

            for kec_dir in kec_dirs:
                kec_xlsx = find_kecamatan_excel(kec_dir)
                if kec_xlsx is None:
                    file_status_rows.append({
                        "level": "Kecamatan",
                        "kab_kota": kab_dir.name,
                        "kecamatan": kec_dir.name,
                        "file_sumber": "(TIDAK ADA FILE .XLSX)",
                        "ground_truth": "-",
                        "jumlah_tps": 0,
                        "status": "KRITIS: File kecamatan tidak ditemukan",
                    })
                else:
                    source_files.append((kab_dir.name, kec_dir.name, kec_xlsx))
    elif prov_global_path.exists():
        source_files.append(("PROVINSI", "GLOBAL", prov_global_path))

    dup_counter: Counter[tuple[str, str, str, str]] = Counter()
    raw_parsed_rows: list[dict[str, Any]] = []

    for folder_kab, folder_kec, xlsx_path in source_files:
        sheet_name, rows = read_sheet_rows_raw(xlsx_path, ["Data_TPS", "Gabungan_TPS"])
        tps_count = 0

        for excel_row, r in rows:
            kab_val = norm_text(r.get("kab_kota"))
            kec_val = norm_text(r.get("kecamatan"))
            desa_val = norm_text(r.get("desa_kelurahan"))
            tps_val = norm_text(r.get("no_tps"))

            if not kab_val and not kec_val and not desa_val and not tps_val:
                continue

            tps_count += 1
            dup_key = (
                norm_key(kab_val),
                norm_key(kec_val),
                desa_val.upper(),
                tps_val.upper().lstrip("TPS ").zfill(3),
            )
            dup_counter[dup_key] += 1

            nums: dict[str, int | None] = {}
            non_numeric_cols: list[str] = []
            null_cols: list[str] = []

            for col in INPUT_NUMERIC_FIELDS:
                val_int, is_non_num = parse_number(r.get(col))
                nums[col] = val_int
                if is_non_num:
                    non_numeric_cols.append(col)
                elif val_int is None:
                    null_cols.append(col)

            sah_raw, sah_is_formula = parse_number(r.get("suara_sah"))
            jml_raw, jml_is_formula = parse_number(r.get("jumlah_suara"))

            p1 = nums["paslon_1"] or 0
            p2 = nums["paslon_2"] or 0
            p3 = nums["paslon_3"] or 0
            p4 = nums["paslon_4"] or 0
            sah_calc = p1 + p2 + p3 + p4
            sts = nums["suara_tidak_sah"] or 0
            jml_calc = sah_calc + sts
            dpt = nums["dpt"] or 0
            php = nums["pengguna_hak_pilih"] or 0

            raw_parsed_rows.append({
                "folder_kab": folder_kab,
                "folder_kec": folder_kec,
                "file_path": str(xlsx_path.relative_to(base_dir)) if xlsx_path.is_relative_to(base_dir) else xlsx_path.name,
                "sheet": sheet_name,
                "excel_row": excel_row,
                "kab_kota": kab_val,
                "kecamatan": kec_val,
                "desa_kelurahan": desa_val,
                "no_tps": tps_val,
                "dup_key": dup_key,
                "paslon_1": p1,
                "paslon_2": p2,
                "paslon_3": p3,
                "paslon_4": p4,
                "suara_sah": sah_calc,
                "suara_tidak_sah": sts,
                "jumlah_suara": jml_calc,
                "dpt": dpt,
                "pengguna_hak_pilih": php,
                "null_cols": null_cols,
                "non_numeric_cols": non_numeric_cols,
                "sah_raw": sah_raw if not sah_is_formula else None,
                "jml_raw": jml_raw if not jml_is_formula else None,
            })

        if folder_kec != "GLOBAL":
            file_status_rows.append({
                "level": "Kecamatan",
                "kab_kota": folder_kab,
                "kecamatan": folder_kec,
                "file_sumber": xlsx_path.name,
                "ground_truth": "-",
                "jumlah_tps": tps_count,
                "status": "OK" if tps_count > 0 else "KRITIS: 0 baris TPS terbaca",
            })

    for rec in raw_parsed_rows:
        tps_clean_records.append(rec)

        def add_finding(severity: str, category: str, detail: str) -> None:
            kab_out = rec["kab_kota"] or rec["folder_kab"]
            kec_out = rec["kecamatan"] or rec["folder_kec"]
            prev_status = (
                status_by_file_row.get((category, rec["file_path"], rec["excel_row"]))
                or status_by_tps_key.get((
                    category,
                    norm_key(kab_out),
                    norm_key(kec_out),
                    rec["desa_kelurahan"].upper(),
                    rec["no_tps"].upper(),
                ))
                or ""
            )

            tps_findings.append({
                "tingkat": severity,
                "kategori": category,
                "kab_kota": kab_out,
                "kecamatan": kec_out,
                "desa_kelurahan": rec["desa_kelurahan"],
                "no_tps": rec["no_tps"],
                "file_sumber": rec["file_path"],
                "baris_excel": rec["excel_row"],
                "status": prev_status,
                "paslon_1": rec["paslon_1"],
                "paslon_2": rec["paslon_2"],
                "paslon_3": rec["paslon_3"],
                "paslon_4": rec["paslon_4"],
                "suara_sah": rec["suara_sah"],
                "suara_tidak_sah": rec["suara_tidak_sah"],
                "jumlah_suara": rec["jumlah_suara"],
                "dpt": rec["dpt"],
                "pengguna_hak_pilih": rec["pengguna_hak_pilih"],
                "keterangan": detail,
            })

        missing_id = [
            name for name, val in [
                ("kab_kota", rec["kab_kota"]),
                ("kecamatan", rec["kecamatan"]),
                ("desa_kelurahan", rec["desa_kelurahan"]),
                ("no_tps", rec["no_tps"]),
            ] if not val
        ]
        if missing_id:
            add_finding("KRITIS", "Identitas Kosong/Null", f"Kolom identitas kosong: {', '.join(missing_id)}")

        if rec["null_cols"]:
            add_finding("KRITIS", "Sel Angka Kosong/Null", f"Sel bernilai kosong/null pada kolom: {', '.join(rec['null_cols'])}")
        if rec["non_numeric_cols"]:
            add_finding("KRITIS", "Format Non-Numerik", f"Sel bukan angka valid pada kolom: {', '.join(rec['non_numeric_cols'])}")

        neg_cols = [c for c in INPUT_NUMERIC_FIELDS if rec[c] < 0]
        if neg_cols:
            add_finding("KRITIS", "Nilai Negatif", f"Terdapat nilai < 0 pada kolom: {', '.join(neg_cols)}")

        if rec["dpt"] == 0:
            add_finding("KRITIS", "DPT Bernilai 0", "Kolom dpt = 0 (kemungkinan data hilang/belum terisi)")
        if rec["pengguna_hak_pilih"] == 0:
            add_finding("KRITIS", "Pengguna Hak Pilih 0", "Kolom pengguna_hak_pilih = 0")
        if rec["suara_sah"] == 0:
            add_finding("KRITIS", "Semua Paslon 0", "Total suara seluruh paslon (suara_sah) = 0")

        zero_paslon = [f"paslon_{i}" for i in range(1, 5) if rec[f"paslon_{i}"] == 0]
        if 0 < len(zero_paslon) < 4:
            add_finding("INFO", "Ada Paslon Bernilai 0", f"Nilai 0 pada: {', '.join(zero_paslon)} (perlu pastikan apakah memang 0 atau salah baca)")

        if rec["sah_raw"] is not None and rec["sah_raw"] != rec["suara_sah"]:
            add_finding(
                "KRITIS",
                "Suara Sah Tidak Cocok",
                f"suara_sah tertulis ({rec['sah_raw']}) != jumlah paslon 1-4 ({rec['suara_sah']}), selisih {rec['sah_raw'] - rec['suara_sah']}",
            )
        if rec["jml_raw"] is not None and rec["jml_raw"] != rec["jumlah_suara"]:
            add_finding(
                "KRITIS",
                "Jumlah Suara Tidak Cocok",
                f"jumlah_suara tertulis ({rec['jml_raw']}) != sah+tidak sah ({rec['jumlah_suara']}), selisih {rec['jml_raw'] - rec['jumlah_suara']}",
            )

        if rec["jumlah_suara"] != rec["pengguna_hak_pilih"]:
            diff = rec["jumlah_suara"] - rec["pengguna_hak_pilih"]
            add_finding(
                "PERINGATAN",
                "Jumlah Suara != Pengguna Hak Pilih",
                f"jumlah_suara ({rec['jumlah_suara']}) != pengguna_hak_pilih ({rec['pengguna_hak_pilih']}), selisih {diff:+d}",
            )

        if rec["dpt"] > 0 and rec["pengguna_hak_pilih"] > rec["dpt"]:
            add_finding(
                "PERINGATAN",
                "Pengguna Hak Pilih > DPT",
                f"pengguna_hak_pilih ({rec['pengguna_hak_pilih']}) melebihi DPT ({rec['dpt']}) sebesar +{rec['pengguna_hak_pilih'] - rec['dpt']}",
            )
        elif rec["dpt"] > 0 and (rec["pengguna_hak_pilih"] / rec["dpt"]) < 0.20:
            pct = (rec["pengguna_hak_pilih"] / rec["dpt"]) * 100
            add_finding(
                "PERINGATAN",
                "Partisipasi Sangat Rendah (<20%)",
                f"Partisipasi hanya {pct:.1f}% ({rec['pengguna_hak_pilih']}/{rec['dpt']}) — cek kemungkinan salah digit",
            )

        if dup_counter[rec["dup_key"]] > 1:
            add_finding(
                "KRITIS",
                "Duplikat TPS",
                f"TPS ini muncul {dup_counter[rec['dup_key']]} kali dalam dataset",
            )

    return file_status_rows, tps_findings, tps_clean_records


def load_ground_truth_provinsi(base_dir: Path) -> dict[str, dict[str, int]]:
    gt_path = base_dir / "Ground_Truth_Pilgub_Gorontalo_2024.xlsx"
    if not gt_path.exists():
        return {}

    _, rows = read_sheet_rows_raw(gt_path, ["Rekap_Provinsi", "Rekap_Kab_Kota"])
    gt_map: dict[str, dict[str, int]] = {}
    for _, r in rows:
        kab = norm_text(r.get("kab_kota") or r.get("kabupaten_kota") or r.get("wilayah"))
        if not kab:
            continue
        metrics: dict[str, int] = {}
        for f in METRIC_FIELDS:
            val, _ = parse_number(r.get(f))
            metrics[f] = val or 0
        if metrics["suara_sah"] == 0:
            metrics["suara_sah"] = sum(metrics[f"paslon_{i}"] for i in range(1, 5))
        if metrics["jumlah_suara"] == 0:
            metrics["jumlah_suara"] = metrics["suara_sah"] + metrics["suara_tidak_sah"]
        gt_map[norm_key(kab)] = metrics
    return gt_map


def load_ground_truth_kecamatan(base_dir: Path) -> dict[tuple[str, str], dict[str, int]]:
    gt_kec_map: dict[tuple[str, str], dict[str, int]] = {}
    kab_dirs = sorted(
        p for p in base_dir.iterdir()
        if p.is_dir() and (p.name.lower().startswith("kab ") or p.name.lower().startswith("kota "))
    )
    for kab_dir in kab_dirs:
        gt_path = find_ground_truth_kab_excel(kab_dir)
        if not gt_path:
            continue
        _, rows = read_sheet_rows_raw(gt_path, ["Rekap_Kecamatan", "Rekap_Kabupaten", "Rekapitulasi"])
        for _, r in rows:
            kec = norm_text(r.get("kecamatan"))
            if not kec:
                continue
            kab = norm_text(r.get("kab_kota")) or kab_dir.name
            metrics: dict[str, int] = {}
            for f in METRIC_FIELDS:
                val, _ = parse_number(r.get(f))
                metrics[f] = val or 0
            if metrics["suara_sah"] == 0:
                metrics["suara_sah"] = sum(metrics[f"paslon_{i}"] for i in range(1, 5))
            if metrics["jumlah_suara"] == 0:
                metrics["jumlah_suara"] = metrics["suara_sah"] + metrics["suara_tidak_sah"]
            gt_kec_map[(norm_key(kab), norm_key(kec))] = metrics
    return gt_kec_map


def reconcile_ground_truth(
    base_dir: Path,
    tps_records: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    reconcile_rows: list[dict[str, Any]] = []

    agg_kab: dict[str, dict[str, int]] = defaultdict(lambda: defaultdict(int))
    agg_kec: dict[tuple[str, str], dict[str, int]] = defaultdict(lambda: defaultdict(int))
    kab_display: dict[str, str] = {}
    kec_display: dict[tuple[str, str], tuple[str, str]] = {}

    for rec in tps_records:
        k_kab = norm_key(rec["kab_kota"] or rec["folder_kab"])
        k_kec = norm_key(rec["kecamatan"] or rec["folder_kec"])
        kab_display.setdefault(k_kab, rec["kab_kota"] or rec["folder_kab"])
        kec_display.setdefault((k_kab, k_kec), (rec["kab_kota"] or rec["folder_kab"], rec["kecamatan"] or rec["folder_kec"]))
        for f in METRIC_FIELDS:
            agg_kab[k_kab][f] += rec[f]
            agg_kec[(k_kab, k_kec)][f] += rec[f]

    gt_prov = load_ground_truth_provinsi(base_dir)
    gt_kec = load_ground_truth_kecamatan(base_dir)

    for k_kab in sorted(set(agg_kab.keys()) | set(gt_prov.keys())):
        label = kab_display.get(k_kab, k_kab)
        src = agg_kab.get(k_kab, {})
        gt = gt_prov.get(k_kab)
        if gt is None:
            reconcile_rows.append({
                "tingkat": "Kab/Kota",
                "kab_kota": label,
                "kecamatan": "-",
                "status": "INFO: Ground Truth Provinsi tidak ditemukan",
                **{f"selisih_{f}": "-" for f in METRIC_FIELDS},
            })
            continue

        diffs = {f: src.get(f, 0) - gt.get(f, 0) for f in METRIC_FIELDS}
        has_diff = any(v != 0 for v in diffs.values())
        reconcile_rows.append({
            "tingkat": "Kab/Kota",
            "kab_kota": label,
            "kecamatan": "-",
            "status": "SELISIH - CEK MANUAL" if has_diff else "COCOK",
            **{f"selisih_{f}": diffs[f] for f in METRIC_FIELDS},
        })

    for key in sorted(set(agg_kec.keys()) | set(gt_kec.keys())):
        k_kab, k_kec = key
        kab_lbl, kec_lbl = kec_display.get(key, (k_kab, k_kec))
        src = agg_kec.get(key, {})
        gt = gt_kec.get(key)
        if gt is None:
            reconcile_rows.append({
                "tingkat": "Kecamatan",
                "kab_kota": kab_lbl,
                "kecamatan": kec_lbl,
                "status": "INFO: Ground Truth Kecamatan tidak ditemukan",
                **{f"selisih_{f}": "-" for f in METRIC_FIELDS},
            })
            continue

        diffs = {f: src.get(f, 0) - gt.get(f, 0) for f in METRIC_FIELDS}
        has_diff = any(v != 0 for v in diffs.values())
        reconcile_rows.append({
            "tingkat": "Kecamatan",
            "kab_kota": kab_lbl,
            "kecamatan": kec_lbl,
            "status": "SELISIH - CEK MANUAL" if has_diff else "COCOK",
            **{f"selisih_{f}": diffs[f] for f in METRIC_FIELDS},
        })

    return reconcile_rows


def write_audit_report(
    output_path: Path,
    file_status_rows: list[dict[str, Any]],
    tps_findings: list[dict[str, Any]],
    reconcile_rows: list[dict[str, Any]],
    total_tps: int,
) -> None:
    wb = openpyxl.Workbook()

    thin_side = Side(style="thin", color="D0D7DE")
    border_all = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    kritis_fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
    warn_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
    ok_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")

    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10)
    bold_font = Font(name="Calibri", size=10, bold=True)
    num_fmt = "#,##0"

    def style_header(ws: Any, headers: list[str]) -> None:
        ws.freeze_panes = "A2"
        ws.row_dimensions[1].height = 24
        for c_idx, h in enumerate(headers, start=1):
            cell = ws.cell(row=1, column=c_idx, value=h)
            cell.font = header_font
            cell.fill = header_fill
            cell.alignment = Alignment(horizontal="center", vertical="center")
            cell.border = border_all

    # --- Sheet 1: Ringkasan_Audit ---
    ws_sum = wb.active
    ws_sum.title = "Ringkasan_Audit"
    style_header(ws_sum, ["Metrik Audit", "Jumlah", "Keterangan"])

    cnt_kritis = sum(1 for f in tps_findings if f["tingkat"] == "KRITIS")
    cnt_warn = sum(1 for f in tps_findings if f["tingkat"] == "PERINGATAN")
    cnt_info = sum(1 for f in tps_findings if f["tingkat"] == "INFO")
    cnt_selisih_gt = sum(1 for r in reconcile_rows if "SELISIH" in str(r["status"]))
    last_tps_audit_row = max(2, len(tps_findings) + 1)

    summary_data = [
        ("Total Baris TPS Diaudit", total_tps, "Seluruh TPS yang terbaca dari folder kecamatan / gabungan provinsi"),
        ("Temuan KRITIS (Kosong/Null/0/Duplikat/Salah Jumlah)", cnt_kritis, "Wajib dicek dan diperbaiki manual"),
        ("Temuan PERINGATAN (Suara != Pemilih / > DPT / Partisipasi <20%)", cnt_warn, "Perlu verifikasi silang dengan PDF D.Hasil"),
        ("Temuan INFO (Paslon Bernilai 0)", cnt_info, "Cek apakah memang 0 suara atau salah baca OCR"),
        ("Wilayah Selisih vs Ground Truth", cnt_selisih_gt, "Kab/Kota atau Kecamatan yang totalnya berbeda dengan file Ground Truth"),
        ("Status Valid (Data Memang Benar)", f'=COUNTIF(Audit_Baris_TPS!$I$2:$I${last_tps_audit_row},"Valid")', "Temuan yang sudah diverifikasi dan memang benar"),
        ("Status Check (Sudah Diperbaiki Manual)", f'=COUNTIF(Audit_Baris_TPS!$I$2:$I${last_tps_audit_row},"Check")', "Temuan yang sudah dicek/diubah ke data riil"),
        ("Status Belum Dicek (Kosong)", f'=COUNTBLANK(Audit_Baris_TPS!$I$2:$I${last_tps_audit_row})', "Temuan pada Audit_Baris_TPS yang belum diberi status"),
    ]
    for r_idx, (m, val, desc) in enumerate(summary_data, start=2):
        ws_sum.cell(row=r_idx, column=1, value=m).font = bold_font
        c_val = ws_sum.cell(row=r_idx, column=2, value=val)
        c_val.font = bold_font
        c_val.number_format = num_fmt
        c_val.alignment = Alignment(horizontal="right", vertical="center")
        ws_sum.cell(row=r_idx, column=3, value=desc).font = body_font
        for c in range(1, 4):
            ws_sum.cell(row=r_idx, column=c).border = border_all

    ws_sum.column_dimensions["A"].width = 48
    ws_sum.column_dimensions["B"].width = 14
    ws_sum.column_dimensions["C"].width = 62

    # --- Sheet 2: Audit_Vs_Ground_Truth ---
    ws_gt = wb.create_sheet("Audit_Vs_Ground_Truth")
    gt_headers = ["tingkat", "kab_kota", "kecamatan", "status"] + [f"selisih_{f}" for f in METRIC_FIELDS]
    style_header(ws_gt, gt_headers)
    for r_idx, rec in enumerate(reconcile_rows, start=2):
        for c_idx, key in enumerate(gt_headers, start=1):
            c = ws_gt.cell(row=r_idx, column=c_idx, value=rec.get(key))
            c.font = body_font
            c.border = border_all
            if c_idx >= 5 and isinstance(rec.get(key), int):
                c.number_format = "+#,##0;-#,##0;0"
                c.alignment = Alignment(horizontal="right", vertical="center")
        status_val = str(rec.get("status", ""))
        fill = kritis_fill if "SELISIH" in status_val else (ok_fill if status_val == "COCOK" else warn_fill)
        ws_gt.cell(row=r_idx, column=4).fill = fill
    if reconcile_rows:
        ws_gt.auto_filter.ref = f"A1:{get_column_letter(len(gt_headers))}{len(reconcile_rows) + 1}"
    for c_idx in range(1, len(gt_headers) + 1):
        ws_gt.column_dimensions[get_column_letter(c_idx)].width = 20 if c_idx <= 4 else 16

    # --- Sheet 3: Audit_Baris_TPS ---
    ws_tps = wb.create_sheet("Audit_Baris_TPS")
    tps_headers = [
        "tingkat", "kategori", "kab_kota", "kecamatan", "desa_kelurahan", "no_tps",
        "file_sumber", "baris_excel", "status", "paslon_1", "paslon_2", "paslon_3", "paslon_4",
        "suara_sah", "suara_tidak_sah", "jumlah_suara", "dpt", "pengguna_hak_pilih", "keterangan",
    ]
    style_header(ws_tps, tps_headers)
    for r_idx, rec in enumerate(tps_findings, start=2):
        for c_idx, key in enumerate(tps_headers, start=1):
            c = ws_tps.cell(row=r_idx, column=c_idx, value=rec.get(key))
            c.font = body_font
            c.border = border_all
            if c_idx == 8 or (10 <= c_idx <= 18):
                c.number_format = num_fmt
                c.alignment = Alignment(horizontal="right", vertical="center")
            elif c_idx == 9:
                c.alignment = Alignment(horizontal="center", vertical="center")

        # Data Validation dropdown untuk kolom status (I)
    if tps_findings:
        max_row = len(tps_findings) + 1
        ws_tps.auto_filter.ref = f"A1:S{max_row}"

        dv = DataValidation(type="list", formula1='"Check,Valid"', allow_blank=True)
        ws_tps.add_data_validation(dv)
        dv.add(f"I2:I{max_row}")

        # Conditional formatting sebaris penuh sesuai nilai kolom A (tingkat)
        cf_range = f"A2:S{max_row}"
        ws_tps.conditional_formatting.add(
            cf_range,
            FormulaRule(formula=['$A2="KRITIS"'], stopIfTrue=False, fill=kritis_fill),
        )
        ws_tps.conditional_formatting.add(
            cf_range,
            FormulaRule(formula=['$A2="PERINGATAN"'], stopIfTrue=False, fill=warn_fill),
        )
        ws_tps.conditional_formatting.add(
            cf_range,
            FormulaRule(formula=['$A2="INFO"'], stopIfTrue=False, fill=ok_fill),
        )

    tps_widths = [12, 26, 20, 18, 20, 10, 36, 11, 13, 10, 12, 12, 12, 11, 15, 13, 10, 18, 52]
    for c_idx, w in enumerate(tps_widths, start=1):
        ws_tps.column_dimensions[get_column_letter(c_idx)].width = w

    # --- Sheet 4: Audit_Kelengkapan_File ---
    ws_file = wb.create_sheet("Audit_Kelengkapan_File")
    file_headers = ["level", "kab_kota", "kecamatan", "file_sumber", "ground_truth", "jumlah_tps", "status"]
    style_header(ws_file, file_headers)
    for r_idx, rec in enumerate(file_status_rows, start=2):
        for c_idx, key in enumerate(file_headers, start=1):
            c = ws_file.cell(row=r_idx, column=c_idx, value=rec.get(key))
            c.font = body_font
            c.border = border_all
        st = str(rec.get("status", ""))
        if st.startswith("KRITIS"):
            ws_file.cell(row=r_idx, column=7).fill = kritis_fill
        elif st.startswith("PERINGATAN"):
            ws_file.cell(row=r_idx, column=7).fill = warn_fill
        elif st == "OK":
            ws_file.cell(row=r_idx, column=7).fill = ok_fill
    if file_status_rows:
        ws_file.auto_filter.ref = f"A1:G{len(file_status_rows) + 1}"

    file_widths = [12, 22, 22, 36, 36, 12, 38]
    for c_idx, w in enumerate(file_widths, start=1):
        ws_file.column_dimensions[get_column_letter(c_idx)].width = w

    wb.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Audit kelengkapan, nilai kosong/nol/null, konsistensi suara, dan rekonsiliasi Ground Truth."
    )
    parser.add_argument(
        "--base-dir",
        type=Path,
        default=Path(__file__).resolve().parent,
        help="Path ke folder root Gorontalo (default: folder tempat script ini berada).",
    )
    args = parser.parse_args()

    base_dir: Path = args.base_dir.resolve()
    if not base_dir.exists():
        raise SystemExit(f"Folder tidak ditemukan: {base_dir}")

    output_path = base_dir / "Laporan_Audit_Pilkada_Gorontalo_2024.xlsx"
    status_by_file_row, status_by_tps_key = load_existing_status_map(output_path)
    if status_by_file_row or status_by_tps_key:
        print(f"Memuat {len(status_by_file_row)} catatan status ('Valid'/'Check') dari laporan sebelumnya...\n")

    print(f"Menjalankan audit data Pilkada Gorontalo di: {base_dir}\n")
    file_status_rows, tps_findings, tps_clean_records = audit_tps_sources(
        base_dir, status_by_file_row, status_by_tps_key
    )
    reconcile_rows = reconcile_ground_truth(base_dir, tps_clean_records)

    write_audit_report(
        output_path=output_path,
        file_status_rows=file_status_rows,
        tps_findings=tps_findings,
        reconcile_rows=reconcile_rows,
        total_tps=len(tps_clean_records),
    )

    cnt_kritis = sum(1 for f in tps_findings if f["tingkat"] == "KRITIS")
    cnt_warn = sum(1 for f in tps_findings if f["tingkat"] == "PERINGATAN")
    cnt_info = sum(1 for f in tps_findings if f["tingkat"] == "INFO")
    cnt_selisih = sum(1 for r in reconcile_rows if "SELISIH" in str(r["status"]))

    print(f"Total TPS diaudit          : {len(tps_clean_records)}")
    print(f"Temuan KRITIS              : {cnt_kritis}")
    print(f"Temuan PERINGATAN          : {cnt_warn}")
    print(f"Temuan INFO                : {cnt_info}")
    print(f"Selisih vs Ground Truth    : {cnt_selisih} wilayah")
    print(f"\nLaporan lengkap disimpan ke:\n-> {output_path}")


if __name__ == "__main__":
    main()