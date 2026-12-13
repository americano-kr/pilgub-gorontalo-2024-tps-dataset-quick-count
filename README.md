# 🗳️ Dataset & Simulasi Quick Count Pilgub Gorontalo 2024







Repositori ini menyediakan **dataset lengkap hasil rekapitulasi Pilgub Gorontalo 2024 tingkat TPS (2.012 TPS)** yang telah diekstrak, diaudit, dan direkonsiliasi per kecamatan dan kabupaten/kota, beserta **simulasi perbandingan 5 metode *Probability Sampling* untuk Quick Count** (*SRS, Stratified, Cluster, Systematic, dan Multistage Sampling*).

> **Butuh langsung file rekap Excel seluruh Provinsi Gorontalo?**  
> Unduh langsung file [Gabungan\_Hasil\_Pilkada\_Provinsi\_Gorontalo\_2024.xlsx](https://www.google.com/search?q=.%2FGabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx) di root repositori ini—berisi seluruh **2.012 baris TPS** + rekap otomatis per kecamatan dan kabupaten/kota.

---

## 📊 Ringkasan Data & Ground Truth Provinsi Gorontalo

| Pasangan Calon | Total Suara Sah | Proporsi (%) |
|---|---:|---:|
| **1. Tonny Uloli – Marten A. Taha** | 193.224 | 28,33% |
| **2. Nelson Pomalingo – Kris Wartabone** | 103.986 | 15,25% |
| **3. Hamzah Isa – Abdurrahman Bahmid** | 88.784 | 13,02% |
| **4. Gusnar Ismail – Idah Syahidah** | 296.055 | 43,41% |
| **TOTAL SUARA SAH** | **682.049** | **100,00%** |

- **Cakupan Wilayah:** 6 Kabupaten/Kota (`Boalemo`, `Bone Bolango`, `Gorontalo`, `Gorontalo Utara`, `Pohuwato`, `Kota Gorontalo`) dan **77 Kecamatan**.
- **Total DPT:** `884.270` | **Pengguna Hak Pilih:** `707.662` | **Suara Tidak Sah:** `25.608`.

---

## 🏆 Hasil Utama Simulasi Quick Count (500 Replikasi Monte Carlo)

Evaluasi dilakukan pada ukuran sampel `n = 100, 200, 300, 400` TPS menggunakan estimator rasio berbobot (*Horvitz–Thompson*) dengan *Finite Population Correction* (FPC):

| Peringkat | Metode Sampling | Rata-rata RMSE | Rata-rata \|Bias\| | CI 95% Coverage | Akurasi Pemenang |
| :---: |---|---:|---:|---:|---:|
| 🥇 **1** | **Systematic Sampling** | **0,49%** | 0,018% | 99,81% | **100,0%** |
| 🥈 **2** | **Stratified Random Sampling** | **0,71%** | 0,015% | 96,64% | **100,0%** |
| 🥉 **3** | **Simple Random Sampling (SRS)** | **0,78%** | 0,019% | 94,58% | **100,0%** |
| 4 | **Multistage Sampling (Two-Stage)** | 1,68% | 0,063% | 90,93% | 99,95% |
| 5 | **Cluster Sampling (One-Stage)** | 2,42% | 0,122% | 88,50% | 99,45% |

- **Akurasi Tertinggi:** **Systematic Sampling** (RMSE terendah `0,49%` karena urutan geografis memberikan efek stratifikasi implisit).
- **Keseimbangan Teori & Keterwakilan Wilayah Terbaik:** **Stratified Random Sampling** (RMSE `0,71%`, *coverage* `96,64%`, menjamin keterwakilan proporsional di seluruh 6 Kab/Kota).

---

## 📁 Struktur Direktori Repositori

```text
.
├── Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx   # Dataset gabungan 2.012 TPS se-Provinsi
├── Laporan_Audit_Pilkada_Gorontalo_2024.xlsx             # Laporan audit & rekonsiliasi data
├── data_ground_truth/                                    # PDF & Excel Ground Truth resmi Provinsi & Kab/Kota
├── Kab Boalemo/ ... Kota Gorontalo/                      # Data D.Hasil PDF & Excel per Kecamatan (77 Kec)
├── scripts/                                              # Script ETL penggabungan & audit data Excel
├── Quick_Count_Pilgub_Gorontalo_2024/                    # Kode modular simulasi, dashboard Streamlit & grafik
└── Design/                                               # Poster A3, video explainer, storyboard, & audio narasi
```

---

## 🚀 Panduan Mengambil Data & Menjalankan Proyek (Untuk Pengguna / Kontributor)

### 1. Clone Repositori
```bash
git clone https://github.com/americano-kr/pilgub-gorontalo-2024-tps-dataset-quick-count.git
cd pilgub-gorontalo-2024-tps-dataset-quick-count
```

### 2. Hanya Ingin Mengambil Dataset Excel Saja?
Jika Anda hanya membutuhkan data rekapnya tanpa menjalankan simulasi Python:
- **Seluruh Provinsi (TPS + Rekap Kecamatan + Rekap Kab/Kota):** Buka `Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx`
- **Per Kabupaten/Kota:** Masuk ke folder masing-masing (misal `Kab Boalemo/Gabungan_Hasil_Pilkada_Kab_Boalemo_2024.xlsx`)
- **Ground Truth Resmi:** Lihat folder `data_ground_truth/`

### 3. Menjalankan Simulasi & Dashboard Interaktif
```bash
cd Quick_Count_Pilgub_Gorontalo_2024
pip install -r requirements.txt

# Jalankan simulasi penuh, ekspor workbook Excel, & 3 grafik 300 DPI
python run_all.py

# Buka dashboard interaktif Streamlit
streamlit run app_dashboard.py
```

---

## 🎓 Kredit Akademik
- **Penyusun:** Vierril Kevana Rizqullah (NRP `3325600069`)
- **Mata Kuliah:** Analisa Statistika Terapan — D4 Sains Data Terapan, Politeknik Elektronika Negeri Surabaya (PENS)
- **Dosen Pengampu:** Ronny Susetyoko, S.Si., M.Si
