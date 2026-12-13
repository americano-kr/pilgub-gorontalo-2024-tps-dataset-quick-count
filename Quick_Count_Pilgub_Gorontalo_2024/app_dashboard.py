"""Dashboard Interaktif Streamlit: Simulasi Quick Count Pilgub Gorontalo 2024."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from config import COLORS, DEFAULT_EXCEL_INPUT, OUTPUT_DIR, PASLON_COLS, PASLON_NAMES, RANDOM_SEED
from m01_data_loader import compute_ground_truth, load_tps_dataset
from m02_validate import validate_dataset
from m05_simulation import run_monte_carlo

st.set_page_config(
    page_title="Quick Count Pilgub Gorontalo 2024",
    page_icon="📊",
    layout="wide",
)

st.title("Simulasi Quick Count Pilgub Gorontalo 2024")
st.caption("Perbandingan Lima Metode Probability Sampling (SRS, Stratified, Cluster, Systematic, Multistage)")


@st.cache_data
def get_data():
    df = load_tps_dataset(DEFAULT_EXCEL_INPUT)
    gt = compute_ground_truth(df)
    val_sum, val_issues = validate_dataset(df)
    return df, gt, val_sum, val_issues


try:
    df_tps, gt, val_summary, val_issues = get_data()
except FileNotFoundError as exc:
    st.error(f"File dataset tidak ditemukan: {exc}. Letakkan Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx di folder proyek.")
    st.stop()

page = st.sidebar.radio(
    "Navigasi Halaman",
    [
        "Overview",
        "Data Quality",
        "Rekapitulasi",
        "Sampling Simulation",
        "Method Comparison",
        "Candidate Estimates",
        "Audit & Export",
    ],
)

# Muat hasil simulasi tersimpan jika sudah ada
raw_csv = OUTPUT_DIR / "simulasi_raw_replications.csv"
eval_csv = OUTPUT_DIR / "evaluasi_per_paslon.csv"
comp_csv = OUTPUT_DIR / "matriks_perbandingan.csv"
has_saved_sim = raw_csv.exists() and eval_csv.exists() and comp_csv.exists()

if page == "Overview":
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total TPS (Frame)", f"{gt['N_tps']:,}")
    c2.metric("Kabupaten / Kota", f"{gt['n_kab_kota']}")
    c3.metric("Kecamatan", f"{gt['n_kecamatan']}")
    c4.metric("Total Suara Sah", f"{gt['total_sah']:,}")

    st.subheader("Benchmark Proporsi Suara Sah (Ground Truth Populasi Kerja)")
    gt_rows = [
        {
            "Paslon": PASLON_NAMES[c],
            "Total Suara Sah": gt["totals"][c],
            "Proporsi (%)": round(gt["props"][c] * 100, 2),
        }
        for c in PASLON_COLS
    ]
    st.dataframe(pd.DataFrame(gt_rows), use_container_width=True, hide_index=True)

elif page == "Data Quality":
    st.subheader("Ringkasan Validasi Dataset TPS")
    st.dataframe(val_summary, use_container_width=True, hide_index=True)
    st.subheader(f"Daftar Baris Perlu Review ({len(val_issues)} baris)")
    st.dataframe(val_issues, use_container_width=True, hide_index=True)

elif page == "Rekapitulasi":
    level = st.selectbox("Tingkat Agregasi", ["Kabupaten/Kota", "Kecamatan"])
    group_cols = ["kab_kota"] if level == "Kabupaten/Kota" else ["kab_kota", "kecamatan"]
    agg = df_tps.groupby(group_cols, as_index=False)[
        PASLON_COLS + ["suara_sah", "suara_tidak_sah", "jumlah_suara", "dpt", "pengguna_hak_pilih"]
    ].sum()
    st.dataframe(agg, use_container_width=True, hide_index=True)

elif page == "Sampling Simulation":
    st.subheader("Jalankan Simulasi Monte Carlo Interaktif")
    col1, col2, col3 = st.columns(3)
    n_list = col1.multiselect("Ukuran Sampel (n)", [50, 100, 150, 200, 300, 400, 500], default=[100, 200, 300, 400])
    n_rep = col2.slider("Jumlah Replikasi (R)", min_value=50, max_value=1000, value=200, step=50)
    seed = col3.number_input("Random Seed", value=RANDOM_SEED, step=1)

    if st.button("Jalankan Simulasi Sekarang", type="primary"):
        if not n_list:
            st.warning("Pilih minimal 1 ukuran sampel.")
        else:
            with st.spinner("Menjalankan simulasi 5 metode sampling..."):
                raw_df, eval_df, comp_df, best_df = run_monte_carlo(
                    df_tps, gt, sample_sizes=sorted(n_list), n_replications=int(n_rep), seed=int(seed)
                )
                OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
                raw_df.to_csv(raw_csv, index=False)
                eval_df.to_csv(eval_csv, index=False)
                comp_df.to_csv(comp_csv, index=False)
                st.success("Simulasi selesai dan tersimpan!")
                st.dataframe(best_df, use_container_width=True, hide_index=True)

elif page == "Method Comparison":
    if not has_saved_sim:
        st.info("Belum ada hasil simulasi. Jalankan `python run_all.py` atau gunakan tab Sampling Simulation.")
    else:
        comp_df = pd.read_csv(comp_csv)
        comp_df["RMSE (%)"] = comp_df["mean_rmse"] * 100
        comp_df["MOE (%)"] = comp_df["mean_moe"] * 100
        comp_df["CI Coverage (%)"] = comp_df["mean_ci_coverage"] * 100
        comp_df["Akurasi Pemenang (%)"] = comp_df["winner_accuracy"] * 100

        fig = px.line(
            comp_df,
            x="n_target",
            y="RMSE (%)",
            color="method",
            markers=True,
            color_discrete_map=COLORS,
            title="RMSE Rata-rata (%) vs Ukuran Sampel",
        )
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(comp_df, use_container_width=True, hide_index=True)

elif page == "Candidate Estimates":
    if not has_saved_sim:
        st.info("Belum ada hasil simulasi. Jalankan `python run_all.py` terlebih dahulu.")
    else:
        eval_df = pd.read_csv(eval_csv)
        n_sel = st.selectbox("Pilih Ukuran Sampel (n)", sorted(eval_df["n_target"].unique()))
        sub = eval_df[eval_df["n_target"] == n_sel].copy()
        sub["Estimasi (%)"] = sub["mean_est"] * 100
        sub["MOE (%)"] = sub["mean_moe"] * 100
        sub["Ground Truth (%)"] = sub["ground_truth_prop"] * 100

        fig = go.Figure()
        for m in ["SRS", "Stratified", "Systematic", "Multistage", "Cluster"]:
            sm = sub[sub["method"] == m]
            fig.add_trace(
                go.Scatter(
                    x=sm["Estimasi (%)"],
                    y=sm["paslon_nama"],
                    error_x=dict(type="data", array=sm["MOE (%)"], visible=True),
                    mode="markers",
                    name=m,
                    marker=dict(color=COLORS[m], size=9),
                )
            )
        for col in PASLON_COLS:
            fig.add_vline(x=gt["props"][col] * 100, line_dash="dash", line_color="gray", opacity=0.45)
        fig.update_layout(title=f"Estimasi Proporsi & CI 95% per Paslon (n = {n_sel})", xaxis_title="Proporsi (%)")
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(sub, use_container_width=True, hide_index=True)

elif page == "Audit & Export":
    excel_file = OUTPUT_DIR / "Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx"
    if excel_file.exists():
        with open(excel_file, "rb") as f:
            st.download_button(
                "Unduh Workbook Excel Lengkap",
                data=f.read(),
                file_name=excel_file.name,
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            )
    else:
        st.info("Jalankan `python run_all.py` untuk menghasilkan workbook Excel lengkap.")
