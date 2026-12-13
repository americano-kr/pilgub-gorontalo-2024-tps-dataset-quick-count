"""Modul 06: Ekspor Workbook Excel Lengkap Sesuai Struktur Project Brief."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import openpyxl
import pandas as pd
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from config import PASLON_COLS, PASLON_NAMES

METHODOLOGY_ROWS = [
    {
        "Metode": "SRS (Simple Random Sampling)",
        "Unit_Tahap": "1 tahap: langsung memilih n TPS dari N TPS populasi",
        "Probabilitas_Inklusi": "pi_i = n / N (sama untuk semua TPS)",
        "Estimator_dan_Variance": "Ratio estimator self-weighting; Taylor-linearized variance dengan FPC (1 - n/N)",
        "Kelebihan": "Sederhana, tidak bias, cocok sebagai baseline pembanding",
        "Keterbatasan": "Biaya/waktu lapangan tinggi jika diterapkan nyata karena TPS tersebar acak se-provinsi",
    },
    {
        "Metode": "Stratified Random Sampling",
        "Unit_Tahap": "1 tahap per strata: membagi populasi ke 6 Kab/Kota, alokasi proporsional n_h",
        "Probabilitas_Inklusi": "pi_hi = n_h / N_h",
        "Estimator_dan_Variance": "Ratio estimator berbobot strata; gabungan varians per strata dengan FPC_h (1 - n_h/N_h)",
        "Kelebihan": "Menjamin keterwakilan tiap Kab/Kota dan menurunkan varians jika antar-kabupaten heterogen",
        "Keterbatasan": "Membutuhkan informasi strata lengkap di sampling frame",
    },
    {
        "Metode": "Cluster Sampling (One-Stage)",
        "Unit_Tahap": "1 tahap cluster: memilih m Kecamatan dari M=77 Kecamatan, mengamati seluruh TPS di dalamnya",
        "Probabilitas_Inklusi": "pi_i = m / M",
        "Estimator_dan_Variance": "Ratio estimator berbobot cluster; varians antar-total residual cluster dengan FPC (1 - m/M)",
        "Kelebihan": "Efisien secara logistik karena tim hanya turun ke sedikit kecamatan",
        "Keterbatasan": "Varians/RMSE lebih besar akibat korelasi intra-cluster (homogenitas suara dalam satu kecamatan)",
    },
    {
        "Metode": "Systematic Sampling",
        "Unit_Tahap": "1 tahap terurut: frame diurutkan geografis (Kab/Kec/Desa/TPS), interval k=N/n, random start",
        "Probabilitas_Inklusi": "pi_i = n / N",
        "Estimator_dan_Variance": "Ratio estimator; aproksimasi varians SRS untuk 1 sampel, varians empiris antar-replikasi dihitung di Monte Carlo",
        "Kelebihan": "Mudah dilaksanakan dan otomatis menyebar merata secara geografis",
        "Keterbatasan": "Rentan jika ada periodisitas tersembunyi pada urutan frame",
    },
    {
        "Metode": "Multistage Sampling (Two-Stage)",
        "Unit_Tahap": "2 tahap: Tahap 1 pilih m Kecamatan (PSU), Tahap 2 pilih ~50% TPS di tiap Kecamatan terpilih (SSU)",
        "Probabilitas_Inklusi": "pi_i = (m / M) * (k_c / N_c)",
        "Estimator_dan_Variance": "Horvitz-Thompson ratio estimator berbobot 1/pi_i; ultimate cluster variance antar-PSU",
        "Kelebihan": "Menyeimbangkan efisiensi geografis cluster dengan sebaran wilayah lebih luas daripada one-stage cluster",
        "Keterbatasan": "Perhitungan bobot dan varians lebih kompleks serta n aktual sedikit bervariasi",
    },
]


def _write_df_sheet(
    wb: openpyxl.Workbook,
    title: str,
    df: pd.DataFrame,
    percent_cols: set[str] | None = None,
    int_cols: set[str] | None = None,
    float_cols: set[str] | None = None,
) -> None:
    ws = wb.create_sheet(title=title)
    ws.freeze_panes = "A2"

    thin = Side(style="thin", color="D0D7DE")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    header_fill = PatternFill(start_color="00629B", end_color="00629B", fill_type="solid")
    zebra_fill = PatternFill(start_color="F6F8FA", end_color="F6F8FA", fill_type="solid")
    header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
    body_font = Font(name="Calibri", size=10)

    percent_cols = percent_cols or set()
    int_cols = int_cols or set()
    float_cols = float_cols or set()

    if df.empty:
        ws.cell(1, 1, "Tidak ada data / temuan.")
        return

    headers = list(df.columns)
    ws.row_dimensions[1].height = 24
    for c_idx, h in enumerate(headers, start=1):
        cell = ws.cell(1, c_idx, h)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = border

    for r_idx, row in enumerate(df.itertuples(index=False), start=2):
        for c_idx, (col_name, val) in enumerate(zip(headers, row), start=1):
            c = ws.cell(r_idx, c_idx, val)
            c.font = body_font
            c.border = border
            if r_idx % 2 == 1:
                c.fill = zebra_fill
            if col_name in percent_cols:
                c.number_format = "0.00%"
                c.alignment = Alignment(horizontal="right", vertical="center")
            elif col_name in int_cols:
                c.number_format = "#,##0"
                c.alignment = Alignment(horizontal="right", vertical="center")
            elif col_name in float_cols:
                c.number_format = "0.000000"
                c.alignment = Alignment(horizontal="right", vertical="center")

    ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(df) + 1}"
    for c_idx, h in enumerate(headers, start=1):
        max_len = max([len(str(h))] + [len(str(v)) for v in df[h].head(50).tolist()])
        ws.column_dimensions[get_column_letter(c_idx)].width = min(48, max(12, max_len + 4))


def export_workbook(
    output_path: Path,
    df_tps: pd.DataFrame,
    gt: dict[str, Any],
    val_summary: pd.DataFrame,
    val_issues: pd.DataFrame,
    eval_paslon_df: pd.DataFrame,
    compare_matrix_df: pd.DataFrame,
    best_method_df: pd.DataFrame,
) -> None:
    wb = openpyxl.Workbook()
    # Hapus sheet default setelah sheet pertama dibuat
    default_ws = wb.active

    rekap_kec = (
        df_tps.groupby(["kab_kota", "kecamatan"], as_index=False)[
            PASLON_COLS + ["suara_sah", "suara_tidak_sah", "jumlah_suara", "dpt", "pengguna_hak_pilih"]
        ]
        .sum()
    )
    rekap_kab = (
        df_tps.groupby("kab_kota", as_index=False)[
            PASLON_COLS + ["suara_sah", "suara_tidak_sah", "jumlah_suara", "dpt", "pengguna_hak_pilih"]
        ]
        .sum()
    )
    gt_df = pd.DataFrame([
        {
            "paslon": col,
            "nama_paslon": PASLON_NAMES[col],
            "suara_sah": gt["totals"][col],
            "proporsi": gt["props"][col],
            "status_pemenang": "PEMENANG" if col == gt["winner"] else "-",
        }
        for col in PASLON_COLS
    ])

    int_tps = set(PASLON_COLS + ["suara_sah", "suara_tidak_sah", "jumlah_suara", "dpt", "pengguna_hak_pilih", "row_excel"])
    pct_sim = {"ground_truth_prop", "mean_est", "ci_coverage_95", "winner_accuracy", "mean_ci_coverage", "avg_ci_coverage", "avg_winner_acc", "proporsi"}
    flt_sim = {"bias", "variance", "mse", "rmse", "mae", "mean_se", "mean_moe", "mean_abs_bias", "mean_variance", "mean_mse", "mean_rmse", "mean_mae", "avg_rmse", "avg_abs_bias", "avg_moe", "coverage_gap_from_95"}

    _write_df_sheet(wb, "Dataset_TPS", df_tps, int_cols=int_tps)
    _write_df_sheet(wb, "Rekap_Kecamatan", rekap_kec, int_cols=int_tps)
    _write_df_sheet(wb, "Rekap_Kabupaten_Kota", rekap_kab, int_cols=int_tps)
    _write_df_sheet(wb, "Ground_Truth", gt_df, percent_cols={"proporsi"}, int_cols={"suara_sah"})
    _write_df_sheet(wb, "Validasi_Data", val_summary, int_cols={"Nilai"})
    _write_df_sheet(wb, "Data_Perlu_Review", val_issues)
    _write_df_sheet(wb, "Matriks_Metodologi", pd.DataFrame(METHODOLOGY_ROWS))
    _write_df_sheet(wb, "Hasil_Simulasi", eval_paslon_df, percent_cols=pct_sim, float_cols=flt_sim, int_cols={"n_target"})
    _write_df_sheet(wb, "Matriks_Perbandingan", compare_matrix_df, percent_cols=pct_sim, float_cols=flt_sim, int_cols={"n_target"})
    _write_df_sheet(wb, "Evaluasi_Metode_Terbaik", best_method_df, percent_cols=pct_sim, float_cols=flt_sim, int_cols={"peringkat"})

    wb.remove(default_ws)
    wb.save(output_path)
