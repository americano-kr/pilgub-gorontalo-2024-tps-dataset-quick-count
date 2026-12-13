"""Modul 03: Implementasi Lima Metode Probability Sampling pada Populasi TPS."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd


@dataclass
class SampleResult:
    method: str
    indices: np.ndarray
    weights: np.ndarray
    pi: np.ndarray
    n_target: int
    n_actual: int
    meta: dict[str, Any]


def prepare_frame_arrays(df: pd.DataFrame) -> dict[str, Any]:
    """Menyiapkan struktur indeks strata dan cluster untuk simulasi cepat."""
    N = len(df)
    strata_labels = df["kab_kota"].to_numpy()
    unique_strata, strata_idx = np.unique(strata_labels, return_inverse=True)
    strata_groups = [np.where(strata_idx == h)[0] for h in range(len(unique_strata))]
    strata_sizes = np.array([len(g) for g in strata_groups], dtype=int)

    cluster_keys = (df["kab_kota"] + "|" + df["kecamatan"]).to_numpy()
    unique_clusters, cluster_idx = np.unique(cluster_keys, return_inverse=True)
    cluster_groups = [np.where(cluster_idx == c)[0] for c in range(len(unique_clusters))]
    cluster_sizes = np.array([len(g) for g in cluster_groups], dtype=int)

    return {
        "N": N,
        "H": len(unique_strata),
        "strata_names": unique_strata,
        "strata_groups": strata_groups,
        "strata_sizes": strata_sizes,
        "strata_idx": strata_idx,
        "M": len(unique_clusters),
        "cluster_names": unique_clusters,
        "cluster_groups": cluster_groups,
        "cluster_sizes": cluster_sizes,
        "cluster_idx": cluster_idx,
    }


def sample_srs(frame: dict[str, Any], n: int, rng: np.random.Generator) -> SampleResult:
    """1. Simple Random Sampling (SRS) tanpa pengembalian."""
    N = frame["N"]
    n_use = min(n, N)
    idx = rng.choice(N, size=n_use, replace=False)
    pi = np.full(n_use, n_use / N, dtype=float)
    w = np.full(n_use, N / n_use, dtype=float)
    return SampleResult(
        method="SRS",
        indices=idx,
        weights=w,
        pi=pi,
        n_target=n,
        n_actual=n_use,
        meta={"N": N},
    )


def sample_stratified(frame: dict[str, Any], n: int, rng: np.random.Generator) -> SampleResult:
    """2. Stratified Random Sampling (strata = Kabupaten/Kota, alokasi proporsional)."""
    N = frame["N"]
    N_h = frame["strata_sizes"]
    H = frame["H"]

    raw_alloc = n * (N_h / N)
    n_h = np.maximum(2, np.floor(raw_alloc).astype(int))
    n_h = np.minimum(n_h, N_h)

    # Sesuaikan agar total tepat sama dengan n
    diff = n - int(n_h.sum())
    remainders = raw_alloc - n_h
    if diff > 0:
        order = np.argsort(-remainders)
        for h in order:
            if diff == 0:
                break
            if n_h[h] < N_h[h]:
                n_h[h] += 1
                diff -= 1
    elif diff < 0:
        order = np.argsort(remainders)
        for h in order:
            if diff == 0:
                break
            if n_h[h] > 2:
                n_h[h] -= 1
                diff += 1

    idx_parts = []
    pi_parts = []
    w_parts = []
    stratum_id_parts = []
    for h in range(H):
        g = frame["strata_groups"][h]
        chosen = rng.choice(g, size=int(n_h[h]), replace=False)
        pi_val = n_h[h] / N_h[h]
        idx_parts.append(chosen)
        pi_parts.append(np.full(len(chosen), pi_val, dtype=float))
        w_parts.append(np.full(len(chosen), 1.0 / pi_val, dtype=float))
        stratum_id_parts.append(np.full(len(chosen), h, dtype=int))

    indices = np.concatenate(idx_parts)
    return SampleResult(
        method="Stratified",
        indices=indices,
        weights=np.concatenate(w_parts),
        pi=np.concatenate(pi_parts),
        n_target=n,
        n_actual=len(indices),
        meta={"N_h": N_h, "n_h": n_h, "stratum_ids": np.concatenate(stratum_id_parts)},
    )


def sample_cluster(frame: dict[str, Any], n: int, rng: np.random.Generator) -> SampleResult:
    """3. One-Stage Cluster Sampling (cluster = Kecamatan, equal probability)."""
    N = frame["N"]
    M = frame["M"]
    mean_cluster_size = N / M
    m = max(2, min(M, int(round(n / mean_cluster_size))))

    chosen_clusters = rng.choice(M, size=m, replace=False)
    pi_c = m / M
    w_c = M / m

    idx_parts = []
    cluster_id_parts = []
    for c in chosen_clusters:
        g = frame["cluster_groups"][c]
        idx_parts.append(g)
        cluster_id_parts.append(np.full(len(g), c, dtype=int))

    indices = np.concatenate(idx_parts)
    return SampleResult(
        method="Cluster",
        indices=indices,
        weights=np.full(len(indices), w_c, dtype=float),
        pi=np.full(len(indices), pi_c, dtype=float),
        n_target=n,
        n_actual=len(indices),
        meta={
            "M": M,
            "m": m,
            "chosen_clusters": chosen_clusters,
            "cluster_ids": np.concatenate(cluster_id_parts),
        },
    )


def sample_systematic(frame: dict[str, Any], n: int, rng: np.random.Generator) -> SampleResult:
    """4. Systematic Sampling pada frame terurut geografis."""
    N = frame["N"]
    n_use = min(n, N)
    k = N / n_use
    start = rng.uniform(0.0, k)
    idx = np.floor(start + np.arange(n_use) * k).astype(int) % N
    pi = np.full(n_use, n_use / N, dtype=float)
    w = np.full(n_use, N / n_use, dtype=float)
    return SampleResult(
        method="Systematic",
        indices=idx,
        weights=w,
        pi=pi,
        n_target=n,
        n_actual=n_use,
        meta={"N": N, "k": k, "start": start},
    )


def sample_multistage(
    frame: dict[str, Any],
    n: int,
    rng: np.random.Generator,
    stage2_fraction: float = 0.5,
) -> SampleResult:
    """
    5. Two-Stage / Multistage Sampling:
       - Tahap 1 (PSU): Pilih m Kecamatan secara acak tanpa pengembalian (pi_1 = m / M).
       - Tahap 2 (SSU): Di tiap Kecamatan terpilih, pilih ~50% TPS secara acak (pi_2|1 = k_c / N_c).
       - Peluang inklusi akhir: pi_i = pi_1 * pi_2|1.
    """
    N = frame["N"]
    M = frame["M"]
    mean_cluster_size = N / M
    m = max(3, min(M, int(round(n / (stage2_fraction * mean_cluster_size)))))

    chosen_clusters = rng.choice(M, size=m, replace=False)
    pi_1 = m / M

    idx_parts = []
    pi_parts = []
    w_parts = []
    psu_id_parts = []
    k_c_map: dict[int, int] = {}

    for c in chosen_clusters:
        g = frame["cluster_groups"][c]
        N_c = len(g)
        k_c = max(2, min(N_c, int(round(stage2_fraction * N_c))))
        chosen_tps = rng.choice(g, size=k_c, replace=False)
        pi_i = pi_1 * (k_c / N_c)
        idx_parts.append(chosen_tps)
        pi_parts.append(np.full(k_c, pi_i, dtype=float))
        w_parts.append(np.full(k_c, 1.0 / pi_i, dtype=float))
        psu_id_parts.append(np.full(k_c, c, dtype=int))
        k_c_map[int(c)] = k_c

    indices = np.concatenate(idx_parts)
    return SampleResult(
        method="Multistage",
        indices=indices,
        weights=np.concatenate(w_parts),
        pi=np.concatenate(pi_parts),
        n_target=n,
        n_actual=len(indices),
        meta={
            "M": M,
            "m": m,
            "chosen_clusters": chosen_clusters,
            "psu_ids": np.concatenate(psu_id_parts),
            "k_c_map": k_c_map,
            "cluster_sizes": frame["cluster_sizes"],
        },
    )


SAMPLERS = {
    "SRS": sample_srs,
    "Stratified": sample_stratified,
    "Cluster": sample_cluster,
    "Systematic": sample_systematic,
    "Multistage": sample_multistage,
}
