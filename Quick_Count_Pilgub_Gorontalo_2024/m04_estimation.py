"""Modul 04: Estimator Rasio Berbobot, Standard Error (dengan FPC), dan CI 95%."""

from __future__ import annotations

import numpy as np

from m03_sampling import SampleResult


def estimate_proportions(
    sample: SampleResult,
    Y: np.ndarray,
    V: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Menghitung estimasi proporsi p_hat (4 paslon), Standard Error (SE),
    batas bawah CI 95%, dan batas atas CI 95%.

    Y: array (N, 4) suara paslon_1..4
    V: array (N,) total suara sah
    """
    idx = sample.indices
    w = sample.weights

    y_s = Y[idx]          # (n_actual, 4)
    v_s = V[idx]          # (n_actual,)

    V_hat = float(np.sum(w * v_s))
    if V_hat <= 0:
        zeros = np.zeros(4, dtype=float)
        return zeros, zeros, zeros, zeros

    Y_hat = np.sum(w[:, None] * y_s, axis=0)
    p_hat = Y_hat / V_hat

    # Residual linearized Taylor untuk ratio estimator: e_ij = y_ij - p_hat_j * v_i
    e = y_s - v_s[:, None] * p_hat[None, :]  # (n_actual, 4)

    method = sample.method
    if method in ("SRS", "Systematic"):
        N = sample.meta["N"]
        n = len(idx)
        fpc = max(0.0, 1.0 - n / N)
        # Var(p_hat) = (1 - n/N) * (N^2 / (n * V_hat^2)) * s_e^2
        s_e2 = np.sum(e ** 2, axis=0) / max(1, n - 1)
        var_p = fpc * (N ** 2 / n) * s_e2 / (V_hat ** 2)

    elif method == "Stratified":
        N_h = sample.meta["N_h"]
        n_h = sample.meta["n_h"]
        s_ids = sample.meta["stratum_ids"]
        var_total = np.zeros(4, dtype=float)
        for h in range(len(N_h)):
            mask = s_ids == h
            e_h = e[mask]
            nh = int(n_h[h])
            Nh = int(N_h[h])
            if nh > 1:
                fpc_h = max(0.0, 1.0 - nh / Nh)
                s_eh2 = np.sum(e_h ** 2, axis=0) / (nh - 1)
                var_total += (Nh ** 2) * fpc_h * (s_eh2 / nh)
        var_p = var_total / (V_hat ** 2)

    elif method == "Cluster":
        M = sample.meta["M"]
        m = sample.meta["m"]
        c_ids = sample.meta["cluster_ids"]
        chosen_c = sample.meta["chosen_clusters"]
        fpc_c = max(0.0, 1.0 - m / M)
        E_c = np.array([np.sum(e[c_ids == c], axis=0) for c in chosen_c])  # (m, 4)
        E_bar = np.mean(E_c, axis=0)
        s_E2 = np.sum((E_c - E_bar[None, :]) ** 2, axis=0) / max(1, m - 1)
        var_p = fpc_c * (M ** 2 / m) * s_E2 / (V_hat ** 2)

    elif method == "Multistage":
        # Ultimate cluster variance estimator antar-PSU (Kecamatan terpilih)
        M = sample.meta["M"]
        m = sample.meta["m"]
        psu_ids = sample.meta["psu_ids"]
        chosen_c = sample.meta["chosen_clusters"]
        k_c_map = sample.meta["k_c_map"]
        cluster_sizes = sample.meta["cluster_sizes"]

        fpc_1 = max(0.0, 1.0 - m / M)
        E_hat_c = []
        for c in chosen_c:
            c_int = int(c)
            N_c = int(cluster_sizes[c_int])
            k_c = k_c_map[c_int]
            e_c = e[psu_ids == c_int]
            E_hat_c.append((N_c / k_c) * np.sum(e_c, axis=0))
        E_hat_c_arr = np.array(E_hat_c)
        E_bar = np.mean(E_hat_c_arr, axis=0)
        s_E2 = np.sum((E_hat_c_arr - E_bar[None, :]) ** 2, axis=0) / max(1, m - 1)
        var_p = fpc_1 * (M ** 2 / m) * s_E2 / (V_hat ** 2)
    else:
        raise ValueError(f"Metode tidak dikenal: {method}")

    se = np.sqrt(np.maximum(0.0, var_p))
    ci_low = p_hat - 1.96 * se
    ci_high = p_hat + 1.96 * se
    return p_hat, se, ci_low, ci_high
