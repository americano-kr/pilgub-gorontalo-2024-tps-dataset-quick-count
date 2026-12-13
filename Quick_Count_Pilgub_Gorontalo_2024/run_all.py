#!/usr/bin/env python3
"""
Entry point utama: menjalankan seluruh pipeline Simulasi Quick Count Pilgub Gorontalo 2024
dari file Excel gabungan provinsi hingga workbook evaluasi & 3 grafik prioritas.
"""

from __future__ import annotations

import argparse
from pathlib import Path

from config import DEFAULT_EXCEL_INPUT, N_REPLICATIONS, OUTPUT_DIR, RANDOM_SEED, SAMPLE_SIZES
from m01_data_loader import compute_ground_truth, load_tps_dataset
from m02_validate import validate_dataset
from m05_simulation import run_monte_carlo
from m06_export_excel import export_workbook
from m07_plots import generate_priority_plots


def main() -> None:
    parser = argparse.ArgumentParser(description="Pipeline Simulasi Quick Count Pilgub Gorontalo 2024.")
    parser.add_argument("--input", type=Path, default=DEFAULT_EXCEL_INPUT, help="Path ke Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx")
    parser.add_argument("--output-dir", type=Path, default=OUTPUT_DIR, help="Folder output hasil simulasi")
    parser.add_argument("--sample-sizes", type=int, nargs="+", default=SAMPLE_SIZES, help="Daftar ukuran sampel n")
    parser.add_argument("--replications", type=int, default=N_REPLICATIONS, help="Jumlah replikasi Monte Carlo per skenario")
    parser.add_argument("--seed", type=int, default=RANDOM_SEED, help="Random seed agar hasil reprodusibel")
    args = parser.parse_args()

    args.output_dir.mkdir(parents=True, exist_ok=True)

    print(f"[1/5] Memuat dataset TPS dari: {args.input}")
    df_tps = load_tps_dataset(args.input)
    gt = compute_ground_truth(df_tps)
    print(f"      Populasi kerja: {gt['N_tps']} TPS | {gt['n_kab_kota']} Kab/Kota | {gt['n_kecamatan']} Kecamatan | Total Suara Sah: {gt['total_sah']:,}")

    print("[2/5] Menjalankan validasi kualitas data...")
    val_summary, val_issues = validate_dataset(df_tps)
    print(val_summary.to_string(index=False))

    print(f"\n[3/5] Menjalankan simulasi Monte Carlo (n={args.sample_sizes}, R={args.replications}, seed={args.seed})...")
    raw_reps_df, eval_paslon_df, compare_matrix_df, best_method_df = run_monte_carlo(
        df_tps, gt, sample_sizes=args.sample_sizes, n_replications=args.replications, seed=args.seed
    )
    raw_reps_df.to_csv(args.output_dir / "simulasi_raw_replications.csv", index=False)
    eval_paslon_df.to_csv(args.output_dir / "evaluasi_per_paslon.csv", index=False)
    compare_matrix_df.to_csv(args.output_dir / "matriks_perbandingan.csv", index=False)

    print("\n      Ringkasan Ranking Metode (rata-rata lintas skenario & paslon):")
    print(best_method_df.to_string(index=False))

    excel_out = args.output_dir / "Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx"
    print(f"\n[4/5] Mengekspor workbook Excel lengkap ke: {excel_out}")
    export_workbook(
        output_path=excel_out,
        df_tps=df_tps,
        gt=gt,
        val_summary=val_summary,
        val_issues=val_issues,
        eval_paslon_df=eval_paslon_df,
        compare_matrix_df=compare_matrix_df,
        best_method_df=best_method_df,
    )

    print("[5/5] Membuat 3 grafik prioritas (300 DPI)...")
    plots = generate_priority_plots(args.output_dir, compare_matrix_df, eval_paslon_df, raw_reps_df, gt)
    for p in plots:
        print(f"      -> {p.name}")

    print("\nSelesai! Untuk membuka dashboard interaktif, jalankan:")
    print("  streamlit run app_dashboard.py")


if __name__ == "__main__":
    main()
