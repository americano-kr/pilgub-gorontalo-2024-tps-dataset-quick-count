"""Konfigurasi utama proyek Simulasi Quick Count Pilgub Gorontalo 2024."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_EXCEL_INPUT = BASE_DIR / "Gabungan_Hasil_Pilkada_Provinsi_Gorontalo_2024.xlsx"
DEFAULT_GT_INPUT = BASE_DIR / "Ground_Truth_Pilgub_Gorontalo_2024.xlsx"
OUTPUT_DIR = BASE_DIR / "output_hasil"

PASLON_NAMES = {
    "paslon_1": "1. Tonny Uloli – Marten A. Taha",
    "paslon_2": "2. Nelson Pomalingo – Kris Wartabone",
    "paslon_3": "3. Hamzah Isa – Abdurrahman Bahmid",
    "paslon_4": "4. Gusnar Ismail – Idah Syahidah",
}
PASLON_COLS = ["paslon_1", "paslon_2", "paslon_3", "paslon_4"]

# Skenario simulasi default (dapat diubah via CLI atau Dashboard)
SAMPLE_SIZES = [100, 200, 300, 400]
N_REPLICATIONS = 500
RANDOM_SEED = 42

# Warna tema (PENS Blue & Gold + aksen)
COLORS = {
    "SRS": "#00629B",
    "Stratified": "#2E8B57",
    "Cluster": "#D95F02",
    "Systematic": "#7570B3",
    "Multistage": "#E7298A",
    "PENS_BLUE": "#00629B",
    "PENS_GOLD": "#FFC72C",
}
