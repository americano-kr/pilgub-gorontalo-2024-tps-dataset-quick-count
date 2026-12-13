#!/usr/bin/env python3
"""
Script untuk menggabungkan seluruh file Excel (.xlsx) tingkat kecamatan
di dalam folder masing-masing Kabupaten/Kota (Gorontalo) menjadi satu file
gabungan di root folder setiap Kabupaten/Kota.
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Any

import openpyxl
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

TPS_HEADERS = [
    "kab_kota",
    "kecamatan",
    "desa_kelurahan",
    "no_tps",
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

REKAP_HEADERS = [
    "kab_kota",
    "kecamatan",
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

NUMERIC_FIELDS = {
    "paslon_1",
    "paslon_2",
    "paslon_3",
    "paslon_4",
    "suara_tidak_sah",
    "dpt",
    "pengguna_hak_pilih",
}


def to_int(value: Any) -> int:
    if value is None or value == "":
        return 0
    if isinstance(value, (int, float)):
        return int(round(value))
    text = str(value).strip().replace(",", "").replace(".", "")
    if not text or text.startswith("="):
        return 0
    try:
        return int(float(text))
    except ValueError:
        return 0


def find_kecamatan_excel(kec_dir: Path) -> Path | None:
    candidates = [
        p
        for p in sorted(kec_dir.glob("Hasil_Pilkada_Kecamatan_*.xlsx"))
        if not p.name.startswith("~$")
    ]
    if candidates:
        return candidates[0]

    fallback = [
        p
        for p in sorted(kec_dir.glob("*.xlsx"))
        if not p.name.startswith("~$")
    ]
    return fallback[0] if fallback else None


def read_tps_rows(xlsx_path: Path) -> list[dict[str, Any]]:
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    try:
        sheet_name = "Data_TPS" if "Data_TPS" in wb.sheetnames else wb.sheetnames[0]
        ws = wb[sheet_name]
        rows_iter = ws.iter_rows(values_only=True)

        header_row = next(rows_iter, None)
        if not header_row:
            return []

        header_map: dict[str, int] = {}
        for idx, col_name in enumerate(header_row):
            if col_name is not None:
                header_map[str(col_name).strip().lower()] = idx

        extracted: list[dict[str, Any]] = []
        for row in rows_iter:
            if not row or all(v is None or str(v).strip() == "" for v in row):
                continue

            kab_val = row[header_map.get("kab_kota", 0)] if len(row) > 0 else None
            if kab_val is not None and str(kab_val).strip().upper().startswith("TOTAL"):
                continue

            tps_idx = header_map.get("no_tps", 3)
            tps_val = row[tps_idx] if len(row) > tps_idx else None
            if tps_val is None or str(tps_val).strip() == "":
                continue

            record: dict[str, Any] = {}
            for fallback_idx, field in enumerate(TPS_HEADERS):
                if field in ("suara_sah", "jumlah_suara"):
                    continue
                col_idx = header_map.get(field, fallback_idx)
                raw = row[col_idx] if col_idx < len(row) else None
                if field in NUMERIC_FIELDS:
                    record[field] = to_int(raw)
                else:
                    record[field] = "" if raw is None else str(raw).strip()

            extracted.append(record)

        return extracted
    finally:
        wb.close()


def style_workbook(
    kab_name: str,
    tps_rows: list[dict[str, Any]],
    output_path: Path,
) -> None:
    wb = openpyxl.Workbook()

    thin_side = Side(style="thin", color="D0D7DE")
    border_all = Border(left=thin_side, right=thin_side, top=thin_side, bottom=thin_side)
    header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
    zebra_fill = PatternFill(start_color="F6F8FA", end_color="F6F8FA", fill_type="solid")
    total_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")

    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10)
    total_font = Font(name="Calibri", size=10, bold=True)
    num_fmt = "#,##0"

    # --- Sheet 1: Gabungan_TPS ---
    ws_tps = wb.active
    ws_tps.title = "Gabungan_TPS"
    ws_tps.freeze_panes = "A2"

    for col_idx, header in enumerate(TPS_HEADERS, start=1):
        cell = ws_tps.cell(row=1, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border_all
    ws_tps.row_dimensions[1].height = 24

    for idx, rec in enumerate(tps_rows, start=2):
        ws_tps.cell(row=idx, column=1, value=rec["kab_kota"])
        ws_tps.cell(row=idx, column=2, value=rec["kecamatan"])
        ws_tps.cell(row=idx, column=3, value=rec["desa_kelurahan"])
        ws_tps.cell(row=idx, column=4, value=rec["no_tps"])
        ws_tps.cell(row=idx, column=5, value=rec["paslon_1"])
        ws_tps.cell(row=idx, column=6, value=rec["paslon_2"])
        ws_tps.cell(row=idx, column=7, value=rec["paslon_3"])
        ws_tps.cell(row=idx, column=8, value=rec["paslon_4"])
        ws_tps.cell(row=idx, column=9, value=f"=SUM(E{idx}:H{idx})")
        ws_tps.cell(row=idx, column=10, value=rec["suara_tidak_sah"])
        ws_tps.cell(row=idx, column=11, value=f"=I{idx}+J{idx}")
        ws_tps.cell(row=idx, column=12, value=rec["dpt"])
        ws_tps.cell(row=idx, column=13, value=rec["pengguna_hak_pilih"])

        for col_idx in range(1, 14):
            c = ws_tps.cell(row=idx, column=col_idx)
            c.font = body_font
            c.border = border_all
            if idx % 2 == 1:
                c.fill = zebra_fill
            if col_idx >= 5:
                c.number_format = num_fmt
                c.alignment = Alignment(horizontal="right", vertical="center")
            elif col_idx == 4:
                c.alignment = Alignment(horizontal="center", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center")

    last_tps_row = len(tps_rows) + 1
    total_tps_row = last_tps_row + 1
    ws_tps.cell(row=total_tps_row, column=1, value=f"TOTAL {kab_name.upper()}")
    for col_idx in range(1, 14):
        c = ws_tps.cell(row=total_tps_row, column=col_idx)
        if col_idx >= 5:
            col_letter = get_column_letter(col_idx)
            c.value = f"=SUM({col_letter}2:{col_letter}{last_tps_row})"
            c.number_format = num_fmt
            c.alignment = Alignment(horizontal="right", vertical="center")
        c.font = total_font
        c.fill = total_fill
        c.border = border_all

    tps_widths = [22, 18, 22, 11, 12, 12, 12, 12, 13, 16, 14, 12, 19]
    for col_idx, width in enumerate(tps_widths, start=1):
        ws_tps.column_dimensions[get_column_letter(col_idx)].width = width

    # --- Sheet 2: Rekap_Kecamatan ---
    ws_rek = wb.create_sheet(title="Rekap_Kecamatan")
    ws_rek.freeze_panes = "A2"

    for col_idx, header in enumerate(REKAP_HEADERS, start=1):
        cell = ws_rek.cell(row=1, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border_all
    ws_rek.row_dimensions[1].height = 24

    kec_list: list[tuple[str, str]] = []
    seen_kec: set[str] = set()
    for rec in tps_rows:
        kec = rec["kecamatan"]
        if kec and kec not in seen_kec:
            seen_kec.add(kec)
            kec_list.append((rec["kab_kota"], kec))

    for idx, (kab_val, kec_val) in enumerate(kec_list, start=2):
        ws_rek.cell(row=idx, column=1, value=kab_val)
        ws_rek.cell(row=idx, column=2, value=kec_val)
        # paslon_1..4 (E..H in Gabungan_TPS)
        for offset, tps_col in enumerate(["E", "F", "G", "H"], start=3):
            ws_rek.cell(
                row=idx,
                column=offset,
                value=f"=SUMIFS(Gabungan_TPS!${tps_col}$2:${tps_col}${last_tps_row},Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})",
            )
        # suara_sah
        ws_rek.cell(row=idx, column=7, value=f"=SUM(C{idx}:F{idx})")
        # suara_tidak_sah (J in Gabungan_TPS)
        ws_rek.cell(
            row=idx,
            column=8,
            value=f"=SUMIFS(Gabungan_TPS!$J$2:$J${last_tps_row},Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})",
        )
        # jumlah_suara
        ws_rek.cell(row=idx, column=9, value=f"=G{idx}+H{idx}")
        # dpt (L in Gabungan_TPS)
        ws_rek.cell(
            row=idx,
            column=10,
            value=f"=SUMIFS(Gabungan_TPS!$L$2:$L${last_tps_row},Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})",
        )
        # pengguna_hak_pilih (M in Gabungan_TPS)
        ws_rek.cell(
            row=idx,
            column=11,
            value=f"=SUMIFS(Gabungan_TPS!$M$2:$M${last_tps_row},Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})",
        )

        for col_idx in range(1, 12):
            c = ws_rek.cell(row=idx, column=col_idx)
            c.font = body_font
            c.border = border_all
            if idx % 2 == 1:
                c.fill = zebra_fill
            if col_idx >= 3:
                c.number_format = num_fmt
                c.alignment = Alignment(horizontal="right", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center")

    last_rek_row = len(kec_list) + 1
    total_rek_row = last_rek_row + 1
    ws_rek.cell(row=total_rek_row, column=1, value=f"TOTAL {kab_name.upper()}")
    for col_idx in range(1, 12):
        c = ws_rek.cell(row=total_rek_row, column=col_idx)
        if col_idx >= 3:
            col_letter = get_column_letter(col_idx)
            c.value = f"=SUM({col_letter}2:{col_letter}{last_rek_row})"
            c.number_format = num_fmt
            c.alignment = Alignment(horizontal="right", vertical="center")
        c.font = total_font
        c.fill = total_fill
        c.border = border_all

    rek_widths = [22, 20, 12, 12, 12, 12, 13, 16, 14, 12, 19]
    for col_idx, width in enumerate(rek_widths, start=1):
        ws_rek.column_dimensions[get_column_letter(col_idx)].width = width

    wb.save(output_path)


def merge_kab_kota(kab_dir: Path) -> None:
    kec_dirs = sorted(
        p for p in kab_dir.iterdir()
        if p.is_dir() and p.name.lower().startswith("kec ")
    )
    if not kec_dirs:
        print(f"[SKIP] {kab_dir.name}: tidak ditemukan subfolder 'Kec ...'")
        return

    all_tps_rows: list[dict[str, Any]] = []
    processed_kec = 0

    for kec_dir in kec_dirs:
        xlsx_path = find_kecamatan_excel(kec_dir)
        if xlsx_path is None:
            print(f"  [PERINGATAN] {kab_dir.name}/{kec_dir.name}: tidak ada file .xlsx")
            continue

        rows = read_tps_rows(xlsx_path)
        all_tps_rows.extend(rows)
        processed_kec += 1

    if not all_tps_rows:
        print(f"[SKIP] {kab_dir.name}: tidak ada baris TPS yang terbaca")
        return

    safe_name = kab_dir.name.replace(" ", "_")
    output_path = kab_dir / f"Gabungan_Hasil_Pilkada_{safe_name}_2024.xlsx"
    style_workbook(kab_dir.name, all_tps_rows, output_path)
    print(
        f"[OK] {kab_dir.name}: {processed_kec}/{len(kec_dirs)} kecamatan, "
        f"{len(all_tps_rows)} TPS -> {output_path.name}"
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gabungkan file Excel kecamatan per Kabupaten/Kota di folder Gorontalo."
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

    kab_dirs = sorted(
        p for p in base_dir.iterdir()
        if p.is_dir() and (p.name.lower().startswith("kab ") or p.name.lower().startswith("kota "))
    )

    if not kab_dirs:
        raise SystemExit(f"Tidak ditemukan folder 'Kab ...' atau 'Kota ...' di: {base_dir}")

    print(f"Memproses {len(kab_dirs)} Kabupaten/Kota di: {base_dir}\n")
    for kab_dir in kab_dirs:
        merge_kab_kota(kab_dir)
    print("\nSelesai!")


if __name__ == "__main__":
    main()