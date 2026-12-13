"""
buat_narasi.py - membuat 24 file narasi (seg01.mp3 ... seg24.mp3) dengan suara neural Edge TTS.

Cara pakai (Windows / Mac / Linux, perlu internet):
    pip install edge-tts
    python buat_narasi.py                 -> suara laki-laki (Ardi), ejaan disesuaikan agar istilah Inggris terbaca jelas
    python buat_narasi.py gadis           -> suara perempuan (Gadis)
    python buat_narasi.py ardi --asli     -> ejaan asli tanpa penyesuaian (untuk dibandingkan)
    python buat_narasi.py ardi --rate=-5% -> sedikit lebih lambat (-10% .. +10%)

Hasil ada di folder  narasi_<suara>/  -> ZIP folder itu lalu kirim ke Claude.
"""
import asyncio, json, os, re, sys

VOICES = {"ardi": "id-ID-ArdiNeural", "gadis": "id-ID-GadisNeural"}

# (nomor, waktu mulai dalam detik, batas durasi detik, teks)
SEGS = [
 (1, 0.5, 16.5, "Setiap kali pemilu selesai, publik selalu menunggu satu pertanyaan besar: siapa yang menang? Masalahnya, rekapitulasi resmi berjenjang dari ribuan TPS butuh waktu berhari-hari hingga berminggu-minggu."),
 (2, 18.3, 15.8, "Di sinilah Quick Count, atau hitung cepat, hadir. Bukan untuk mendahului hasil resmi KPU, melainkan memberi gambaran hasil pemilu secara cepat dan ilmiah dalam hitungan jam."),
 (3, 35.4, 6.4, "Quick Count bukan survei opini, dan bukan exit poll yang menanyai pemilih di luar bilik."),
 (4, 42.2, 11.0, "Quick Count mengambil sampel TPS resmi yang sudah dihitung panitia, lalu menggunakan metode probability sampling untuk mengestimasi proporsi suara tingkat provinsi."),
 (5, 53.7, 15.5, "Artinya, setiap TPS punya peluang terpilih yang jelas dan terukur, sehingga akurasi dan margin of error-nya bisa dihitung secara matematis."),
 (6, 70.4, 7.6, "Dalam proyek ini, kami membangun simulasi Quick Count menggunakan data riil Pilgub Gorontalo dua ribu dua puluh empat."),
 (7, 78.2, 13.8, "Setelah proses ekstraksi dan audit kualitas data, sampling frame final kami mencakup dua ribu dua belas TPS, di enam kabupaten dan kota, dan tujuh puluh tujuh kecamatan, dengan total enam ratus delapan puluh dua ribu empat puluh sembilan suara sah."),
 (8, 92.4, 16.8, "Data resmi ini menjadi Ground Truth. Bukan untuk memilih sampel, melainkan sebagai tolok ukur untuk menguji seberapa akurat metode sampling kita."),
 (9, 110.4, 7.4, "Pertanyaan utamanya: dari lima metode probability sampling, mana yang paling unggul?"),
 (10, 118.2, 11.6, "Pertama, Simple Random Sampling. Mengambil n TPS secara acak langsung dari seluruh provinsi. Adil, tapi di lapangan lokasinya bisa sangat terpencar."),
 (11, 130.3, 12.2, "Kedua, Stratified Random Sampling. Membagi populasi ke dalam enam kabupaten dan kota terlebih dahulu, agar tiap daerah terwakili secara proporsional."),
 (12, 143.3, 12.2, "Ketiga, Systematic Sampling. Mengurutkan TPS secara geografis, memilih titik awal acak, lalu mengambil setiap interval ke-k, sehingga sebarannya otomatis merata."),
 (13, 156.1, 10.9, "Keempat, Cluster Sampling. Memilih beberapa kecamatan saja, lalu menghitung seluruh TPS di dalamnya. Hemat logistik, tapi berisiko bias jika suara antar kecamatan berbeda jauh."),
 (14, 167.3, 7.4, "Kelima, Multistage Sampling. Memilih kecamatan di tahap pertama, lalu mengambil sebagian TPS saja di tahap kedua."),
 (15, 175.4, 9.6, "Agar perbandingannya adil, kelima metode diuji pada populasi yang sama, dengan empat ukuran sampel: seratus, dua ratus, tiga ratus, dan empat ratus TPS."),
 (16, 185.2, 12.0, "Masing-masing diulang sebanyak lima ratus kali simulasi Monte Carlo, menggunakan estimator rasio berbobot dan koreksi populasi terbatas."),
 (17, 198.2, 16.1, "Setiap metode lalu dinilai dari error rata-ratanya atau RMSE, Bias, cakupan Confidence Interval sembilan puluh lima persen, hingga ketepatan memprediksi pemenang."),
 (18, 215.8, 13.2, "Hasil simulasinya sangat kontras. Pada grafik RMSE, Systematic, Stratified, dan SRS konsisten menghasilkan error di bawah satu persen, bahkan sejak sampel dua ratus TPS."),
 (19, 229.8, 12.5, "Sebaliknya, Cluster Sampling memiliki error paling lebar, rata-rata dua koma empat dua persen, karena TPS dalam satu kecamatan cenderung memiliki pola pilihan yang mirip."),
 (20, 243.2, 11.4, "Pada forest plot dan boxplot, terlihat jelas bahwa interval kepercayaan Systematic dan Stratified paling sempit dan presisi, mengelilingi nilai Ground Truth."),
 (21, 255.4, 2.4, "Jadi, metode mana yang terbaik?"),
 (22, 257.8, 11.0, "Secara akurasi murni, Systematic Sampling pada frame yang terurut geografis menempati peringkat pertama, dengan RMSE terendah nol koma empat sembilan persen, dan akurasi pemenang seratus persen."),
 (23, 269.0, 15.8, "Namun, jika mempertimbangkan keterwakilan wilayah dan teori varians yang paling aman, Stratified Random Sampling, dengan RMSE nol koma tujuh satu persen dan coverage sembilan puluh enam koma enam persen, adalah pilihan paling seimbang dan mudah dipertanggungjawabkan di lapangan."),
 (24, 285.5, 14.0, "Singkatnya, desain sampling menentukan kualitas Quick Count. Dengan memilih metode yang tepat, sampel kecil pun mampu memotret suara ratusan ribu pemilih secara akurat. Terima kasih!"),
]

# penyesuaian ejaan supaya istilah Inggris terbaca jelas oleh suara Indonesia
PHON = {
 "Simple Random Sampling": "Simpel Rendom Sempling", "Stratified Random Sampling": "Stratifaid Rendom Sempling",
 "Systematic Sampling": "Sistematik Sempling", "Cluster Sampling": "Klaster Sempling",
 "Multistage Sampling": "Multisteij Sempling", "probability sampling": "probabiliti sempling",
 "sampling frame": "sempling frem", "margin of error": "mardjin of eror", "Confidence Interval": "Konfiden Interval",
 "Quick Count": "Kuik Kaunt", "exit poll": "eksit pol", "Monte Carlo": "Monte Karlo", "Ground Truth": "Graund Tru",
 "Systematic": "Sistematik", "Stratified": "Stratifaid", "Cluster": "Klaster", "sampling": "sempling",
 "forest plot": "forest plot", "boxplot": "boks plot", "coverage": "koverej", "Bias": "Bayas",
 "RMSE": "er em es e", "SRS": "es er es", "TPS": "te pe es", "KPU": "ka pe u", "ke-k": "ke-ka", "frame": "frem",
}
def fonetik(t):
    for k in sorted(PHON, key=len, reverse=True):
        t = re.sub(r"(?<![A-Za-z])" + re.escape(k) + r"(?![A-Za-z])", PHON[k], t)
    t = re.sub(r"\bn TPS\b", "en TPS", t)
    return t

async def main():
    import edge_tts
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    flags = [a for a in sys.argv[1:] if a.startswith("--")]
    nama = (args[0] if args else "ardi").lower()
    voice = VOICES.get(nama, nama)
    asli = "--asli" in flags
    rate = next((f.split("=", 1)[1] for f in flags if f.startswith("--rate=")), "+0%")
    out = f"narasi_{nama}" + ("_asli" if asli else "")
    os.makedirs(out, exist_ok=True)
    jadwal = []
    for no, start, mx, teks in SEGS:
        kata = teks if asli else fonetik(teks)
        path = os.path.join(out, f"seg{no:02d}.mp3")
        for percobaan in range(3):
            try:
                await edge_tts.Communicate(kata, voice, rate=rate).save(path); break
            except Exception as e:
                print("ulang", no, e); await asyncio.sleep(2)
        print(f"seg{no:02d} selesai")
        jadwal.append(dict(no=no, start=start, maks_durasi=mx, teks=teks))
    json.dump(jadwal, open(os.path.join(out, "jadwal.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\nSELESAI. ZIP folder '{out}' lalu kirim ke Claude.")

if __name__ == "__main__":
    asyncio.run(main())
