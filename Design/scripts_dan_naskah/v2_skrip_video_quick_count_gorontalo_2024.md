# Skrip Video Animasi 2D (5 Menit, 16:9 Landscape)

**Judul:** Simulasi Quick Count Pilgub Gorontalo 2024: Membandingkan 5 Metode *Probability Sampling*

**Durasi Target:** 5 Menit (00:00 – 05:00) | **Rasio:** 16:9 (1920×1080)

**Gaya Visual:** Animasi 2D *flat-vector* bergaris tegas & warna hangat (biru PENS `#00629B`, kuning `#FFC72C`, krem/putih) dengan karakter maskot kotak suara/peneliti yang ekspresif.

**Penyusun:** Vierril Kevana Rizqullah (NRP 3325600069)

**Mata Kuliah:** Analisa Statistika Terapan — D4 Sains Data Terapan, PENS

**Dosen Pengampu:** Ronny Susetyoko, S.Si., M.Si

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

  * Karakter kotak suara melambai lagi; teks kredit akademik: *"Simulasi Quick Count Pilgub Gorontalo 2024 — Vierril Kevana Rizqullah (NRP 3325600069) | Analisa Statistika Terapan, D4 Sains Data Terapan PENS | Dosen Pengampu: Ronny Susetyoko, S.Si., M.Si"*.

* **Narasi (Voice-Over):**

  > "Singkatnya, desain sampling menentukan kualitas Quick Count. Dengan memilih metode yang tepat, sampel kecil pun mampu memotret suara ratusan ribu pemilih secara akurat. Terima kasih!"

* **Cue Audio / SFX:**

  * `04:55` BGM *fade out*, SFX *outro chime*.

## Panduan Prompt Siap Pakai untuk Claude (Langsung Membuat Video & Audio)

### Opsi A — Jika 1 Akun Langsung Membuat Video + Audio + SFX Sekaligus

Unggah `demo-sunshine-boy.jpg`, `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx`, dan 3 file grafik `.png`, lalu kirim prompt ini (bagi menjadi 2 pesan jika perlu: **Scene 1–4** dulu, lalu **Scene 5–8**):

> "Buatkan langsung video animasi explainer 2D rasio **16:9 landscape** durasi total **5 menit (300 detik)** dengan gaya karakter *flat-vector* seperti gambar terlampir (`demo-sunshine-boy.jpg`), palet biru `#00629B`, kuning `#FFC72C`, dan latar hangat. Gunakan data serta 3 grafik PNG asli yang saya lampirkan untuk menampilkan angka penelitian secara akurat. Sertakan sekaligus **audio narasi Bahasa Indonesia (voice-over)** sesuai naskah, **musik latar ringan**, dan **efek suara animasi (SFX: whoosh, pop, chime, tick)** sesuai cue waktu di bawah ini. Jangan buatkan skrip kode Python—langsung hasilkan video animasi lengkap beserta audionya. Berikut naskah dan visual per scene: \[tempel Scene 1–4, lalu Scene 5–8\]."

### Opsi B — Jika Dibagi ke 3 Akun Claude Free Plan (Hemat Limit)

#### Akun Claude 1 — Pembuat Video Animasi 2D (16:9)

Unggah `demo-sunshine-boy.jpg`, `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx`, dan 3 file grafik `.png`:

> "Buatkan langsung video animasi explainer 2D rasio **16:9 landscape** durasi **5 menit** mengikuti gaya karakter *flat-vector* pada gambar terlampir. Gunakan angka dan 3 grafik PNG asli dari lampiran untuk bagian hasil. Jangan berikan skrip kode Python—langsung buat animasi visualnya per scene sesuai deskripsi visual dan durasi ini: \[tempel bagian **Visual** dan **Durasi** Scene 1–4, lalu lanjutkan Scene 5–8 di pesan berikutnya\]."

#### Akun Claude 2 — Pembuat Audio Narasi (Voice-Over) & Efek Suara (SFX)

> "Buatkan langsung file audio narasi **voice-over Bahasa Indonesia** dengan intonasi jelas, ramah, dan tempo pas untuk durasi **5 menit**, lengkap dengan **efek suara animasi (pop, whoosh, chime, count-up)** serta **musik latar ringan (-18 dB)** sesuai timestamp dan cue berikut. Jangan berikan skrip kode—langsung hasilkan audionya:
>
> \$$ > tempel bagian **Narasi** dan **Cue Audio / SFX** Scene 1–8 > \$$
>
> ."

#### Akun Claude 3 — Cadangan / Penggabungan & Finishing

> "Gabungkan video animasi 16:9 dari Scene 1–8 dengan audio voice-over Bahasa Indonesia, efek suara animasi, dan musik latar berikut agar sinkron tepat 5 menit (00:00–05:00), lalu rapikan transisi antar-scene dan ekspor menjadi satu video utuh siap tayang."

## Prompt Gemini (Image-to-Video) untuk Setiap Scene (Cadangan Jika Akun Claude Limit)

Unggah masing-masing gambar sketch ke Gemini (atau Google Veo / Flow / tool Image-to-Video pilihan Anda), lalu tempel prompt berikut per scene agar gambar berubah menjadi klip animasi 16:9 yang siap digabung:

1. **Scene 1 (00:00–00:35):**

   > "Animate this 2D flat-vector illustration in 16:9 landscape: on the left, make the clock hands spin rapidly and paper ballot forms gently stack up over the Gorontalo map; on the right, make the cute boxy ballot-box mascot bounce happily and wave its hand while the yellow lightning bolt pulses and the 100% progress bar fills smoothly. Warm lighting, smooth 2D explainer motion."

2. **Scene 2 (00:35–01:10):**

   > "Animate this 2D flat-vector scene in 16:9: smoothly move the magnifying glass across the grid of ballot boxes, pull the glowing sample boxes along the dashed arrows into the 'Sampling + Estimator' machine, make the machine's gears spin and gauges wiggle, and animate the four vertical bar charts rising up with their confidence interval whiskers."

3. **Scene 3 (01:10–01:50):**

   > "Animate this 2D flat-vector infographic in 16:9: make the cute boxy mascot blink, smile, and point upward toward the four stat cards ('2.012 TPS', '6 Kab/Kota', '77 Kecamatan', '682.049 Suara Sah') as they pop in sequentially, followed by the four candidate cards sliding in smoothly from the right."

4. **Scene 4 (01:50–02:55):**

   > "Animate this 2D flat-vector five-panel diagram in 16:9: sequentially highlight each sampling panel from left to right (1 to 5), making the selected colored dots pop and glow, the interval arrows hop across panel 3, and the cute boxy mascot nod and gesture toward each active panel."

5. **Scene 5 (02:55–03:35):**

   > "Animate this 2D flat-vector simulation scene in 16:9: make the cute boxy mascot pull the lever on the '500x Monte Carlo' machine, spin the sample size dials, and pop out the four glowing metric badges ('RMSE', 'Bias', 'CI 95%', 'Winner %') one by one with subtle floating motion."

6. **Scene 6 (03:35–04:15):**

   > "Animate this 2D flat-vector presentation scene in 16:9: make the cute boxy mascot tap the screen with its pointer stick while the camera gently zooms toward the presentation board, animating the downward RMSE line, the forest plot whiskers, and the comparison boxplot appearing smoothly."

7. **Scene 7 (04:15–04:45):**

   > "Animate this 2D flat-vector podium scene in 16:9: make the cute boxy mascot jump with joy holding the small trophy while golden sparkles burst around '#1 Systematic (0.49%)' and '#2 Stratified (0.71%)' on the podium, and the '100% Akurasi Pemenang' card slides into place."

8. **Scene 8 (04:45–05:00):**

   > "Animate this 2D flat-vector closing scene in 16:9: make the cute boxy mascot wave goodbye warmly while the sun rays rotate gently in the background and the title banner along with the academic credit box (Vierril Kevana Rizqullah, NRP 3325600069, and Dosen Pengampu: Ronny Susetyoko, S.Si., M.Si) softly fades in with a calm, clean outro motion."

## Naskah Narasi Bersih & Subtitle (24 Segmen — Jalur A: Piper TTS + Subtitle)

Setiap segmen dipisahkan menjadi **Teks Audio (Piper TTS)** dengan ejaan yang mudah diucapkan suara komputer secara natural, dan **Teks Subtitle** yang tampil rapi di layar video:

### Scene 1 — Hook: Kenapa Ada Quick Count?

1. **Segmen 01**

   * **Audio (Piper TTS):** Setiap kali pemilu selesai, publik selalu menunggu satu pertanyaan besar, siapa yang menang?

   * **Subtitle:** Setiap kali pemilu selesai, publik selalu menunggu satu pertanyaan besar: siapa yang menang?

2. **Segmen 02**

   * **Audio (Piper TTS):** Masalahnya, rekapitulasi resmi berjenjang dari ribuan TPS membutuhkan waktu berhari-hari hingga berminggu-minggu.

   * **Subtitle:** Masalahnya, rekapitulasi resmi berjenjang dari ribuan TPS butuh waktu berhari-hari hingga berminggu-minggu.

3. **Segmen 03**

   * **Audio (Piper TTS):** Di sinilah Quick Count atau hitung cepat hadir, memberi gambaran hasil pemilu secara cepat dan ilmiah dalam hitungan jam, bukan untuk mendahului hasil resmi KPU.

   * **Subtitle:** Quick Count hadir memberi gambaran hasil pemilu secara cepat dan ilmiah dalam hitungan jam, tanpa mendahului hasil resmi KPU.

### Scene 2 — Apa Itu Quick Count?

4. **Segmen 04**

   * **Audio (Piper TTS):** Quick Count bukan survei opini dan bukan exit poll yang menanyai pemilih di luar bilik suara.

   * **Subtitle:** Quick Count bukan survei opini dan bukan exit poll yang menanyai pemilih di luar bilik.

5. **Segmen 05**

   * **Audio (Piper TTS):** Quick Count mengambil sampel TPS resmi yang sudah dihitung panitia, lalu memakai metode probability sampling untuk mengestimasi proporsi suara tingkat provinsi.

   * **Subtitle:** Quick Count mengambil sampel TPS resmi dengan metode probability sampling untuk mengestimasi proporsi suara provinsi.

6. **Segmen 06**

   * **Audio (Piper TTS):** Artinya, setiap TPS memiliki peluang terpilih yang terukur, sehingga akurasi dan margin of error-nya bisa dihitung secara matematis.

   * **Subtitle:** Setiap TPS punya peluang terpilih yang terukur, sehingga akurasi dan Margin of Error dapat dihitung secara matematis.

### Scene 3 — Data & Populasi Penelitian

7. **Segmen 07**

   * **Audio (Piper TTS):** Dalam proyek ini, kami membangun simulasi Quick Count menggunakan data riil Pemilihan Gubernur Gorontalo tahun dua ribu dua puluh empat.

   * **Subtitle:** Dalam proyek ini, kami membangun simulasi Quick Count menggunakan data riil Pilgub Gorontalo 2024.

8. **Segmen 08**

   * **Audio (Piper TTS):** Setelah audit kualitas data, sampling frame final mencakup dua ribu dua belas TPS di enam kabupaten dan kota serta tujuh puluh tujuh kecamatan, dengan total enam ratus delapan puluh dua ribu empat puluh sembilan suara sah.

   * **Subtitle:** Sampling frame final mencakup 2.012 TPS di 6 kab/kota dan 77 kecamatan, dengan 682.049 suara sah.

9. **Segmen 09**

   * **Audio (Piper TTS):** Data resmi ini menjadi Ground Truth, bukan untuk memilih sampel, melainkan sebagai tolok ukur untuk menguji akurasi metode sampling kita.

   * **Subtitle:** Data resmi ini menjadi Ground Truth sebagai tolok ukur pasca-estimasi untuk menguji akurasi tiap metode.

### Scene 4 — Perbandingan 5 Metode Probability Sampling

10. **Segmen 10**

    * **Audio (Piper TTS):** Pertanyaan utamanya, dari lima metode probability sampling, mana yang paling unggul?

    * **Subtitle:** Pertanyaan utamanya: dari lima metode probability sampling, mana yang paling unggul?

11. **Segmen 11**

    * **Audio (Piper TTS):** Pertama, Simple Random Sampling, mengambil sampel acak langsung dari seluruh provinsi; adil, tetapi lokasinya bisa terpencar.

    * **Subtitle:** 1) SRS: mengambil sampel TPS acak langsung dari seluruh provinsi; adil, tapi lokasinya terpencar.

12. **Segmen 12**

    * **Audio (Piper TTS):** Kedua, Stratified Random Sampling, membagi populasi ke enam kabupaten dan kota terlebih dahulu agar setiap daerah terwakili secara proporsional.

    * **Subtitle:** 2) Stratified: membagi populasi ke 6 kab/kota agar setiap daerah terwakili secara proporsional.

13. **Segmen 13**

    * **Audio (Piper TTS):** Ketiga, Systematic Sampling, mengurutkan TPS secara geografis, memilih titik awal acak, lalu mengambil setiap interval ke-k sehingga sebarannya merata.

    * **Subtitle:** 3) Systematic: mengurutkan TPS secara geografis dan mengambil setiap interval ke-k agar merata.

14. **Segmen 14**

    * **Audio (Piper TTS):** Keempat, Cluster Sampling, memilih beberapa kecamatan saja lalu menghitung seluruh TPS di dalamnya; hemat logistik, namun berisiko error lebih besar.

    * **Subtitle:** 4) Cluster: memilih beberapa kecamatan lalu menghitung seluruh TPS di dalamnya; hemat logistik, tapi varians lebih besar.

15. **Segmen 15**

    * **Audio (Piper TTS):** Kelima, Multistage Sampling, memilih kecamatan di tahap pertama, lalu mengambil separuh TPS saja di tahap kedua.

    * **Subtitle:** 5) Multistage: memilih kecamatan di tahap pertama, lalu mengambil 50% TPS di tahap kedua.

### Scene 5 — Desain Simulasi Monte Carlo

16. **Segmen 16**

    * **Audio (Piper TTS):** Agar adil, kelima metode diuji pada populasi yang sama dengan empat ukuran sampel, seratus, dua ratus, tiga ratus, dan empat ratus TPS.

    * **Subtitle:** Kelima metode diuji pada populasi yang sama dengan ukuran sampel n = 100, 200, 300, dan 400 TPS.

17. **Segmen 17**

    * **Audio (Piper TTS):** Masing-masing diulang lima ratus kali simulasi Monte Carlo memakai estimator rasio berbobot dan koreksi populasi terbatas.

    * **Subtitle:** Setiap skenario diulang 500 kali simulasi Monte Carlo dengan estimator rasio berbobot dan FPC.

18. **Segmen 18**

    * **Audio (Piper TTS):** Setiap metode dinilai dari error rata-rata atau R-M-S-E, bias, cakupan Confidence Interval sembilan puluh lima persen, dan ketepatan memprediksi pemenang.

    * **Subtitle:** Kinerja dinilai dari RMSE, Bias, CI 95% Coverage, Margin of Error, dan akurasi prediksi pemenang.

### Scene 6 — Hasil Perbandingan (3 Grafik Asli)

19. **Segmen 19**

    * **Audio (Piper TTS):** Hasil simulasinya sangat kontras. Pada grafik R-M-S-E, Systematic, Stratified, dan S-R-S konsisten menghasilkan error di bawah satu persen sejak sampel dua ratus TPS.

    * **Subtitle:** Pada grafik RMSE, Systematic, Stratified, dan SRS konsisten mencatat error di bawah 1% sejak n = 200 TPS.

20. **Segmen 20**

    * **Audio (Piper TTS):** Sebaliknya, Cluster Sampling memiliki error rata-rata dua koma empat dua persen karena TPS dalam satu kecamatan cenderung memiliki pola pilihan yang mirip.

    * **Subtitle:** Sebaliknya, Cluster Sampling mencatat RMSE rata-rata 2,42% akibat korelasi intra-cluster antar-TPS sekecamatan.

21. **Segmen 21**

    * **Audio (Piper TTS):** Pada forest plot dan boxplot, interval kepercayaan Systematic dan Stratified tampak paling sempit dan presisi mengelilingi nilai Ground Truth.

    * **Subtitle:** Pada forest plot dan boxplot, interval kepercayaan Systematic dan Stratified paling sempit mengelilingi Ground Truth.

### Scene 7 — Metode Terbaik & Alasannya

22. **Segmen 22**

    * **Audio (Piper TTS):** Secara akurasi murni, Systematic Sampling menempati peringkat pertama dengan R-M-S-E terendah nol koma empat sembilan persen dan akurasi pemenang seratus persen.

    * **Subtitle:** Peringkat #1 akurasi murni: Systematic Sampling (RMSE rata-rata 0,49%, akurasi pemenang 100%).

23. **Segmen 23**

    * **Audio (Piper TTS):** Namun, untuk keterwakilan wilayah dan teori varians yang paling aman, Stratified Random Sampling dengan R-M-S-E nol koma tujuh satu persen dan coverage sembilan puluh enam koma enam persen adalah pilihan paling seimbang.

    * **Subtitle:** Pilihan paling seimbang: Stratified Random Sampling (RMSE 0,71%, CI Coverage 96,6%, akurasi pemenang 100%).

### Scene 8 — Penutup & Kredit Akademik

24. **Segmen 24**

    * **Audio (Piper TTS):** Singkatnya, desain sampling menentukan kualitas Quick Count. Proyek ini disusun oleh Vierril Kevana Rizqullah, NRP tiga tiga dua lima enam nol nol nol enam sembilan, mata kuliah Analisa Statistika Terapan, D4 Sains Data Terapan PENS, dosen pengampu Bapak Ronny Susetyoko. Terima kasih.

    * **Subtitle:** Disusun oleh Vierril Kevana Rizqullah (NRP 3325600069) | Analisa Statistika Terapan, D4 Sains Data Terapan PENS | Dosen Pengampu: Ronny Susetyoko, S.Si., M.Si.

## Prompt Siap Pakai untuk Akun Claude Baru — Jalur A (Mandiri dari Nol: Video 16:9 + Piper TTS + Subtitle)

Karena ini dijalankan di **akun Claude baru** (belum punya riwayat chat sebelumnya), **lampirkan file-file berikut sekaligus**:
1. `id_ID-news_tts-medium.onnx` dan `id_ID-news_tts-medium.onnx.json` (model suara Piper TTS)
2. `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx` (data angka resmi penelitian)
3. `grafik_1_rmse_vs_sample_size.png`, `grafik_2_forest_plot_estimasi_ci.png`, dan `grafik_3_boxplot_error_simulasi.png` (3 grafik asli penelitian)
4. `demo-sunshine-boy.jpg` (atau 8 gambar sketch Scene 1–8 sebagai acuan visual)

Lalu kirim prompt **mandiri** ini (kalau pesan terlalu panjang untuk Free Plan, kirim **Scene 1–4** dulu pada pesan pertama, lalu **Scene 5–8** pada pesan kedua):

> "Saya ingin Anda membuatkan langsung **1 file video animasi explainer 2D utuh** (format `.mp4`, rasio **16:9 landscape 1920x1080**, total sekitar 5 menit) tentang proyek kuliah saya: **Simulasi Quick Count Pilgub Gorontalo 2024: Perbandingan Lima Metode Probability Sampling** (disusun oleh **Vierril Kevana Rizqullah, NRP 3325600069**, mata kuliah **Analisa Statistika Terapan, D4 Sains Data Terapan PENS**, dosen pengampu **Ronny Susetyoko, S.Si., M.Si**).
>
> Ketentuan produksi lengkap:
> 1. **Gaya Visual:** Animasi 2D *flat-vector* hangat dan bersih mengikuti gaya karakter pada gambar referensi (`demo-sunshine-boy.jpg` / gambar sketch terlampir), dengan palet biru PENS (`#00629B`), kuning (`#FFC72C`), dan latar krem terang. Tampilkan 3 grafik `.png` asli saya di Scene 6 dan pastikan seluruh angka mengikuti `Hasil_Simulasi_Quick_Count_Gorontalo_2024.xlsx` (2.012 TPS, 6 Kab/Kota, 77 Kecamatan, 682.049 suara sah; RMSE Systematic 0,49%, Stratified 0,71%, SRS 0,78%, Multistage 1,68%, Cluster 2,42%).
> 2. **Audio Narasi (Piper TTS):** Gunakan library **Piper TTS** dengan kedua file model yang saya lampirkan (`id_ID-news_tts-medium.onnx` dan `id_ID-news_tts-medium.onnx.json`) untuk menghasilkan suara narasi Bahasa Indonesia dari teks **Audio (Piper TTS)** pada 24 segmen di bawah.
> 3. **Subtitle Bahasa Indonesia:** Tambahkan **subtitle burn-in** di bagian bawah layar (teks putih bersih di atas kotak gelap semi-transparan) menggunakan teks **Subtitle** pada 24 segmen di bawah, sinkron tepat dengan durasi audio tiap segmen.
> 4. **Musik & SFX:** Tambahkan musik latar ringan (-18 dB) serta efek suara animasi (*whoosh, pop, chime, tick*) sesuai transisi antar-scene.
> 5. **Kredit Penutup (Scene 8):** Tampilkan nama **Vierril Kevana Rizqullah (NRP 3325600069)**, **Analisa Statistika Terapan — D4 Sains Data Terapan PENS**, dan **Dosen Pengampu: Ronny Susetyoko, S.Si., M.Si**.
>
> Berikut detail visual 8 scene serta 24 segmen **Audio (Piper TTS)** dan **Subtitle**-nya: [tempel bagian **Detail Naskah, Visual, dan Cue Audio per Scene** dan **Naskah Narasi Bersih & Subtitle (24 Segmen)**]."
