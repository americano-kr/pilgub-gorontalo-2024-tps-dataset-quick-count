# Simulasi Quick Count Pilgub Gorontalo 2024

Proyek Analisis Statistika Terapan (D4 Sains Data Terapan) yang membandingkan 5 metode *probability sampling* (**SRS**, **Stratified**, **Cluster**, **Systematic**, dan **Multistage**) pada populasi TPS Pilgub Gorontalo 2024.

## Struktur Modul
- `config.py` — konfigurasi paslon, skenario ukuran sampel, replikasi, seed, dan palet warna PENS.
- `m01_data_loader.py` — membaca `Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx` dan menghitung Ground Truth.
- `m02_validate.py` — validasi kualitas data TPS (duplikat, nol/negatif, selisih suara).
- `m03_sampling.py` — implementasi 5 desain *probability sampling* beserta probabilitas inklusi ($\pi_i$) dan bobot ($w_i$).
- `m04_estimation.py` — estimator rasio berbobot, Standard Error (dengan FPC / *ultimate cluster*), dan CI 95%.
- `m05_simulation.py` — simulasi Monte Carlo berulang dan metrik evaluasi (Bias, Variance, MSE, RMSE, MAE, Coverage, MOE, Akurasi Pemenang).
- `m06_export_excel.py` — ekspor workbook `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx`.
- `m07_plots.py` — 3 grafik prioritas (300 DPI) untuk laporan & poster infografis.
- `run_all.py` — menjalankan seluruh pipeline dari awal sampai ekspor Excel & grafik.
- `app_dashboard.py` — dashboard interaktif Streamlit.

## Cara Menjalankan (Windows PowerShell / Terminal)
1. Letakkan `Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx` di dalam folder proyek ini (sejajar dengan `run_all.py`).
2. Instal library yang dibutuhkan:
   ```powershell
   pip install -r requirements.txt
   ```
3. Jalankan seluruh simulasi, ekspor Excel, dan grafik:
   ```powershell
   python run_all.py
   ```
   *(Opsional: atur skenario, misal `python run_all.py --sample-sizes 100 200 300 400 --replications 500`)*
4. Buka dashboard interaktif Streamlit:
   ```powershell
   streamlit run app_dashboard.py
   ```
