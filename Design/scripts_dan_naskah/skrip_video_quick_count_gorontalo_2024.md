# Skrip Video Animasi 2D (5 Menit, 16:9 Landscape)

**Judul:** Simulasi Quick Count Pilgub Gorontalo 2024: Membandingkan 5 Metode *Probability Sampling*

**Durasi Target:** 5 Menit (00:00 – 05:00) | **Rasio:** 16:9 (1920×1080)

**Gaya Visual:** Animasi 2D *flat-vector* bergaris tegas & warna hangat (biru PENS `#00629B`, kuning `#FFC72C`, krem/putih) dengan karakter maskot kotak suara/peneliti yang ekspresif.

## Ringkasan Pembagian 8 Adegan (Total 300 Detik)

| Scene | Waktu | Topik | Durasi | 
| ----- | ----- | ----- | ----- | 
| 1 | 00:00 – 00:35 | Hook & Masalah: Kenapa Quick Count Ada? | 35 dtk | 
| 2 | 00:35 – 01:10 | Apa Itu Quick Count & Kenapa Harus Ilmiah? | 35 dtk | 
| 3 | 01:10 – 01:50 | Profil Populasi & Data Penelitian (Gorontalo 2024) | 40 dtk | 
| 4 | 01:50 – 02:55 | Mengenal 5 Metode *Probability Sampling* | 65 dtk | 
| 5 | 02:55 – 03:35 | Desain Simulasi Monte Carlo (500 Replikasi) | 40 dtk | 
| 6 | 03:35 – 04:15 | Hasil Perbandingan (3 Grafik Asli Penelitian) | 40 dtk | 
| 7 | 04:15 – 04:45 | Metode Terbaik & Alasannya (Trade-Off Nyata) | 30 dtk | 
| 8 | 04:45 – 05:00 | Penutup & Kredit Akademik | 15 dtk | 

## Detail Naskah, Visual, dan Cue Audio per Scene

### Scene 1 (00:00 – 00:35) — Hook: Kenapa Ada Quick Count?

* **Visual (16:9):**

  * Layar terbelah: kiri menunjukkan peta Gorontalo dengan 2.012 titik TPS kecil dan tumpukan formulir rekapitulasi yang lambat terisi (jam berputar); kanan menunjukkan karakter kotak suara lucu melambaikan tangan sambil memunculkan ikon petir/kilat dan angka persentase cepat.

* **Narasi (Voice-Over):**

  > "Setiap kali pemilu selesai, publik selalu menunggu satu pertanyaan besar: siapa yang menang? Masalahnya, rekapitulasi resmi berjenjang dari ribuan TPS butuh waktu berhari-hari hingga berminggu-minggu. Di sinilah **Quick Count** atau hitung cepat hadir. Bukan untuk mendahului hasil resmi KPU, melainkan memberi gambaran hasil pemilu secara cepat dan ilmiah dalam hitungan jam."

* **Cue Audio / SFX:**

  * `00:00` BGM upbeat ringan (lofi/corporate tech, volume -18 dB).

  * `00:08` SFX *clock ticking* pelan.

  * `00:18` SFX *whoosh* + *pop* saat karakter Quick Count muncul.

### Scene 2 (00:35 – 01:10) — Apa Itu Quick Count?

* **Visual (16:9):**

  * Animasi 2D: Populasi besar berisi 2.012 kotak TPS → kaca pembesar/magnet mengambil sebagian kecil sampel (misal 200 TPS) → masuk ke mesin kalkulator bertuliskan *"Probability Sampling + Estimator"* → keluar grafik batang proporsi 4 paslon dengan pita *Margin of Error*.

* **Narasi (Voice-Over):**

  > "Quick Count bukan survei opini dan bukan *exit poll* yang menanyai pemilih di luar bilik. Quick Count mengambil **sampel TPS resmi** yang sudah dihitung panitia, lalu menggunakan **metode probability sampling** untuk mengestimasi proporsi suara tingkat provinsi. Artinya, setiap TPS punya peluang terpilih yang jelas dan terukur—sehingga akurasi dan *margin of error*-nya bisa dihitung secara matematis."

* **Cue Audio / SFX:**

  * `00:40` SFX *pop* beruntun saat sampel TPS tertarik keluar.

  * `00:55` SFX *chime* lembut saat pita *Margin of Error* muncul.

### Scene 3 (01:10 – 01:50) — Data & Populasi Penelitian (Pilgub Gorontalo 2024)

* **Visual (16:9):**

  * Kartu statistik animasi muncul satu per satu: **2.012 TPS** | **6 Kabupaten/Kota** | **77 Kecamatan** | **682.049 Total Suara Sah**.

  * Di bawahnya muncul 4 kartu pasangan calon (*Ground Truth*):

    1. Tonny Uloli – Marten A. Taha: **28,33%** (193.224)

    2. Nelson Pomalingo – Kris Wartabone: **15,25%** (103.986)

    3. Hamzah Isa – Abdurrahman Bahmid: **13,02%** (88.784)

    4. Gusnar Ismail – Idah Syahidah: **43,41%** (296.055)

* **Narasi (Voice-Over):**

  > "Dalam proyek ini, kami membangun simulasi Quick Count menggunakan data riil **Pilgub Gorontalo 2024**. Setelah proses ekstraksi dan audit kualitas data, sampling frame final kami mencakup **2.012 TPS** di **6 kabupaten/kota** dan **77 kecamatan**, dengan total **682.049 suara sah**. Data resmi ini menjadi *Ground Truth*—bukan untuk memilih sampel, melainkan sebagai tolok ukur untuk menguji seberapa akurat metode sampling kita."

* **Cue Audio / SFX:**

  * `01:14` SFX *count-up / tick* saat angka 2.012 dan 682.049 naik.

  * `01:30` SFX *whoosh* halus saat 4 kartu paslon masuk dari kanan.

### Scene 4 (01:50 – 02:55) — Perbandingan 5 Metode *Probability Sampling*

* **Visual (16:9):**

  * Lima panel animasi bergantian (masing-masing \~12 detik) dengan diagram titik TPS:

    1. **SRS (Simple Random Sampling):** Titik acak tersebar di seluruh layar.

    2. **Stratified Random Sampling:** Layar terbagi 6 kotak warna (6 Kab/Kota), tiap kotak diambil sampel proporsional.

    3. **Systematic Sampling:** Titik TPS berbaris rapi per wilayah, lalu garis penunjuk melompat setiap interval $k$ setelah titik awal acak.

    4. **Cluster Sampling (One-Stage):** 77 kecamatan digambar sebagai gugus; beberapa gugus dipilih lalu **seluruh** TPS di dalamnya menyala.

    5. **Multistage Sampling (Two-Stage):** Tahap 1 memilih beberapa kecamatan, Tahap 2 hanya mengambil 50% TPS di dalam kecamatan terpilih.

* **Narasi (Voice-Over):**

  > "Pertanyaan utamanya: dari lima metode *probability sampling*, mana yang paling unggul?
  > Pertama, **Simple Random Sampling**—mengambil $n$ TPS secara acak langsung dari seluruh provinsi; adil, tapi di lapangan lokasinya bisa sangat terpencar.
  > Kedua, **Stratified Random Sampling**—membagi populasi ke dalam 6 kabupaten/kota terlebih dahulu agar tiap daerah terwakili secara proporsional.
  > Ketiga, **Systematic Sampling**—mengurutkan TPS secara geografis, memilih titik awal acak, lalu mengambil setiap interval ke-$k$ sehingga sebarannya otomatis merata.
  > Keempat, **Cluster Sampling**—memilih beberapa kecamatan saja, lalu menghitung seluruh TPS di dalamnya; hemat logistik, tapi berisiko bias jika suara antar-kecamatan berbeda jauh.
  > Kelima, **Multistage Sampling**—memilih kecamatan di tahap pertama, lalu mengambil sebagian TPS saja di tahap kedua."

* **Cue Audio / SFX:**

  * Gunakan SFX *click/pop* pelan di setiap transisi metode (`01:58`, `02:10`, `02:23`, `02:36`, `02:47`).

### Scene 5 (02:55 – 03:35) — Desain Simulasi Monte Carlo

* **Visual (16:9):**

  * Animasi *loop* mesin simulasi: Skenario ukuran sampel $n = 100, 200, 300, 400$ **TPS** × **5 Metode** × **500 Replikasi Monte Carlo** (= 10.000 eksperimen sampel).

  * Muncul ikon 4 metrik evaluasi: **RMSE** (akurasi), **Bias**, **CI 95% Coverage**, dan **Akurasi Prediksi Pemenang**.

* **Narasi (Voice-Over):**

  > "Agar perbandingannya adil, kelima metode diuji pada populasi yang sama dengan empat ukuran sampel: **100, 200, 300, dan 400 TPS**. Masing-masing diulang sebanyak **500 kali simulasi Monte Carlo** menggunakan estimator rasio berbobot dan koreksi populasi terbatas. Setiap metode lalu dinilai dari error rata-ratanya atau **RMSE**, **Bias**, cakupan **Confidence Interval 95%**, hingga ketepatan memprediksi pemenang."

* **Cue Audio / SFX:**

  * `03:00` SFX *digital processing / blip* ringan.

  * `03:20` SFX *ding* saat 4 ikon metrik muncul.

### Scene 6 (03:35 – 04:15) — Hasil Perbandingan (Menampilkan 3 Grafik Asli)

* **Visual (16:9):**

  * Tampilkan bergantian 3 grafik PNG asli hasil Python dengan animasi *zoom/highlight*:

    1. `grafik_1_rmse_vs_sample_size.png` (sorot garis ungu **Systematic**, hijau **Stratified**, biru **SRS** di bawah 1%, vs oranye **Cluster** di atas 2%).

    2. `grafik_2_forest_plot_estimasi_ci.png` (sorot betapa sempitnya whisker **Systematic/Stratified/SRS** di sekitar garis merah *Ground Truth*).

    3. `grafik_3_boxplot_error_simulasi.png` (sorot kotak tersempit pada **Systematic** dan terlebar pada **Cluster**).

* **Narasi (Voice-Over):**

  > "Hasil simulasinya sangat kontras. Pada grafik RMSE, **Systematic**, **Stratified**, dan **SRS** konsisten menghasilkan error di bawah **1%** bahkan sejak sampel 200 TPS. Sebaliknya, **Cluster Sampling** memiliki error paling lebar, rata-rata **2,42%**, karena TPS dalam satu kecamatan cenderung memiliki pola pilihan yang mirip. Pada *forest plot* dan *boxplot*, terlihat jelas bahwa interval kepercayaan **Systematic** dan **Stratified** paling sempit dan presisi mengelilingi nilai *Ground Truth*."

* **Cue Audio / SFX:**

  * `03:36`, `03:50`, `04:03` SFX *slide / whoosh* saat berganti grafik.

### Scene 7 (04:15 – 04:45) — Metode Terbaik & Alasannya

* **Visual (16:9):**

  * Tabel podium/ranking muncul:

    * **#1 Systematic Sampling:** RMSE rata-rata **0,49%** | Akurasi Pemenang **100%**

    * **#2 Stratified Random Sampling:** RMSE rata-rata **0,71%** | Coverage **96,6%** | Akurasi Pemenang **100%**

    * **#3 SRS:** RMSE **0,78%** | Coverage **94,6%** (paling dekat 95%)

    * **#4 Multistage:** RMSE **1,68%** | **#5 Cluster:** RMSE **2,42%**

  * Kartu kesimpulan menyorot **Systematic** & **Stratified** sebagai rekomendasi utama.

* **Narasi (Voice-Over):**

  > "Jadi, metode mana yang terbaik? Secara akurasi murni, **Systematic Sampling** pada frame yang terurut geografis menempati peringkat pertama dengan RMSE terendah **0,49%** dan akurasi pemenang **100%**. Namun, jika mempertimbangkan keterwakilan wilayah dan teori varians yang paling aman, **Stratified Random Sampling** dengan RMSE **0,71%** dan *coverage* **96,6%** adalah pilihan paling seimbang dan mudah dipertanggungjawabkan di lapangan."

* **Cue Audio / SFX:**

  * `04:18` SFX *success chime* saat podium #1 dan #2 disorot.

### Scene 8 (04:45 – 05:00) — Penutup

* **Visual (16:9):**

  * Karakter kotak suara melambai lagi; teks: *"Simulasi Quick Count Pilgub Gorontalo 2024 — Analisis Statistika Terapan, D4 Sains Data Terapan PENS"*.

* **Narasi (Voice-Over):**

  > "Singkatnya, desain sampling menentukan kualitas Quick Count. Dengan memilih metode yang tepat, sampel kecil pun mampu memotret suara ratusan ribu pemilih secara akurat. Terima kasih!"

* **Cue Audio / SFX:**

  * `04:55` BGM *fade out*, SFX *outro chime*.

## Panduan Prompt Siap Pakai untuk Claude (Langsung Membuat Video & Audio)

### Opsi A — Jika 1 Akun Langsung Membuat Video + Audio + SFX Sekaligus
Unggah `demo-sunshine-boy.jpg`, `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx`, dan 3 file grafik `.png`, lalu kirim prompt ini (bagi menjadi 2 pesan jika perlu: **Scene 1–4** dulu, lalu **Scene 5–8**):

> "Buatkan langsung video animasi explainer 2D rasio **16:9 landscape** durasi total **5 menit (300 detik)** dengan gaya karakter *flat-vector* seperti gambar terlampir (`demo-sunshine-boy.jpg`), palet biru `#00629B`, kuning `#FFC72C`, dan latar hangat. Gunakan data serta 3 grafik PNG asli yang saya lampirkan untuk menampilkan angka penelitian secara akurat. Sertakan sekaligus **audio narasi Bahasa Indonesia (voice-over)** sesuai naskah, **musik latar ringan**, dan **efek suara animasi (SFX: whoosh, pop, chime, tick)** sesuai cue waktu di bawah ini. Jangan buatkan skrip kode Python—langsung hasilkan video animasi lengkap beserta audionya. Berikut naskah dan visual per scene: [tempel Scene 1–4, lalu Scene 5–8]."

---

### Opsi B — Jika Dibagi ke 3 Akun Claude Free Plan (Hemat Limit)

#### Akun Claude 1 — Pembuat Video Animasi 2D (16:9)
Unggah `demo-sunshine-boy.jpg`, `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx`, dan 3 file grafik `.png`:
> "Buatkan langsung video animasi explainer 2D rasio **16:9 landscape** durasi **5 menit** mengikuti gaya karakter *flat-vector* pada gambar terlampir. Gunakan angka dan 3 grafik PNG asli dari lampiran untuk bagian hasil. Jangan berikan skrip kode Python—langsung buat animasi visualnya per scene sesuai deskripsi visual dan durasi ini: [tempel bagian **Visual** dan **Durasi** Scene 1–4, lalu lanjutkan Scene 5–8 di pesan berikutnya]."

#### Akun Claude 2 — Pembuat Audio Narasi (Voice-Over) & Efek Suara (SFX)
> "Buatkan langsung file audio narasi **voice-over Bahasa Indonesia** dengan intonasi jelas, ramah, dan tempo pas untuk durasi **5 menit**, lengkap dengan **efek suara animasi (pop, whoosh, chime, count-up)** serta **musik latar ringan (-18 dB)** sesuai timestamp dan cue berikut. Jangan berikan skrip kode—langsung hasilkan audionya: [tempel bagian **Narasi** dan **Cue Audio / SFX** Scene 1–8]."

#### Akun Claude 3 — Cadangan / Penggabungan & Finishing
> "Gabungkan video animasi 16:9 dari Scene 1–8 dengan audio voice-over Bahasa Indonesia, efek suara animasi, dan musik latar berikut agar sinkron tepat 5 menit (00:00–05:00), lalu rapikan transisi antar-scene dan ekspor menjadi satu video utuh siap tayang."
