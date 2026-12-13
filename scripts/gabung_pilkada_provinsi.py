#!/usr/bin/env python3
"""
Script untuk menggabungkan seluruh file Excel gabungan tingkat Kabupaten/Kota
(Gabungan_Hasil_Pilkada_*_2024.xlsx) di folder Gorontalo menjadi satu file
gabungan tingkat Provinsi di root folder Gorontalo.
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

REKAP_KEC_HEADERS = [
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

REKAP_KAB_HEADERS = [
    "kab_kota",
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


def find_kab_kota_excel(kab_dir: Path) -> Path | None:
    candidates = [
        p
        for p in sorted(kab_dir.glob("Gabungan_Hasil_Pilkada_*.xlsx"))
        if not p.name.startswith("~$")
    ]
    return candidates[0] if candidates else None


def read_tps_rows(xlsx_path: Path) -> list[dict[str, Any]]:
    wb = openpyxl.load_workbook(xlsx_path, data_only=True, read_only=True)
    try:
        if "Gabungan_TPS" in wb.sheetnames:
            sheet_name = "Gabungan_TPS"
        elif "Data_TPS" in wb.sheetnames:
            sheet_name = "Data_TPS"
        else:
            sheet_name = wb.sheetnames[0]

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


def build_provinsi_workbook(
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
    ws_tps.cell(row=total_tps_row, column=1, value="TOTAL PROVINSI GORONTALO")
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
    ws_kec = wb.create_sheet(title="Rekap_Kecamatan")
    ws_kec.freeze_panes = "A2"

    for col_idx, header in enumerate(REKAP_KEC_HEADERS, start=1):
        cell = ws_kec.cell(row=1, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border_all
    ws_kec.row_dimensions[1].height = 24

    kec_list: list[tuple[str, str]] = []
    seen_kec: set[tuple[str, str]] = set()
    for rec in tps_rows:
        key = (rec["kab_kota"], rec["kecamatan"])
        if rec["kecamatan"] and key not in seen_kec:
            seen_kec.add(key)
            kec_list.append(key)

    for idx, (kab_val, kec_val) in enumerate(kec_list, start=2):
        ws_kec.cell(row=idx, column=1, value=kab_val)
        ws_kec.cell(row=idx, column=2, value=kec_val)
        for offset, tps_col in enumerate(["E", "F", "G", "H"], start=3):
            ws_kec.cell(
                row=idx,
                column=offset,
                value=(
                    f"=SUMIFS(Gabungan_TPS!${tps_col}$2:${tps_col}${last_tps_row},"
                    f"Gabungan_TPS!$A$2:$A${last_tps_row},A{idx},"
                    f"Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})"
                ),
            )
        ws_kec.cell(row=idx, column=7, value=f"=SUM(C{idx}:F{idx})")
        ws_kec.cell(
            row=idx,
            column=8,
            value=(
                f"=SUMIFS(Gabungan_TPS!$J$2:$J${last_tps_row},"
                f"Gabungan_TPS!$A$2:$A${last_tps_row},A{idx},"
                f"Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})"
            ),
        )
        ws_kec.cell(row=idx, column=9, value=f"=G{idx}+H{idx}")
        ws_kec.cell(
            row=idx,
            column=10,
            value=(
                f"=SUMIFS(Gabungan_TPS!$L$2:$L${last_tps_row},"
                f"Gabungan_TPS!$A$2:$A${last_tps_row},A{idx},"
                f"Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})"
            ),
        )
        ws_kec.cell(
            row=idx,
            column=11,
            value=(
                f"=SUMIFS(Gabungan_TPS!$M$2:$M${last_tps_row},"
                f"Gabungan_TPS!$A$2:$A${last_tps_row},A{idx},"
                f"Gabungan_TPS!$B$2:$B${last_tps_row},B{idx})"
            ),
        )

        for col_idx in range(1, 12):
            c = ws_kec.cell(row=idx, column=col_idx)
            c.font = body_font
            c.border = border_all
            if idx % 2 == 1:
                c.fill = zebra_fill
            if col_idx >= 3:
                c.number_format = num_fmt
                c.alignment = Alignment(horizontal="right", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center")

    last_kec_row = len(kec_list) + 1
    total_kec_row = last_kec_row + 1
    ws_kec.cell(row=total_kec_row, column=1, value="TOTAL PROVINSI GORONTALO")
    for col_idx in range(1, 12):
        c = ws_kec.cell(row=total_kec_row, column=col_idx)
        if col_idx >= 3:
            col_letter = get_column_letter(col_idx)
            c.value = f"=SUM({col_letter}2:{col_letter}{last_kec_row})"
            c.number_format = num_fmt
            c.alignment = Alignment(horizontal="right", vertical="center")
        c.font = total_font
        c.fill = total_fill
        c.border = border_all

    kec_widths = [22, 20, 12, 12, 12, 12, 13, 16, 14, 12, 19]
    for col_idx, width in enumerate(kec_widths, start=1):
        ws_kec.column_dimensions[get_column_letter(col_idx)].width = width

    # --- Sheet 3: Rekap_Kab_Kota ---
    ws_kab = wb.create_sheet(title="Rekap_Kab_Kota")
    ws_kab.freeze_panes = "A2"

    for col_idx, header in enumerate(REKAP_KAB_HEADERS, start=1):
        cell = ws_kab.cell(row=1, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border_all
    ws_kab.row_dimensions[1].height = 24

    kab_list: list[str] = []
    seen_kab: set[str] = set()
    for rec in tps_rows:
        kab = rec["kab_kota"]
        if kab and kab not in seen_kab:
            seen_kab.add(kab)
            kab_list.append(kab)

    for idx, kab_val in enumerate(kab_list, start=2):
        ws_kab.cell(row=idx, column=1, value=kab_val)
        for offset, tps_col in enumerate(["E", "F", "G", "H"], start=2):
            ws_kab.cell(
                row=idx,
                column=offset,
                value=f"=SUMIFS(Gabungan_TPS!${tps_col}$2:${tps_col}${last_tps_row},Gabungan_TPS!$A$2:$A${last_tps_row},A{idx})",
            )
        ws_kab.cell(row=idx, column=6, value=f"=SUM(B{idx}:E{idx})")
        ws_kab.cell(
            row=idx,
            column=7,
            value=f"=SUMIFS(Gabungan_TPS!$J$2:$J${last_tps_row},Gabungan_TPS!$A$2:$A${last_tps_row},A{idx})",
        )
        ws_kab.cell(row=idx, column=8, value=f"=F{idx}+G{idx}")
        ws_kab.cell(
            row=idx,
            column=9,
            value=f"=SUMIFS(Gabungan_TPS!$L$2:$L${last_tps_row},Gabungan_TPS!$A$2:$A${last_tps_row},A{idx})",
        )
        ws_kab.cell(
            row=idx,
            column=10,
            value=f"=SUMIFS(Gabungan_TPS!$M$2:$M${last_tps_row},Gabungan_TPS!$A$2:$A${last_tps_row},A{idx})",
        )

        for col_idx in range(1, 11):
            c = ws_kab.cell(row=idx, column=col_idx)
            c.font = body_font
            c.border = border_all
            if idx % 2 == 1:
                c.fill = zebra_fill
            if col_idx >= 2:
                c.number_format = num_fmt
                c.alignment = Alignment(horizontal="right", vertical="center")
            else:
                c.alignment = Alignment(horizontal="left", vertical="center")

    last_kab_row = len(kab_list) + 1
    total_kab_row = last_kab_row + 1
    ws_kab.cell(row=total_kab_row, column=1, value="TOTAL PROVINSI GORONTALO")
    for col_idx in range(1, 11):
        c = ws_kab.cell(row=total_kab_row, column=col_idx)
        if col_idx >= 2:
            col_letter = get_column_letter(col_idx)
            c.value = f"=SUM({col_letter}2:{col_letter}{last_kab_row})"
            c.number_format = num_fmt
            c.alignment = Alignment(horizontal="right", vertical="center")
        c.font = total_font
        c.fill = total_fill
        c.border = border_all

    kab_widths = [24, 12, 12, 12, 12, 13, 16, 14, 12, 19]
    for col_idx, width in enumerate(kab_widths, start=1):
        ws_kab.column_dimensions[get_column_letter(col_idx)].width = width

    wb.save(output_path)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gabungkan seluruh file Gabungan_Hasil_Pilkada_*_2024.xlsx menjadi 1 file Provinsi."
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

    all_tps_rows: list[dict[str, Any]] = []
    processed_kab = 0

    print(f"Mengumpulkan file gabungan Kab/Kota di: {base_dir}\n")
    for kab_dir in kab_dirs:
        kab_xlsx = find_kab_kota_excel(kab_dir)
        if kab_xlsx is None:
            print(
                f"  [PERINGATAN] {kab_dir.name}: belum ada file Gabungan_Hasil_Pilkada_*.xlsx "
                "(jalankan gabung_pilkada_kabkota.py terlebih dahulu)"
            )
            continue

        rows = read_tps_rows(kab_xlsx)
        all_tps_rows.extend(rows)
        processed_kab += 1
        print(f"[OK] {kab_dir.name}: {len(rows)} TPS dari {kab_xlsx.name}")

    if not all_tps_rows:
        raise SystemExit("\nTidak ada data TPS yang berhasil digabung.")

    output_path = base_dir / "Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx"
    build_provinsi_workbook(all_tps_rows, output_path)
    print(
        f"\nSelesai! {processed_kab}/{len(kab_dirs)} Kabupaten/Kota "
        f"({len(all_tps_rows)} TPS) digabung ke:\n-> {output_path}"
    )


if __name__ == "__main__":
    main()