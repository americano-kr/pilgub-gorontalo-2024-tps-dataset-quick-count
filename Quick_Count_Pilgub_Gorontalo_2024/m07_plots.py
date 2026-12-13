"""Modul 07: Membuat 3 Grafik Prioritas (300 DPI) untuk Laporan & Poster Infografis."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from config import COLORS, PASLON_COLS, PASLON_NAMES


def generate_priority_plots(
    output_dir: Path,
    compare_matrix_df: pd.DataFrame,
    eval_paslon_df: pd.DataFrame,
    raw_reps_df: pd.DataFrame,
    gt: dict[str, Any],
    focus_n: int = 200,
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#CCCCCC",
        "axes.linewidth": 0.8,
    })
    created: list[Path] = []

    # 1. Line Chart: RMSE (%) vs Ukuran Sampel (n)
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=300)
    for method in ["SRS", "Stratified", "Cluster", "Systematic", "Multistage"]:
        sub = compare_matrix_df[compare_matrix_df["method"] == method].sort_values("n_target")
        ax.plot(
            sub["n_target"],
            sub["mean_rmse"] * 100.0,
            marker="o",
            linewidth=2.2,
            label=method,
            color=COLORS[method],
        )
    ax.set_title("Perbandingan RMSE Estimasi Proporsi Suara vs Ukuran Sampel (n)", fontsize=13, fontweight="bold", color="#00629B", pad=12)
    ax.set_xlabel("Ukuran Sampel Target (Jumlah TPS)", fontsize=10.5)
    ax.set_ylabel("Rata-rata RMSE (Poin Persentase, %)", fontsize=10.5)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(title="Metode Sampling", frameon=True)
    fig.tight_layout()
    p1 = output_dir / "grafik_1_rmse_vs_sample_size.png"
    fig.savefig(p1, dpi=300)
    plt.close(fig)
    created.append(p1)

    # 2. Forest Plot: Estimasi Rata-rata + CI 95% (mean_moe) pada focus_n vs Ground Truth
    avail_n = sorted(eval_paslon_df["n_target"].unique())
    use_n = focus_n if focus_n in avail_n else avail_n[len(avail_n) // 2]
    sub_n = eval_paslon_df[eval_paslon_df["n_target"] == use_n]

    fig, axes = plt.subplots(2, 2, figsize=(11, 7.2), dpi=300, sharey=True)
    methods_order = ["SRS", "Stratified", "Systematic", "Multistage", "Cluster"]
    for ax, col in zip(axes.flat, PASLON_COLS):
        sub_p = sub_n[sub_n["paslon"] == col].set_index("method").reindex(methods_order)
        gt_pct = gt["props"][col] * 100.0
        y_pos = np.arange(len(methods_order))
        means = sub_p["mean_est"].to_numpy() * 100.0
        moes = sub_p["mean_moe"].to_numpy() * 100.0
        bar_colors = [COLORS[m] for m in methods_order]

        for i, m in enumerate(methods_order):
            ax.errorbar(
                means[i],
                y_pos[i],
                xerr=moes[i],
                fmt="o",
                color=bar_colors[i],
                ecolor=bar_colors[i],
                elinewidth=2.0,
                capsize=4,
                markersize=6,
            )
        ax.axvline(gt_pct, color="#D62728", linestyle="--", linewidth=1.5, label=f"Ground Truth ({gt_pct:.2f}%)")
        ax.set_yticks(y_pos)
        ax.set_yticklabels(methods_order, fontsize=9.5)
        ax.set_title(PASLON_NAMES[col], fontsize=10.5, fontweight="bold", color="#00629B")
        ax.set_xlabel("Proporsi Suara Sah (%)", fontsize=9)
        ax.grid(True, axis="x", linestyle="--", alpha=0.35)
        ax.legend(loc="lower right", fontsize=8)

    fig.suptitle(f"Forest Plot Estimasi Proporsi & CI 95% vs Ground Truth (n = {use_n} TPS)", fontsize=13, fontweight="bold", color="#00629B")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    p2 = output_dir / "grafik_2_forest_plot_estimasi_ci.png"
    fig.savefig(p2, dpi=300)
    plt.close(fig)
    created.append(p2)

    # 3. Boxplot Error Simulasi pada Paslon Pemenang (Paslon 4) pada focus_n
    winner_col = gt["winner"]
    sub_rep = raw_reps_df[raw_reps_df["n_target"] == use_n]
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=300)
    data_box = [sub_rep[sub_rep["method"] == m][f"err_{winner_col}"].to_numpy() * 100.0 for m in methods_order]
    bp = ax.boxplot(data_box, patch_artist=True, showfliers=True)
    ax.set_xticks(range(1, len(methods_order) + 1))
    ax.set_xticklabels(methods_order)
    for patch, m in zip(bp["boxes"], methods_order):
        patch.set_facecolor(COLORS[m])
        patch.set_alpha(0.7)
    ax.axhline(0.0, color="#D62728", linestyle="--", linewidth=1.4, label="Error = 0 (Ground Truth)")
    ax.set_title(f"Sebaran Error Estimasi Simulasi ({PASLON_NAMES[winner_col]}, n = {use_n} TPS)", fontsize=12.5, fontweight="bold", color="#00629B", pad=12)
    ax.set_ylabel("Error Estimasi (Poin Persentase, %)", fontsize=10.5)
    ax.grid(True, axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="upper right")
    fig.tight_layout()
    p3 = output_dir / "grafik_3_boxplot_error_simulasi.png"
    fig.savefig(p3, dpi=300)
    plt.close(fig)
    created.append(p3)

    return created