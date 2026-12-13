"""Modul 05: Simulasi Monte Carlo untuk Evaluasi 5 Metode Probability Sampling."""

from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from config import PASLON_COLS, PASLON_NAMES
from m03_sampling import SAMPLERS, prepare_frame_arrays
from m04_estimation import estimate_proportions


def run_monte_carlo(
    df: pd.DataFrame,
    gt: dict[str, Any],
    sample_sizes: list[int],
    n_replications: int = 500,
    seed: int = 42,
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Menjalankan simulasi berulang untuk semua metode & skenario ukuran sampel.

    Mengembalikan 4 DataFrame:
    1. raw_reps_df: hasil mentah setiap replikasi
    2. eval_paslon_df: metrik evaluasi per metode, ukuran sampel, dan paslon
    3. compare_matrix_df: ringkasan komparatif lintas paslon per metode & ukuran sampel
    4. best_method_df: evaluasi & ranking metode terbaik
    """
    frame = prepare_frame_arrays(df)
    Y = df[PASLON_COLS].to_numpy(dtype=float)
    V = df["suara_sah"].to_numpy(dtype=float)
    p_true = np.array([gt["props"][c] for c in PASLON_COLS], dtype=float)
    true_winner_idx = int(np.argmax(p_true))

    rng = np.random.default_rng(seed)
    rep_records: list[dict[str, Any]] = []

    for n_target in sample_sizes:
        for method_name, sampler_fn in SAMPLERS.items():
            for rep in range(1, n_replications + 1):
                sample = sampler_fn(frame, n_target, rng)
                p_hat, se, ci_low, ci_high = estimate_proportions(sample, Y, V)
                pred_winner_idx = int(np.argmax(p_hat))

                rec: dict[str, Any] = {
                    "n_target": n_target,
                    "n_actual": sample.n_actual,
                    "method": method_name,
                    "replication": rep,
                    "pred_winner": PASLON_COLS[pred_winner_idx],
                    "winner_correct": int(pred_winner_idx == true_winner_idx),
                }
                for j, col in enumerate(PASLON_COLS):
                    rec[f"est_{col}"] = float(p_hat[j])
                    rec[f"err_{col}"] = float(p_hat[j] - p_true[j])
                    rec[f"se_{col}"] = float(se[j])
                    rec[f"moe_{col}"] = float(1.96 * se[j])
                    rec[f"ci_low_{col}"] = float(ci_low[j])
                    rec[f"ci_high_{col}"] = float(ci_high[j])
                    rec[f"covered_{col}"] = int(ci_low[j] <= p_true[j] <= ci_high[j])
                rep_records.append(rec)

    raw_reps_df = pd.DataFrame(rep_records)

    # Hitung metrik evaluasi per (n_target, method, paslon)
    eval_rows: list[dict[str, Any]] = []
    for (n_target, method_name), grp in raw_reps_df.groupby(["n_target", "method"], sort=False):
        mean_n_actual = float(grp["n_actual"].mean())
        winner_acc = float(grp["winner_correct"].mean())

        for j, col in enumerate(PASLON_COLS):
            errs = grp[f"err_{col}"].to_numpy()
            ests = grp[f"est_{col}"].to_numpy()
            ses = grp[f"se_{col}"].to_numpy()
            moes = grp[f"moe_{col}"].to_numpy()
            covs = grp[f"covered_{col}"].to_numpy()

            bias = float(np.mean(errs))
            variance = float(np.var(ests, ddof=1))
            mse = float(np.mean(errs ** 2))
            rmse = float(np.sqrt(mse))
            mae = float(np.mean(np.abs(errs)))
            mean_se = float(np.mean(ses))
            mean_moe = float(np.mean(moes))
            coverage = float(np.mean(covs))

            eval_rows.append({
                "n_target": int(n_target),
                "mean_n_actual": round(mean_n_actual, 2),
                "method": method_name,
                "paslon": col,
                "paslon_nama": PASLON_NAMES[col],
                "ground_truth_prop": float(p_true[j]),
                "mean_est": float(np.mean(ests)),
                "bias": bias,
                "variance": variance,
                "mse": mse,
                "rmse": rmse,
                "mae": mae,
                "mean_se": mean_se,
                "mean_moe": mean_moe,
                "ci_coverage_95": coverage,
                "winner_accuracy": winner_acc,
            })

    eval_paslon_df = pd.DataFrame(eval_rows)

    # Matriks perbandingan ringkas (rata-rata lintas 4 paslon per metode & ukuran sampel)
    compare_matrix_df = (
        eval_paslon_df.groupby(["n_target", "method"], as_index=False, sort=False)
        .agg(
            mean_n_actual=("mean_n_actual", "first"),
            mean_abs_bias=("bias", lambda s: float(np.mean(np.abs(s)))),
            mean_variance=("variance", "mean"),
            mean_mse=("mse", "mean"),
            mean_rmse=("rmse", "mean"),
            mean_mae=("mae", "mean"),
            mean_se=("mean_se", "mean"),
            mean_moe=("mean_moe", "mean"),
            mean_ci_coverage=("ci_coverage_95", "mean"),
            winner_accuracy=("winner_accuracy", "first"),
        )
    )

    # Evaluasi Metode Terbaik (pada n_target terbesar / menengah, atau rata-rata seluruh skenario)
    best_df = (
        compare_matrix_df.groupby("method", as_index=False)
        .agg(
            avg_rmse=("mean_rmse", "mean"),
            avg_abs_bias=("mean_abs_bias", "mean"),
            avg_moe=("mean_moe", "mean"),
            avg_ci_coverage=("mean_ci_coverage", "mean"),
            avg_winner_acc=("winner_accuracy", "mean"),
        )
    )
    best_df["coverage_gap_from_95"] = (best_df["avg_ci_coverage"] - 0.95).abs()
    best_df = best_df.sort_values(["avg_rmse", "coverage_gap_from_95", "avg_abs_bias"]).reset_index(drop=True)
    best_df.insert(0, "peringkat", range(1, len(best_df) + 1))

    return raw_reps_df, eval_paslon_df, compare_matrix_df, best_df
