# PELITA · Penerapan Teorema Pythagoras

Media pembelajaran berbasis web untuk **membangun literasi matematis** siswa SMP pada materi teorema Pythagoras. Berisi materi belajar 3 sesi, kalkulator dengan langkah penyelesaian, dan latihan soal kontekstual.

Dibuat untuk memenuhi **Project UAS** mata kuliah **Algoritma Pemrograman**.

| | |
| --- | --- |
| Nama | Azkiah Safira |
| NIM | 2225250013 |
| Kelas | 3F |
| Dosen Pengampu | Dr. Aan Hendrayana, S.Si., M.Pd. |

<p align="center">
  <a href="https://pelita-azkiah-safira-pythagoras.vercel.app/"><strong>🚀 Buka aplikasinya di sini</strong></a><br>
  <sub>https://pelita-azkiah-safira-pythagoras.vercel.app/</sub>
</p>

<p align="center">
  <a href="https://pelita-azkiah-safira-pythagoras.vercel.app/">
    <img src="docs/tampilan-laptop.png" alt="Tampilan PELITA di laptop: judul PELITA berwarna dengan kepanjangan dan artinya, bendera warna-warni, pelangi berujung awan berwajah, Kuadra si penguin, Lila, Hipo, dan Akar di panggung awan, Siku, Raka berhoodie dino, Nisa berhoodie kucing, papan Ayo belajar bareng, dan latar 3D sahabat kawaii biru muda-pink muda" width="640">
    &nbsp;
    <img src="docs/tampilan-hp.png" alt="Tampilan PELITA di HP: judul PELITA, tombol Install aplikasi, para sahabat di panggung awan melayang di atas pelangi, Siku, Raka, Nisa, tombol Tanya Siku, dan menu bawah" width="190">
  </a>
</p>

> Halaman repository ini hanya berisi kode. Warna, animasi, dan karakter aplikasinya terlihat di link di atas (dipasang di Vercel).

## Dokumen Perancangan (revisi dosen)

Dokumen perancangan versi 2, disusun dari hasil wawancara kebutuhan siswa (tahap *Analysis* ADDIE):

| Dokumen | Isi |
| --- | --- |
| [prd.md](prd.md) | Kebutuhan produk: tujuan literasi matematis, temuan wawancara → fitur, MVP |
| [architecture.md](architecture.md) | Arsitektur: React + three.js (JavaScript), FastAPI (Python) di Vercel, Supabase |
| [design.md](design.md) | Desain antarmuka Android, Mode Fokus, warna bermakna, petunjuk bertingkat, 3D |
| [api.md](api.md) | Rancangan API backend: masuk dengan kode siswa, hasil, aktivitas, rekap peneliti |
| [task.md](task.md) | Daftar tugas per tahap ADDIE + wawancara kebutuhan Android |
| [agents.md](agents.md) | Aturan untuk AI agent/asisten koding di proyek ini |
| [konten.md](konten.md) | Spesifikasi isi: bab & subbab, tujuan, indikator literasi matematis, aturan menulis soal |
| [testing.md](testing.md) | Rencana pengujian: otomatis, fungsional, perangkat Android, validasi ahli, uji coba |
| [deploy.md](deploy.md) | Pemasangan & pemeliharaan: Vercel (aplikasi & backend), Supabase, checklist sebelum penelitian, cadangan data |
| [privasi.md](privasi.md) | Etika penelitian & perlindungan data siswa (persetujuan, kode siswa, penyimpanan) |
| [panduan.md](panduan.md) | Panduan penggunaan untuk siswa dan peneliti/guru, plus solusi masalah umum |
| [changelog.md](changelog.md) | Riwayat perubahan aplikasi per versi |
| [Materi ajar (PDF)](docs/materi/Materi-Teorema-Pythagoras.pdf) | Bab Teorema Pythagoras, subbab *Penerapan Teorema Pythagoras dalam Menyelesaikan Masalah* (11 halaman), disusun dari temuan wawancara (dibuat dengan `python scripts/buat_materi.py`) |

## Install sebagai Aplikasi (Android, Windows, iPhone)

Aplikasi ini adalah **PWA (Progressive Web App)**: bisa dipasang seperti aplikasi biasa (punya ikon sendiri) dan **tetap bisa dibuka tanpa internet** setelah dibuka sekali.

| Perangkat | Cara install |
| --------- | ------------ |
| **Android** (Chrome) | Buka link aplikasi → ketuk tombol **📲 Install aplikasi** di header, atau menu ⋮ → **Instal aplikasi / Tambahkan ke layar utama** |
| **Windows / Laptop** (Chrome atau Edge) | Buka link aplikasi → klik **📲 Install aplikasi**, atau ikon install di ujung kanan kolom alamat |
| **iPhone / iPad** (Safari) | Buka link aplikasi → ketuk **Bagikan** (kotak dengan panah ke atas) → **Tambah ke Layar Utama** |

Saat offline, materi, kalkulator, latihan, dan tes tetap bisa dipakai. Hasil tes disimpan di perangkat dan **dikirim otomatis ke Supabase** begitu internet kembali.

## Teorema Pythagoras

Pada segitiga siku-siku, kuadrat sisi miring sama dengan jumlah kuadrat kedua sisi siku-sikunya:

```
c² = a² + b²
```

| Simbol | Keterangan |
| ------ | ---------- |
| `a` | alas (sisi siku-siku mendatar) |
| `b` | tinggi (sisi siku-siku tegak) |
| `c` | sisi miring (hipotenusa), selalu sisi terpanjang |

Dari rumus tersebut diperoleh tiga bentuk:

| Yang dicari | Rumus |
| ----------- | ----- |
| Sisi miring | `c = √(a² + b²)` |
| Alas | `a = √(c² − b²)` |
| Tinggi | `b = √(c² − a²)` |

## Fitur

- **Model pembelajaran RMT (Rigorous Mathematical Thinking, Kinard & Kozulin 2008)** sesuai arahan dosen:
  - Setiap langkah Belajar ditandai **Fase I Pengembangan Kognitif → Fase II Konten sebagai Proses → Fase III Latihan Konstruksi
    Konseptual** (enam langkah RMT) beserta **fungsi kognitif** yang dilatih; jalur tiga fase tampil di atas setiap langkah.
  - Setiap sesi dibuka dengan **tugas kognitif Fase I** (mengamati & membandingkan; soal "kapten kapal" untuk mendefinisikan masalah)
    dan dimediasi kriteria MLE: **tujuan** (intensionalitas), **mengapa penting** (makna), **dipakai di mana lagi** (transendensi).
  - Tanya Siku memandu fungsi kognitif **Amati → Hubungkan → Pakai alat → Jelaskan** dan **selalu berfungsi**: beberapa AI gratis
    berurutan, lalu **Siku Mandiri** (tanpa AI) bila kuota habis atau server AI mati ([rincian](docs/chatbot-tanya-siku.md)).
- **Pembelajaran tanpa aplikasi** ([docs/pembelajaran-tanpa-aplikasi](docs/pembelajaran-tanpa-aplikasi)): Modul Ajar RMT untuk guru,
  LKPD Sesi 1 & 2 (Pertemuan 1) dan Sesi 3 (Pertemuan 2) yang isinya sama dengan menu Belajar, kunci jawaban, serta
  [lembar latihan cetak](docs/latihan-cetak) untuk Pertemuan 2.
- **Video pembelajaran** (± 9,5 menit, 24 adegan: seluruh langkah Sesi 1–3 + cara memakai fitur aplikasi, narasi suara Indonesia & subtitle) dibuat dengan [`scripts/video/buat_video.py`](scripts/video/buat_video.py).
- **Belajar 3 sesi**: materi bertahap yang harus diikuti berurutan.
  - Urutan & contoh sama dengan [materi PDF](docs/materi/Materi-Teorema-Pythagoras.pdf).
  - Sesi 1 (PDF Bagian 1–2): kuadrat, akar kuadrat, tabel kuadrat, segitiga siku-siku, dan sisi miring pada segitiga yang diputar.
  - Sesi 2 (PDF Bagian 3): pola luas 9 + 16 = 25, teorema Pythagoras, dan memilih rumus (tambah/kurang).
  - Sesi 3 (PDF Bagian 4–5): Strategi 5 Langkah, panjang tangga, tinggi layang-layang, jarak terpendek, diagonal layar, tripel Pythagoras, refleksi.
  - Tombol **🔊 Bacakan** membacakan judul, penjelasan, rumus (simbol dibaca sebagai kata, misalnya “c kuadrat sama dengan…”), dan pertanyaan; bagian yang sedang dibacakan disorot seperti stabilo. Soal di Latihan juga bisa dibacakan. Memakai suara bawaan perangkat (Web Speech API), gratis.
  - Setiap langkah punya cek pemahaman: petunjuk muncul jika salah, dan jawaban dibuka setelah 2 kali salah agar siswa tidak buntu. Progres sesi tersimpan di perangkat.
- **Fitur dari temuan wawancara** (lihat [prd.md](prd.md) §5):
  - **Cek prasyarat** (kartu "Pemanasan" di menu Belajar): 4 soal kuadrat & akar kuadrat sebelum Sesi 1; bila benar < 3, siswa diarahkan ke bagian kuadrat & akar di Sesi 1 (IL3).
  - **Diketahui & Ditanya** (Latihan langkah 1): siswa mengetuk angka di soal cerita, menentukan sisi siku-siku/sisi miring, dan apa yang ditanya; ringkasannya tetap tampil saat menghitung (EL1).
  - **Tunjuk sisi miring** (langkah 2): segitiga digambar dalam posisi diputar/dicerminkan; siswa mengetuk sisi di depan tanda sudut siku-siku (IL1).
  - **Petunjuk bertingkat 5 tahap** (cari segitiga siku-siku → sisi miring → rumus → hitung → cek) yang **memudar**: setelah 3 soal benar tanpa bantuan, langkah 1–2 disembunyikan dan petunjuk tinggal 3 tahap; muncul lagi bila siswa salah (GL3).
  - **Cek kewajaran**: jawaban yang mustahil (mis. sisi miring lebih pendek) tidak langsung dinilai; siswa diajak memeriksa dulu (GL2).
  - **Refleksi "Mengapa…?"** setiap soal ke-3, dengan alasan tertulis opsional (GL4).
- **Tes penelitian** (menu Tes):
  - **Pre-test dan post-test di setiap pertemuan** (awal & akhir Pertemuan 1, awal & akhir Pertemuan 2): tes Mathematical Literacy 2 soal uraian per tes, tanpa umpan balik benar/salah agar tes tidak ikut mengajari.
  - **Kuesioner Harian Cognitive Load** (lembar dari dosen; rujukan Paas 1992, Paas dkk. 2003, Sweller dkk. 1998, Leppink dkk. 2013, Klepsch dkk. 2017): 10 butir usaha mental skala **1–9** (1 = sangat rendah, 5 = sedang, 9 = amat sangat tinggi), diisi di **akhir Pertemuan 1 dan akhir Pertemuan 2**. Butir 1–3 extraneous, 4–6 intrinsic, 7–10 germane load; tampil sebagai tombol angka 1–9 per butir.
  - Identitas memakai **kode siswa** (mis. 8A-01), bukan nama. Durasi pengerjaan dan nilai dicatat. Menu lain disembunyikan selama tes.
  - Hasil disimpan di perangkat lalu dikirim ke database **Supabase**. Jika internet putus, hasil tetap aman di perangkat dan dikirim ulang otomatis. Hasil juga bisa diunduh sebagai CSV.
- **Kalkulator tiga mode**: mencari sisi miring, alas, atau tinggi.
- **Langkah penyelesaian**: perhitungan ditampilkan baris per baris, dari rumus sampai hasil akhir.
- **Gambar segitiga**: ukuran segitiga menyesuaikan input, dan sisi yang dicari diberi warna.
- **Deteksi tripel Pythagoras**: memberi tahu jika ketiga sisi bilangan bulat, misalnya (3, 4, 5).
- **Validasi input**: menolak angka kosong, nol, negatif, atau sisi miring yang tidak lebih panjang dari sisi lain.
- **Contoh soal sehari-hari** (Kalkulator, sama dengan Contoh 1–3 materi PDF): panjang tangga, tinggi layang-layang, jarak terpendek, dan diagonal layar.
- **Latihan Soal = Pertemuan 2 (setelah Sesi 3)**: berjenjang seperti Latihan Berjenjang materi PDF: soal 1–3 angka langsung, soal 4–6 dengan gambar yang diputar, soal 7 dst. soal cerita (tangga, layang-layang, jarak berjalan, perahu, diagonal layar, kawat tiang bendera, diagonal taman); angka dibuat acak dari tripel Pythagoras yang tidak dipakai di pre/post-test, jawaban diperiksa otomatis, ada skor, target minimal 5 soal dengan progress bar, dan pembahasan langkah demi langkah ditampilkan setelah menjawab. Setiap soal yang dijawab dicatat ke database (benar/salah/lihat jawaban, lama waktu, pemakaian Bacakan).
- **Header "PELITA" (panggung pesta)**: judul PELITA (PEnerapan · Learning · pItagoras · Teorema · Azkiah Safira) beserta
  artinya, bendera warna-warni, pelangi pastel yang ujungnya awan berwajah, empat sahabat kawaii orisinal di panggung awan
  (**Kuadra** si penguin a², **Lila** si domba b², **Hipo** si beruang c², **Akar** si kucing √), maskot **Siku**,
  **Raka** berhoodie dino dan **Nisa** berhoodie kucing berkerudung, serta papan "Ayo belajar bareng!". Di HP header dibuat
  ringkas dan menu menjadi bilah bawah seperti aplikasi HP.
- **Karakter interaktif**: klik Siku, Raka, Nisa, atau keempat sahabat untuk mendengar kalimat tentang materi; balon kata
  bergantian dan tidak saling menutupi. Hewan kecil (anak ayam, kucing, anjing, katak, panda, beruang, bebek) bisa dielus.
- **Latar 3D "Dunia Sahabat Kawaii" di semua menu** (three.js, biru muda + pink muda): sahabat kawaii, balon yang bisa
  dipecahkan, awan berwajah, matahari tersenyum, pelangi, hati dan bintang; ikut bergerak saat pindah menu. Kartu isi dibuat
  bening seperti kaca agar latar terlihat, sedangkan area kerja (langkah hitung, gambar segitiga, soal) lebih padat agar mudah
  dibaca. Hemat: three.js diunduh setelah halaman tampil, berhenti saat tab tidak dilihat, saat **Animasi: mati**, dan saat tes.
- **Layar perayaan penuh saat jawaban benar** (menu Belajar dan Latihan): tulisan besar acak seperti “HEBAT!” atau “LUAR BIASA!”, hujan konfeti satu layar, tangan bertepuk 👏, Siku menari, dan suara “ta-da” + tepuk tangan yang dibuat langsung dengan Web Audio (tanpa file suara). Tampil ±2 detik lalu hilang sendiri (atau klik untuk langsung lanjut) agar siswa cepat kembali ke penjelasan. Suara bisa dimatikan lewat tombol “👏 Suara tepuk tangan” di bagian bawah halaman. Tidak pernah muncul di menu Tes.
- **Animasi penyemangat**: konfeti saat jawaban benar, layar perayaan saat satu sesi selesai (pelangi dan Siku bertopi wisuda yang menari), Siku mini yang berjalan di progress bar, umpan balik salah yang bergoyang pelan, combo 🔥 saat benar berturut-turut di Latihan Soal, segitiga kalkulator yang tergambar garis demi garis, dan transisi halaman.
- **Tombol "Animasi: nyala/mati"** di bagian bawah halaman, misalnya untuk siswa yang mudah terganggu. Semua animasi juga berhenti selama tes.
- **Maskot "Siku"**: karakter segitiga siku-siku beranimasi (melayang, berkedip, melambai) dengan balon kata di header, serta bereaksi senang/berpikir saat siswa menjawab. Animasi berhenti saat tes dan mengikuti pengaturan *kurangi gerakan* perangkat.
- **Latar halaman beranimasi**: gumpalan warna biru–pink yang bergerak lembut, gelembung sabun yang melayang lalu pecah, bentuk kecil (segitiga, hati, bintang, lingkaran, plus) yang melayang naik, dan bintang berkelip di area kosong halaman.
- **Efek lucu lainnya**: hati & bintang meletup di setiap klik/sentuhan, jejak kilau di belakang kursor (laptop), mata Siku dan Raka yang melirik mengikuti kursor, Siku yang tertidur (Zzz) bila halaman lama tidak disentuh, dan tombol sesi berikutnya yang berdenyut.
- Tema biru muda + pink muda dengan font Bubblegum Sans & Itim, responsif (laptop dan HP), dan selalu tampil terang.

## Rancangan Berdasarkan Teori Beban Kognitif

Materi di [src/materi.js](src/materi.js) dirancang mengikuti *Cognitive Load Theory* (Activation/Balance Model):

| Beban | Strategi | Penerapan di aplikasi |
| ----- | -------- | --------------------- |
| Intrinsic load | Dikelola | Materi dipecah jadi langkah kecil (satu konsep per layar); prasyarat kuadrat dan akar diajarkan dulu di Sesi 1; sesi berikutnya terkunci sampai sesi sebelumnya selesai. |
| Extraneous load | Ditekan | Satu layar hanya berisi teks singkat, satu gambar, dan satu pertanyaan; tanpa animasi atau hiasan; di HP gambar ditaruh di atas teks agar tidak perlu scroll bolak-balik (*split-attention*); tombol **Bacakan** menyajikan penjelasan secara lisan sementara mata fokus pada gambar (*prinsip modalitas*). |
| Germane load | Dioptimalkan | Contoh lengkap (*worked example*) diikuti contoh setengah jadi (*faded example*); cek pemahaman dengan umpan balik dan petunjuk di setiap langkah; Strategi 5 Langkah untuk soal cerita; refleksi di akhir. |

## Alur Penelitian

Penelitian berlangsung **2 pertemuan**. **Setiap pertemuan** memiliki **pre-test** di awal, kegiatan belajar dengan
pendekatan RMT, **Kuesioner Cognitive Load** di akhir kegiatan belajar, lalu **post-test**:

| Pertemuan | Urutan kegiatan | Menu di aplikasi |
| --------- | --------------- | ---------------- |
| 1 | **Pre-test P1** → cek prasyarat → Sesi 1 → Sesi 2 → **Kuesioner P1** → **Post-test P1** | Tes → Pre-test Pertemuan 1, Belajar → cek prasyarat, Sesi 1, Sesi 2, Tes → Kuesioner Pertemuan 1, Tes → Post-test Pertemuan 1 |
| 2 | **Pre-test P2** → Sesi 3 → Latihan Soal (min. 5 soal) → **Kuesioner P2** → **Post-test P2** | Tes → Pre-test Pertemuan 2, Belajar → Sesi 3, Latihan Soal, Tes → Kuesioner Pertemuan 2, Tes → Post-test Pertemuan 2 |

**Urutan ini dikunci di aplikasi** ([src/alur.js](src/alur.js)) agar data valid: Belajar baru terbuka setelah Pre-test P1;
sesi harus berurutan; Kuesioner P1 terbuka setelah Sesi 1 & 2; Post-test P1 setelah Kuesioner P1; Pre-test P2 setelah
Post-test P1; **Sesi 3 baru terbuka setelah Pre-test P2**; Latihan Soal setelah Sesi 3; Kuesioner P2 setelah Latihan minimal
5 soal; Post-test P2 setelah Kuesioner P2. Setiap instrumen **hanya sekali** per kode siswa (backend juga menolak percobaan
kedua). Kode kelompok `Uji coba peneliti` (mis. `8Z-99`, untuk demo ke dosen) tidak dikunci dan tidak ikut dianalisis.

**Desain uji coba (arahan dosen):** 2 siswa, 2 pertemuan. **Siswa 1** belajar matematika dengan **pendekatan RMT tanpa
aplikasi** (mahasiswa mengajar dengan lembar cetak). **Siswa 2** belajar dengan **pendekatan RMT dan bantuan aplikasi PELITA**.
Keduanya mengerjakan pre-test & post-test Mathematical Literacy dan Kuesioner Cognitive Load di **setiap pertemuan**. Isi kedua
jalur **sama** (soal tes, butir kuesioner, materi, langkah RMT); yang berbeda hanya medianya.

| Kegiatan | Siswa 2: RMT + aplikasi | Siswa 1: RMT tanpa aplikasi (PDF dicetak) |
| --- | --- | --- |
| Pre-test P1 | menu Tes → Pre-test Pertemuan 1 | [1-Pre-test-Pertemuan-1.pdf](docs/instrumen-cetak-literasi/1-Pre-test-Pertemuan-1.pdf) |
| Cek prasyarat, Sesi 1–2 | menu Belajar | [LKPD Sesi 1 & 2](docs/pembelajaran-tanpa-aplikasi) (cek prasyarat ada di LKPD Sesi 1) |
| Kuesioner P1 | menu Tes → Kuesioner Pertemuan 1 | [3-Kuesioner-Cognitive-Load-Pertemuan-1.pdf](docs/instrumen-cetak/3-Kuesioner-Cognitive-Load-Pertemuan-1.pdf) |
| Post-test P1 | menu Tes → Post-test Pertemuan 1 | [2-Post-test-Pertemuan-1.pdf](docs/instrumen-cetak-literasi/2-Post-test-Pertemuan-1.pdf) |
| Pre-test P2 | menu Tes → Pre-test Pertemuan 2 | [3-Pre-test-Pertemuan-2.pdf](docs/instrumen-cetak-literasi/3-Pre-test-Pertemuan-2.pdf) |
| Sesi 3 | menu Belajar | [LKPD Sesi 3](docs/pembelajaran-tanpa-aplikasi/3-LKPD-Sesi-3-Pertemuan-2.pdf) |
| Latihan Soal | menu Latihan Soal (min. 5 soal) | [lembar latihan](docs/latihan-cetak/1-Lembar-Latihan-Pertemuan-2.pdf) (min. 5 soal) |
| Kuesioner P2 | menu Tes → Kuesioner Pertemuan 2 | [4-Kuesioner-Cognitive-Load-Pertemuan-2.pdf](docs/instrumen-cetak/4-Kuesioner-Cognitive-Load-Pertemuan-2.pdf) |
| Post-test P2 | menu Tes → Post-test Pertemuan 2 | [4-Post-test-Pertemuan-2.pdf](docs/instrumen-cetak-literasi/4-Post-test-Pertemuan-2.pdf) |

Mahasiswa memakai [Modul Ajar RMT](docs/pembelajaran-tanpa-aplikasi/0-Modul-Ajar-RMT-Teorema-Pythagoras.pdf) untuk kedua
siswa, serta [kunci LKPD](docs/pembelajaran-tanpa-aplikasi/4-Kunci-Jawaban-LKPD.pdf),
[kunci latihan](docs/latihan-cetak/2-Kunci-Latihan-Pertemuan-2.pdf), dan
[rubrik tes](docs/instrumen-cetak-literasi/5-Rubrik-Penilaian-Mathematical-Literacy.pdf). Materi ringkas:
[docs/materi](docs/materi/Materi-Teorema-Pythagoras.pdf). Semua PDF dibuat otomatis dari isi aplikasi
(`python scripts/buat_modul_rmt.py`, `python scripts/buat_tes_literasi.py`, `node scripts/buat-lembar-tes.mjs`,
`python scripts/buat_lembar_latihan.py`), lalu disusun per pertemuan dengan `python scripts/buat_paket_cetak.py`.

Sebelum uji ke siswa (tahap Development ADDIE), aplikasi divalidasi ahli memakai **lembar validasi ahli materi dan ahli media**
([docs/validasi](docs/validasi), dibuat dengan `node scripts/buat-lembar-validasi.mjs`).

### Instrumen

- **Pre-test & post-test Mathematical Literacy di setiap pertemuan**: 4 soal uraian sesuai kisi-kisi dosen
  ([src/data/soal-literasi.json](src/data/soal-literasi.json)), dibagi sesuai materi tiap pertemuan; pre-test dan post-test
  satu pertemuan memakai soal yang sama, di aplikasi maupun di kertas:

  | Pertemuan | Materi | Soal (indikator) | Skor maks. per tes |
  | --- | --- | --- | --- |
  | 1 | Sesi 1–2: segitiga siku-siku, rumus Pythagoras, menghitung sisi miring | Tali Penyangga Tenda (Formulating), Ukuran Layar Televisi (Employing) | 12 |
  | 2 | Sesi 3: penerapan dalam masalah sehari-hari | Memilih Tangga (Mathematical Reasoning), Papan Miring untuk Gerobak (Interpreting & Evaluating) | 12 |

  Skor per tahap, maks. 6 per soal. Jawaban uraian dinilai manual dengan rubrik
  ([docs/instrumen-cetak-literasi](docs/instrumen-cetak-literasi), `python scripts/buat_tes_literasi.py`); analisis:
  `python analisis/analisis_literasi.py skor_literasi.csv` (skor /12, nilai 0–100, N-gain per pertemuan dan gabungan /24).

- **Kuesioner Harian Cognitive Load** (lembar dari dosen; rujukan Paas 1992, Paas dkk. 2003, Sweller dkk. 1998, Leppink dkk. 2013, Klepsch dkk. 2017): 10 butir usaha mental skala **1–9** (1 = sangat rendah, 5 = sedang, 9 = amat sangat tinggi), diisi di **akhir Pertemuan 1 dan akhir Pertemuan 2**. Setiap butir berbentuk "Seberapa besar usaha berpikir yang kamu keluarkan untuk … hari ini?".
  Skor tiap komponen per pertemuan adalah rata-rata butirnya, lalu dibandingkan Pertemuan 1 vs 2 dan dirata-rata:

  | Komponen | Butir | Harapan |
  | -------- | ----- | ------- |
  | Extraneous load (EL) | 1–3 | serendah mungkin |
  | Intrinsic load (IL) | 4–6 | dikelola |
  | Germane load (GL) | 7–10 | setinggi mungkin |

## Algoritma

Algoritma perhitungan ada di fungsi `hitung()` pada [src/pythagoras.js](src/pythagoras.js).

```
MULAI
  BACA sisi yang dicari (a, b, atau c)
  BACA dua sisi yang diketahui

  UNTUK setiap sisi yang diketahui:
    JIKA bukan angka ATAU ≤ 0 MAKA
      TAMPILKAN "harus berupa angka lebih dari 0"
      SELESAI

  JIKA yang dicari = c MAKA
    c ← √(a² + b²)
  SELAIN ITU
    JIKA c ≤ sisi lain MAKA
      TAMPILKAN "sisi miring harus lebih panjang"
      SELESAI
    sisi yang dicari ← √(c² − sisi lain²)

  TAMPILKAN hasil (dibulatkan 2 angka di belakang koma)
  TAMPILKAN langkah-langkah perhitungan
  JIKA a, b, c semuanya bilangan bulat MAKA
    TAMPILKAN "tripel Pythagoras"
SELESAI
```

### Contoh

Tangga sepanjang 5 m bersandar di dinding, jarak kaki tangga ke dinding 3 m. Berapa tinggi dinding yang dicapai?

```
b² = c² − a²
b² = 5² − 3²
b² = 25 − 9
b² = 16
b  = √16 = 4 m
```

### Algoritma Latihan Soal

Ada di [src/Latihan.jsx](src/Latihan.jsx). Soal dibuat dari daftar *tripel Pythagoras* (misalnya 3-4-5, 5-12-13, 8-15-17) supaya jawabannya selalu bilangan bulat.

```
MULAI
  skor ← 0, total ← 0
  ULANGI
    pilih acak satu tripel (a, b, c)
    pilih acak sisi yang dicari (a, b, atau c)
    pilih acak cerita soal yang sesuai, tidak sama dengan soal sebelumnya
    pilih acak posisi segitiga (diputar 0–320°, boleh dicerminkan)
    JIKA lancar < 3 MAKA                     // bantuan penuh
      langkah 1: siswa mengetuk angka & mengisi Diketahui/Ditanya (2× salah → jawaban dibuka)
      langkah 2: siswa mengetuk sisi miring pada segitiga yang diputar
    TAMPILKAN gambar dengan label (sisi yang dicari ditulis "?")

    BACA jawaban (boleh membuka petunjuk 1..5, atau 1..3 bila lancar)
    JIKA jawaban tidak wajar (sisi miring tidak terpanjang) MAKA
      TAMPILKAN peringatan cek kewajaran; siswa boleh memperbaiki
    total ← total + 1
    JIKA |jawaban − kunci| < 0,01 MAKA
      skor ← skor + 1
      TAMPILKAN "Benar!"
      JIKA tanpa petunjuk & tanpa salah langkah MAKA lancar ← lancar + 1 SELAIN ITU lancar ← 0
    SELAIN ITU
      TAMPILKAN "Belum tepat" dan kunci jawaban; lancar ← 0
    TAMPILKAN pembahasan (memakai fungsi hitung()) + kalimat cek kewajaran
    JIKA total habis dibagi 3 MAKA TAMPILKAN pertanyaan refleksi "Mengapa…?"
  SAMPAI pengguna berhenti
SELESAI
```

## Teknologi

- **JavaScript + framework [React](https://react.dev) 19**: antarmuka pengguna
- [Vite](https://vite.dev) 8: server pengembangan dan build
- [three.js](https://threejs.org) 0.180: ilustrasi 3D tangga–dinding (diunduh hanya saat dibuka)
- **Python + framework [FastAPI](https://fastapi.tiangolo.com)**: backend API (masuk dengan kode siswa, penilaian tes di server) — folder [backend](backend)
- [Oxlint](https://oxc.rs): pemeriksa kode (linter)
- [Supabase](https://supabase.com): database penyimpanan hasil penelitian
- PWA (manifest + service worker): bisa di-install dan dipakai offline
- [Python](https://www.python.org) 3: analisis data penelitian

## Database (Supabase)

Ada dua tabel. Skema dan aturan keamanannya ada di [supabase/schema.sql](supabase/schema.sql).

| Tabel | Isi |
| ----- | --- |
| `hasil` | pre-test & post-test tiap pertemuan (`pretest1`, `posttest1`, `pretest2`, `posttest2`; jawaban uraian, durasi) dan Kuesioner Harian (`beban1`, `beban2`; IL/EL/GL) |
| `aktivitas` | proses belajar di menu Belajar: tiap **langkah** (lama waktu, berapa kali salah, hasil pertanyaan: benar / jawaban dibuka, berapa kali tombol Bacakan dipakai) dan tiap **sesi** (total waktu, total salah, selesai / keluar di tengah); serta tiap soal **latihan** Pertemuan 2 (`sesi` = 4 sebagai kode latihan, `langkah` = nomor soal, hasil benar / salah / menyerah) |

Sebelum mulai Sesi 1, siswa mengisi nama sekali ("Kenalan dulu, yuk!"); nama yang sama dipakai juga di menu Tes.

- Aplikasi hanya boleh **menambah** data (Row Level Security). Membaca, mengubah, dan menghapus data hanya bisa dilakukan peneliti lewat dashboard Supabase, sehingga nama dan nilai siswa tidak bisa dilihat orang lain.
- Data untuk dianalisis: Supabase → **Table Editor** → tabel `hasil` (dan `aktivitas`) → **Export to CSV**.

Proyek Supabase: **penelitian-pythagoras** (region Singapore). URL dan *publishable key*-nya ada di file [.env](.env) dan ikut dipakai saat build di GitHub Actions. Publishable key memang aman dibagikan karena tabel dilindungi RLS; **jangan pernah** menaruh *secret key* di repo.

**Agar proyek tidak dijeda:** Supabase paket gratis menjeda proyek yang 7 hari tanpa aktivitas (data tetap aman, bisa dipulihkan dengan **Restore project** di dashboard). Workflow [.github/workflows/supabase-aktif.yml](.github/workflows/supabase-aktif.yml) otomatis "menyapa" database setiap 3 hari supaya proyek tetap aktif; bila gagal, GitHub mengirim email pemberitahuan. Workflow ini bisa juga dijalankan manual dari tab **Actions** → **Jaga Supabase tetap aktif** → **Run workflow**. Catatan: GitHub menonaktifkan jadwal otomatis bila repo tidak ada commit selama 60 hari; aktifkan lagi dari tab Actions bila muncul pemberitahuan.

**Cadangan:** setelah setiap pertemuan penelitian, unduh tabel `hasil` dan `aktivitas` (Table Editor → Export to CSV) dan simpan di laptop/Google Drive.

Jika ingin memakai proyek Supabase lain: jalankan `supabase/schema.sql` di **SQL Editor** proyek tersebut, lalu ganti isi `.env` dengan **Project URL** dan **publishable key** dari **Project Settings → API Keys**.

## Cara Menjalankan

Pastikan [Node.js](https://nodejs.org) sudah terpasang, lalu jalankan di folder ini:

```bash
npm install
npm run dev
```

Buka alamat yang muncul di terminal (biasanya http://localhost:5173).

Perintah lainnya:

| Perintah | Fungsi |
| -------- | ------ |
| `npm run build` | membuat versi siap pakai di folder `dist` |
| `npm run preview` | menjalankan hasil build |
| `npm run lint` | memeriksa kode |
| `npm test` | 16 pengujian otomatis JavaScript (`tests/`): rumus Pythagoras, fitur bantuan, kunci tes, Kuesioner Harian Cognitive Load, materi, tes literasi |

Setiap push ke branch `main` otomatis di-build dan dipasang di **Vercel** (https://pelita-azkiah-safira-pythagoras.vercel.app). GitHub Actions ([.github/workflows/periksa.yml](.github/workflows/periksa.yml)) memeriksa lint & build.

### Backend Python (FastAPI)

```bash
python -m venv backend/.venv
backend/.venv/Scripts/python -m pip install -r backend/requirements.txt   # Windows
backend/.venv/Scripts/python -m pytest backend analisis -q                # 34 pengujian (backend 17 + analisis 17)
backend/.venv/Scripts/python -m uvicorn backend.main:app --reload         # http://127.0.0.1:8000/docs
```

Tanpa variabel `SUPABASE_URL`/`SUPABASE_SERVICE_KEY`, backend menyimpan data di memori (aman untuk mencoba; kode contoh `8A-01`, `8A-02`).
Untuk menyambungkan aplikasi ke backend, isi `VITE_API_URL` di `.env` (mis. `http://127.0.0.1:8000`). Bila kosong, aplikasi memakai cara lama
(langsung ke Supabase). Backend sudah aktif di **Vercel**: https://pythagoras-api.vercel.app/api/sehat. Cara memasangnya ada di [deploy.md](deploy.md).

## Analisis Data (Python)

Script [analisis/analisis_literasi.py](analisis/analisis_literasi.py) mengolah skor rubrik pre-test & post-test Mathematical Literacy tiap pertemuan (skor /12, nilai, N-gain per pertemuan & gabungan, skor per indikator, perbandingan kedua siswa). Script [analisis/analisis.py](analisis/analisis.py) mengolah Kuesioner Harian Cognitive Load (EL, IL, GL Pertemuan 1, Pertemuan 2, perubahan & rata-ratanya, perbandingan kelompok) dari CSV ekspor tabel `hasil` dan lembar kertas, serta grafik SVG. Dengan opsi `--aktivitas`, script juga menganalisis tabel `aktivitas`: rata-rata waktu dan jumlah salah tiap langkah materi, waktu tiap sesi, langkah yang paling lama/paling banyak salah (indikasi intrinsic load), serta rekap Latihan Soal Pertemuan 2 per siswa (jumlah soal, persentase benar, rata-rata waktu per soal). Hanya memakai library bawaan Python. Petunjuk lengkap ada di [analisis/README.md](analisis/README.md).

```bash
cd analisis
python analisis.py data.csv --kertas data_kertas.csv --aktivitas aktivitas.csv
python analisis_literasi.py skor_literasi.csv
```

## Bukti Pengerjaan dengan AI

Aplikasi ini dibuat dengan bantuan AI (Claude, lewat Claude Code). Seluruh percakapan, mulai dari perencanaan sampai deploy, didokumentasikan di folder [docs/bukti-ai](docs/bukti-ai).

👉 **[Buka percakapan lengkap dengan AI di browser](https://pelita-azkiah-safira-pythagoras.vercel.app/bukti-ai/)**


- [Bukti-Vibe-Coding-Percakapan-AI.pdf](docs/bukti-ai/Bukti-Vibe-Coding-Percakapan-AI.pdf): versi cetak (A4)
- [Percakapan-dengan-AI.html](docs/bukti-ai/Percakapan-dengan-AI.html): versi untuk dibuka di browser

Screenshot tampilan aplikasi versi akhir ada di [docs/screenshot](docs/screenshot): beranda, model RMT, tugas Fase I tiap sesi, kalkulator, latihan soal, menu tes, Tanya Siku (laptop & HP).

## Struktur Folder

```
aplikasi-pythagoras/
├── index.html        halaman utama
├── public/           ikon, manifest.webmanifest & sw.js (PWA)
├── analisis/         script Python untuk mengolah data penelitian
├── docs/             screenshot, bahan cetak (tes, LKPD & modul ajar RMT, latihan, materi), bukti percakapan AI
├── scripts/          pembuat bahan cetak & video pembelajaran
├── supabase/         skema database (SQL)
└── src/
    ├── main.jsx      titik awal aplikasi
    ├── App.jsx       halaman utama: menu, kalkulator, contoh soal
    ├── Panggung.jsx  header: balon kata, panggung pesta, Siku, Raka, Nisa (bisa diklik)
    ├── Kawaii.jsx    sahabat kawaii (Kuadra, Lila, Hipo, Akar), bendera, pelangi berawan, panggung awan
    ├── Latar3D.jsx   latar 3D "Dunia Sahabat Kawaii" (three.js)
    ├── TanyaSiku.jsx chatbot Tanya Siku (RMT, selalu berfungsi)
    ├── Belajar.jsx   pemutar materi belajar per sesi
    ├── Maskot.jsx    karakter maskot "Siku" (SVG beranimasi)
    ├── Siswa.jsx     Raka berhoodie dino (SVG beranimasi)
    ├── Siswi.jsx     Nisa berhoodie kucing berkerudung (SVG beranimasi)
    ├── Prisma3D.jsx  prisma segitiga 3D berputar
    ├── Hiasan.jsx    simbol melayang, awan, pelangi, konfeti, ilustrasi sesi
    ├── Efek.jsx      hati & bintang saat klik, jejak kursor
    ├── Install.jsx   tombol install aplikasi & pemberitahuan offline
    ├── Bacakan.jsx   tombol 🔊 Bacakan
    ├── suara.js      membacakan teks & mengubah simbol rumus menjadi kata
    ├── Hewan.jsx     anak ayam, bebek, panda, katak, anjing + HewanHidup (hewan yang bisa ditaruh di mana saja)
    ├── kalimat.js    semua kalimat sapaan karakter & suara hewan (mudah diubah)
    ├── Ikon.jsx      ikon menu
    ├── Tes.jsx       pre-test, kuesioner, post-test Pertemuan 1 & 2
    ├── tes.js        soal tes dan butir kuesioner
    ├── penyimpanan.js penyimpanan hasil, kirim ke Supabase, ekspor CSV
    ├── supabase.js   koneksi ke Supabase
    ├── materi.js     isi materi 3 sesi + fase & langkah RMT tiap langkah
    ├── Latihan.jsx   latihan soal Pertemuan 2 (Diketahui/Ditanya, sisi miring, petunjuk, refleksi)
    ├── Prasyarat.jsx cek prasyarat kuadrat & akar
    ├── SegitigaPutar.jsx segitiga yang diputar untuk menunjuk sisi miring
    ├── bantuan.js    petunjuk bertingkat, cek kewajaran, refleksi, soal prasyarat
    ├── Segitiga.jsx  gambar segitiga (SVG)
    ├── pythagoras.js logika perhitungan
    ├── App.css       gaya komponen
    └── index.css     warna dan gaya dasar
```
