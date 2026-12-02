# changelog.md — Riwayat Perubahan

Format: tanggal · versi · perubahan utama. Rincian lengkap ada di riwayat commit GitHub.

## [3.6] · 2 Desember 2026 — Kuesioner Cognitive Load tanpa kata "guru"
- Butir 1 & 3 Kuesioner Harian Cognitive Load dinetralkan (di aplikasi dan lembar cetak): "petunjuk dari guru" menjadi
  "petunjuk yang diberikan hari ini", dan "penjelasan guru, papan tulis, ..." menjadi "penjelasan, papan tulis, ...".
  Dimensi, skala 1–9, dan butir lain tidak berubah. Versi cache PWA `pythagoras-v19`.

## [3.5] · 2 Desember 2026 — PDF cetak murni untuk pembelajaran tanpa aplikasi
- Semua PDF cetak (pre-test/post-test, kuesioner, LKPD, latihan, kunci, rubrik, modul ajar, petunjuk) kini khusus untuk
  siswa yang belajar dengan kertas: pilihan kelompok "dengan/tanpa aplikasi" dan semua rujukan ke aplikasi atau folder
  repo dihapus. Siswa yang memakai aplikasi mengerjakan isi yang sama langsung di aplikasi.
- Rubrik: tabel rekap skor hanya untuk siswa yang dinilai dengan kertas (pre & post tiap pertemuan).
- Lembar Latihan Soal ditambah refleksi "Mengapa…?" setelah soal 3, 6, 9, 12 (sama dengan menu Latihan Soal) beserta
  kuncinya; petunjuk latihan merujuk ke Tabel kuadrat & contoh di LKPD, bukan materi lain.
- Paket folder tanpa Materi Ringkas (seluruh materi menu Belajar sudah ada di LKPD Sesi 1–3).

## [3.4] · 1 Desember 2026 — Pre-test & post-test di setiap pertemuan
- Sesuai arahan dosen, **setiap pertemuan** kini punya pre-test dan post-test sendiri:
  Pertemuan 1 = Pre-test P1 → cek prasyarat → Sesi 1–2 → Kuesioner P1 → Post-test P1;
  Pertemuan 2 = Pre-test P2 → Sesi 3 → Latihan Soal → Kuesioner P2 → Post-test P2. Urutan dikunci di `src/alur.js`
  (Sesi 3 terbuka setelah Post-test P1 dan Pre-test P2); menu Tes dikelompokkan per pertemuan.
- 4 soal Mathematical Literacy dari kisi-kisi dosen dibagi sesuai materi (tanpa soal baru): Pertemuan 1 = Tali Penyangga
  Tenda (Formulating) & Ukuran Layar Televisi (Employing); Pertemuan 2 = Memilih Tangga (Reasoning) & Papan Miring untuk
  Gerobak (Interpreting & Evaluating). Pre = post dalam satu pertemuan; skor maks. 12 per tes.
- Jenis data baru `pretest1`, `posttest1`, `pretest2`, `posttest2` (backend, `schema.sql` Versi 5); jawaban mencatat `_pertemuan`.
- Analisis skor per pertemuan (N-gain P1, P2, dan gabungan /24); format skor `nama,kelompok,jenis,s1,s2`.
- Lembar cetak: 1-Pre-test P1, 2-Post-test P1, 3-Pre-test P2, 4-Post-test P2, 5-Rubrik (rekap per pertemuan); modul ajar,
  paket folder per pertemuan, petunjuk, validasi ahli, narasi video, screenshot, dan dokumen disesuaikan.
  Bukti percakapan AI diperbarui (339 pesan mahasiswa, 1019 jawaban AI). Versi cache PWA `pythagoras-v18`.

## [3.3] · 1 Desember 2026 — Revisi dosen: uji coba 2 siswa (RMT tanpa aplikasi vs RMT + aplikasi)
- Desain uji coba dituliskan di README, modul ajar, dan analisis: 2 siswa, 2 pertemuan; siswa 1 belajar dengan pendekatan
  RMT tanpa aplikasi (PDF dicetak), siswa 2 dengan pendekatan RMT dan bantuan aplikasi; keduanya pre-test & post-test
  Mathematical Literacy dan Kuesioner Cognitive Load di akhir setiap pertemuan. Tabel padanan kegiatan aplikasi ↔ PDF.
- **Tes 10 soal versi awal dihapus** dari aplikasi, backend, analisis, dan dokumen: satu-satunya pre-test & post-test adalah
  tes Mathematical Literacy (4 soal uraian, dinilai dengan rubrik). Sakelar `VITE_TES_LITERASI` tidak diperlukan lagi.
  Rekap peneliti `/api/peneliti/rekap` kini menampilkan status pre/post-test dan EL/IL/GL per pertemuan.
- Lembar cetak tes: **1-Pre-test** dan **2-Post-test Mathematical Literacy** (kode siswa, pilihan kelompok) dan
  **3-Rubrik** dengan tabel rekap skor pre/post & N-gain kedua siswa. Lembar uji coba instrumen kelas IX dihapus.
- LKPD Sesi 1 diawali **Cek Prasyarat** (2 kuadrat + 2 akar, siap bila benar ≥ 3), sama dengan aplikasi; kuncinya di Kunci LKPD.
- `analisis.py` kini khusus Kuesioner Harian (EL/IL/GL P1, P2, perubahan, rata-rata, grafik per pertemuan) + jejak belajar;
  skor tes diolah `analisis_literasi.py`. Label kelompok kertas: "Tanpa aplikasi (RMT)".
- Paket cetak tanpa aplikasi disusun dari sudut pandang mahasiswa yang menguji (`scripts/buat_paket_cetak.py`): folder
  Pertemuan 1 & 2 "dibagikan ke siswa", folder "Pegangan saya - jangan dibagikan" (modul, kunci, rubrik), dan PDF petunjuk
  berisi urutan lembar, yang dikerjakan siswa, yang dilakukan mahasiswa, dan waktunya. Label "untuk guru" di kunci & modul
  diganti "pegangan mahasiswa (pengajar)".
- Lembar validasi ahli, gambar tampilan README, dan dokumen disesuaikan; `render.yaml` (tidak dipakai) dihapus.
  Bukti percakapan AI diperbarui (336 pesan mahasiswa, 995 jawaban AI). Versi cache PWA `pythagoras-v17`.

## [3.2] · 25 November 2026 — Instrumen dosen: Kuesioner Harian Cognitive Load, penelitian 2 pertemuan
- **Kuesioner Harian Cognitive Load** sesuai lembar blanko dosen menggantikan kuesioner Leppink 0–10: 10 butir usaha mental
  ("Seberapa besar usaha berpikir yang kamu keluarkan untuk … hari ini?"), skala Paas **1–9**, butir 1–3 extraneous,
  4–6 intrinsic, 7–10 germane load. Diisi di **akhir Pertemuan 1** (`beban1`) dan **akhir Pertemuan 2** (`beban2`).
- **Alur penelitian menjadi 2 pertemuan** (dikunci di `src/alur.js`): Pertemuan 1 = pre-test → cek prasyarat → Sesi 1 → Sesi 2 →
  Kuesioner Pertemuan 1; Pertemuan 2 = Sesi 3 → Latihan Soal (minimal 5 soal) → Kuesioner Pertemuan 2 → post-test. Sesi 3
  baru terbuka setelah Kuesioner Pertemuan 1.
- Backend menerima jenis `beban1`/`beban2` (nilai 1–9 divalidasi, EL/IL/GL dihitung di server, satu kali per pertemuan);
  `supabase/schema.sql` bagian Versi 4 mengizinkan kedua jenis itu.
- Analisis: EL, IL, GL per pertemuan, perubahan P1 → P2, dan rata-ratanya (kategori skala 1–9); lembar kertas memakai
  kolom `b1`–`b10` dengan jenis `beban1`/`beban2`.
- Bahan cetak: Kuesioner Cognitive Load Pertemuan 1 & 2 (kode siswa, bukan nama); Modul Ajar RMT disusun ulang menjadi
  2 pertemuan × 3 JP; LKPD diberi nama per sesi (Sesi 1 & 2 = Pertemuan 1, Sesi 3 = Pertemuan 2); lembar latihan menjadi
  Latihan Soal Pertemuan 2 (target 5 soal). Narasi video, screenshot, dan semua dokumen disesuaikan. Versi cache PWA `pythagoras-v16`.
- Bukti percakapan AI diperbarui sampai revisi kuesioner ini (332 pesan mahasiswa, 975 jawaban AI; email tetap disamarkan).

## [3.1] · 24 November 2026 — Versi final: audit menyeluruh
- Label fase RMT juga di menu **Kalkulator** (Fase II · Langkah 5: memakai alat matematika) dan **Latihan Soal** (Fase III ·
  Langkah 6: berlatih & merefleksi), sehingga seluruh aplikasi konsisten memakai model RMT.
- **Video pembelajaran dilengkapi** menjadi ± 9,5 menit (24 adegan): SELURUH langkah menu Belajar Sesi 1–3 (kuadrat, akar,
  tabel kuadrat, nama sisi, segitiga diputar, pola 9 + 16 = 25, memilih rumus, mencari sisi miring & sisi siku-siku, kapten
  kapal, Strategi 5 Langkah, tangga, layang-layang, jarak terpendek, diagonal layar, tripel, refleksi) + cara memakai Cek
  Prasyarat, Kalkulator, Latihan Soal, Tes, dan Tanya Siku.
- **Dibersihkan dari GitHub** karena tidak sesuai aplikasi versi akhir: 24 screenshot lama (tema laut/sekolah) diganti 12
  screenshot baru; lembar cetak tes 10 soal lama (pre-test, post-test, kunci) dihapus karena pre/post-test memakai tes
  Mathematical Literacy (kuesioner beban kognitif tetap). README, panduan, design, deploy, dan pesan untuk dosen disesuaikan
  dengan tema PELITA dan tahap RMT.
- Bukti percakapan AI diperbarui (327 pesan mahasiswa, 940 jawaban AI). Versi cache PWA `pythagoras-v15`.

## [3.0] · 24 November 2026 — Revisi dosen: model RMT, AI selalu aktif, bahan tanpa aplikasi, video
- **Model RMT** (Rigorous Mathematical Thinking, Kinard & Kozulin 2008) di menu Belajar: tiap langkah ditandai fase & langkah RMT
  (Fase I Pengembangan Kognitif, Fase II Konten sebagai Proses, Fase III Latihan Konstruksi Konseptual) dan fungsi kognitif;
  jalur tiga fase di atas tiap langkah; kartu penjelasan model RMT di daftar sesi. Tiap sesi diawali tugas kognitif Fase I
  (Sesi 1 "apa yang sama?", Sesi 2 "kotak di dalam persegi", Sesi 3 "soal kapten kapal") dan dimediasi kriteria MLE
  (tujuan, mengapa penting, dipakai di mana lagi).
- **Tanya Siku selalu berfungsi**: rantai penyedia DeepSeek → Google Gemini → Groq → OpenRouter (kunci opsional), lalu
  **Siku Mandiri** tanpa AI (pertanyaan mediasi RMT per tahap × tingkat) bila tidak ada kunci, kuota habis, atau semua gagal;
  bila server tidak terjangkau, aplikasi memberi pertanyaan mediasi lokal. Tahap chat memakai fungsi kognitif RMT:
  Amati → Hubungkan → Pakai alat → Jelaskan. `/api/sehat` kini melaporkan `asisten: true` dan daftar `ai` yang terpasang.
- **Pembelajaran tanpa aplikasi** (`docs/pembelajaran-tanpa-aplikasi/`): Modul Ajar RMT untuk guru, LKPD Pertemuan 1–3, dan
  kunci jawaban, dibuat langsung dari `src/materi.js` (`scripts/buat_modul_rmt.py`).
- **Video pembelajaran** ± 4,5 menit (narasi suara Indonesia & subtitle, alur fase RMT): `scripts/video/buat_video.py`.
- Supabase dikosongkan (24 Nov 2026): tabel `hasil` & `aktivitas` = 0 baris; 216 kode siswa 8A-01 s.d. 8F-36 tetap tersimpan.
- Versi cache PWA dinaikkan (`pythagoras-v14`).

## [2.27.1] · 19 November 2026 — Balon sahabat tidak tertutup judul (HP)
- HP: panggung sedikit lebih tinggi (324 px) & panggung awan sahabat diturunkan, balon kata sahabat lebih lebar (2 baris)
  dan tidak terpotong saat sahabat memantul, sehingga tidak lagi menyentuh/tertutup judul PELITA.
- Versi cache PWA dinaikkan (`pythagoras-v13`).

## [2.27] · 19 November 2026 — Tata letak HP: header ringkas & menu bawah
- HP: header lebih ringkas (681 → 526 px; kalimat pembuka disembunyikan, judul & panggung lebih rapat) dan menu menjadi
  **bilah bawah** seperti aplikasi HP yang selalu terlihat. Tombol Musik & Tanya Siku berupa ikon bulat di atas bilah menu,
  sehingga tidak lagi menutupi menu.
- Bebek berjalan di belakang isi halaman, tidak lagi menutupi tombol.
- Area kerja (langkah hitung, gambar segitiga, soal, tes, cek prasyarat) agak padat (± 84%) agar mudah dibaca; kartu
  ringkasan seperti Sesi 1–3 tetap bening. Tablet & laptop tidak berubah selain itu.
- Versi cache PWA dinaikkan (`pythagoras-v12`).

## [2.26] · 19 November 2026 — Kartu isi bening
- Kartu sesi, prasyarat, kalkulator, latihan, dan tes kini bening seperti kaca (± 50%, blur tipis) sehingga latar 3D
  terlihat di baliknya; panel di bawah menu dihapus. Tulisan diberi bayangan putih tipis agar tetap terbaca.
- Header tetap padat (tidak bening). Versi cache PWA dinaikkan (`pythagoras-v11`).

## [2.25.1] · 19 November 2026 — Gambar README diperbarui
- `docs/tampilan-laptop.png` diganti tangkapan layar tema PELITA terbaru dan ditambah `docs/tampilan-hp.png` (tampilan HP).

## [2.25] · 19 November 2026 — Selalu terang, latar terlihat
- Aplikasi tidak lagi berubah gelap/hitam saat HP atau laptop memakai mode gelap: `<html data-theme="light">`, semua
  aturan gelap dijaga `:root:not([data-theme='light'])`, dan latar 3D tidak memakai adegan malam.
- Panel kaca di bawah menu dibuat lebih bening (28%, blur tipis) sehingga latar 3D terlihat di sela kartu; kartu tetap padat.
- Versi cache PWA dinaikkan (`pythagoras-v10`).

## [2.24] · 19 November 2026 — Kartu isi gaya "Permen"
- Bagian di bawah menu tidak lagi tembus pandang: isi halaman berada di panel kaca buram, kartu padat berbingkai putih
  tebal dengan garis pelangi di atasnya dan stiker sahabat di pojok (Siku; Kuadra si penguin di kartu sesi & tes).
- Judul bagian berupa pita pelangi pink-ungu-biru; tombol aksi gaya permen yang bergoyang pelan; tombol terkunci jelas
  (🔒 dan garis putus-putus). Tombol Animasi & Suara di bawah halaman ikut di panel kaca.
- Hanya di halaman biasa; saat tes tampilan tetap polos & tenang. Mode gelap ikut menyesuaikan.
- Versi cache PWA dinaikkan (`pythagoras-v9`).

## [2.23.2] · 19 November 2026 — Bukti percakapan AI diperbarui
- Bukti vibe coding (HTML, halaman `/bukti-ai/`, dan PDF) mencakup percakapan sampai sesi ini: 305 pesan mahasiswa,
  868 jawaban AI (tema PELITA, karakter, PDF tes cute, link baru, pengosongan Supabase). Email tetap disamarkan.

## [2.23.1] · 19 November 2026 — Pertanyaan Tanya Siku tercatat
- Supabase: bagian **Versi 3** `supabase/schema.sql` dijalankan; tabel `aktivitas` kini menerima jenis `asisten`, sehingga
  setiap pertanyaan siswa ke Tanya Siku (tahap RMT, tingkat petunjuk, menu) tersimpan untuk data penelitian.
- Data uji di Supabase dikosongkan (tabel `hasil` & `aktivitas` = 0 baris); 216 kode siswa tetap terdaftar.

## [2.23] · 19 November 2026 — Balon kata sahabat tidak tertutup lagi
- Perbaikan: balon kata Kuadra, Lila, Hipo, dan Akar dulu tidak pernah hilang (kunci React kembar dengan gambarnya),
  menumpuk, dan tertutup Siku/Raka/Nisa. Kini balon hilang sendiri setelah 2,4 detik dan tampil di lapisan teratas.
- Balon bergantian: saat sahabat bicara, balon Siku/Raka/Nisa disembunyikan sementara; saat Siku/Raka/Nisa diklik,
  balon sahabat ditutup. Di HP balon sahabat dibungkus 2 baris dan tidak terpotong di tepi.
- Versi cache PWA dinaikkan (`pythagoras-v8`).

## [2.22] · 19 November 2026 — Link lama dimatikan
- `azkiah-safira-pythagoras.vercel.app` kini menampilkan 404 (sama seperti `penerapan-pythagoras.vercel.app`); salinan
  aplikasi yang ter-install dari link lama ikut dihapus otomatis saat dibuka dengan internet (`sw-mati.js`).
  Satu-satunya link aplikasi: **https://pelita-azkiah-safira-pythagoras.vercel.app**. CORS backend hanya menerima link ini.
- Aturan diperketat: **semua alamat tanpa kata "pelita"** (termasuk alamat otomatis per-deploy Vercel) membalas 404.

## [2.21] · 18 November 2026 — Link PELITA & rubrik khusus uji coba
- Link utama aplikasi menjadi **https://pelita-azkiah-safira-pythagoras.vercel.app**. Link lama
  `azkiah-safira-pythagoras.vercel.app` tetap aktif agar aplikasi yang sudah ter-install tidak putus; backend (CORS)
  menerima keduanya. README, panduan, deploy, workflow pemantau, dan lembar validasi memakai link baru.
- Rubrik penskoran Mathematical Literacy kini khusus **uji coba instrumen** (siswa kelas IX): lembar rekap berisi
  No., kode siswa, skor S1–S4, total, dan nilai, tanpa kolom pre-test/post-test.

## [2.20] · 18 November 2026 — Adegan "panggung pesta" & PDF bertema PELITA
- Header: untaian bendera warna-warni yang berkibar, pelangi pastel yang kedua ujungnya awan berwajah lucu, keempat
  sahabat (Kuadra, Lila, Hipo, Akar) berdiri di panggung awan, dan papan "Ayo belajar bareng! 💖".
- Siku diperbesar menjadi tokoh utama; di HP panggung awan para sahabat melayang di atas pelangi agar tidak tertutup
  Raka & Nisa.
- Lembar tes & rubrik Mathematical Literacy (PDF) memakai tema PELITA: font Bubblegum Sans & Itim, warna biru muda &
  pink muda, Siku & Kuadra di kepala lembar. Isi soal, tahap, dan skor tidak berubah.
- Versi cache PWA dinaikkan (`pythagoras-v7`).

## [2.19] · 18 November 2026 — Font permen karet, Raka & Nisa berhoodie hewan
- Font diganti: **Bubblegum Sans** untuk judul & tombol, **Itim** untuk teks.
- Judul PELITA dipindah ke tengah header dan diperbesar, beserta kepanjangan & artinya.
- Raka kini memakai hoodie dinosaurus biru muda (duri pink & ekor kecil); Nisa memakai hoodie kucing pink muda
  bertelinga dengan kerudung putih di dalam tudungnya. Animasi melambai, berkedip, dan melirik tetap sama.
- Versi cache PWA dinaikkan (`pythagoras-v6`) agar HP memuat tampilan baru.

## [2.18] · 18 November 2026 — Tema kawaii "PELITA" (biru muda & pink muda)
- Judul aplikasi menjadi **PELITA** (PEnerapan · Learning · pItagoras · Teorema · Azkiah Safira), artinya ditulis di bawahnya:
  "Pelita = penerang belajar Teorema Pythagoras". Judul tab & nama aplikasi di HP ikut berganti.
- Tema baru bergaya kawaii orisinal: header berpelangi & awan, latar 3D toon "Dunia Sahabat Kawaii" yang ikut bergerak saat
  pindah menu, dan empat sahabat: **Kuadra si penguin (a²)**, Lila si domba (b²), Hipo si beruang (c²), Akar si kucing (√).
- Font lucu di seluruh aplikasi (Mochiy Pop One & Sniglet); kursor kartun (penguin Kuadra, sarung tangan di atas tombol)
  dengan cincin & letupan hati saat klik.
- Enam animasi perayaan berbeda setiap jawaban benar (tidak pernah sama dua kali berturut-turut) dan lagu latar "Lagu 3-4-5".
- Versi cache PWA dinaikkan (`pythagoras-v5`) agar HP otomatis memuat tampilan baru; `Lautan.jsx` (tema lama) dihapus.

## [2.17] · 18 November 2026 — Tanya Siku: kode alasan & model cadangan gratis
- Bila DeepSeek gagal, pesan menampilkan kode alasan (mis. `deepseek:saldo_habis`) dan galatnya tercatat di log Vercel.
- Model cadangan gratis (OpenRouter, `CADANGAN_API_KEY`) dipakai hanya bila DeepSeek gagal; panel menampilkan dengan jujur
  model mana yang menjawab ("Dijawab oleh: …"). DeepSeek tetap integrasi utama dan otomatis dipakai lagi bila saldo diisi.

## [2.16] · 17 November 2026 — Chatbot "Tanya Siku" (DeepSeek + RMT)
- Tombol **Tanya Siku** di kanan bawah membuka panel chat: Siku membimbing langkah demi langkah mengikuti tahap RMT
  **Pahami → Rencanakan → Kerjakan → Periksa**, dengan **petunjuk bertingkat 1–4** yang dinaikkan siswa sendiri.
- Tidak memberi jawaban akhir: dilarang di prompt dan diperiksa di server (balasan yang memuat hasil akhir diminta ulang
  atau diganti petunjuk aman). Panel tidak tersedia saat tes.
- Beban kognitif: satu langkah per balasan (IL), balasan ≤ 3 kalimat & tombol cepat (EL), setiap balasan diakhiri
  pertanyaan agar siswa menjelaskan alasannya (GL).
- API key DeepSeek hanya di environment variable backend (`DEEPSEEK_API_KEY`), tidak di frontend/GitHub; tombol baru muncul
  setelah kunci terpasang. Setiap giliran dicatat ke `aktivitas` (jenis `asisten`). Rincian: docs/chatbot-tanya-siku.md.
- Lembar uji coba tes Mathematical Literacy (kelas 9) dengan kotak jawaban & skor per tahap rubrik.

## [2.15] · 17 November 2026 — Header bawah laut & menu yang bergeser
- Header diganti bertema **bawah laut**, selaras dengan latar akuarium 3D: air biru soft → pink soft, ombak di permukaan,
  sinar matahari, gelembung berisi simbol Pythagoras (a², b², c², √, 90°), rumput laut, pasir, penyu & ikan kecil.
- Gedung sekolah diganti **kapal selam Pythagoras** bermata besar: menaranya segitiga siku-siku bersisi 3-4-5, jendelanya
  9 + 16 = 25 (makin besar sesuai luas persegi). Bisa diklik: melaju, baling-baling berputar kencang, dan berbicara.
- **Menu berjalan:** penanda gelembung meluncur ke menu terpilih sambil ditunggangi ikan kecil; halaman baru bergeser masuk
  (menu berikutnya dari kanan, sebelumnya dari kiri); di HP layar bisa digeser kiri/kanan untuk pindah menu; di bawah setiap
  halaman ada jalur Belajar → Kalkulator → Latihan Soal → Tes dengan tombol sebelumnya/berikutnya.

## [2.14] · 16 November 2026 — Latar "Akuarium 3D" & menu Tes lebih ringkas
- Latar diganti menjadi **akuarium 3D**: ikan gemuk, ubur-ubur bercahaya, ikan buntal, kerang bermutiara, bintang laut, dan
  batu segitiga 3-4-5 bermata besar berkilau yang **melirik ke arah kursor/jari** dan berkedip. Sinar matahari menembus air,
  pola cahaya di pasir, dasar laut yang menjauh ke kabut, efek bersinar (bloom, khusus layar besar), rumput laut & gelembung.
- Bisa diklik: ikan berputar, ubur-ubur berkilat, buntal mengembang berduri, kerang membuka mutiara, batu & bintang melompat;
  klik air kosong memunculkan gelembung dan ikan-ikan berenang mendekat. Sirip punggung ikan berbentuk segitiga siku-siku.
- Menu Tes: label "Pertemuan 1" dan "Pertemuan 5" dihapus; cukup Pre-test, Post-test, dan Kuesioner Beban Kognitif
  ("Setelah post-test"). Pesan kunci juga tidak lagi menyebut nomor pertemuan.

## [2.13.1] · 16 November 2026 — Latar pulau melayang lebih ramai
- Gerak di seluruh layar: kelopak bunga berjatuhan, gelembung sabun pelangi yang naik, 5 kupu-kupu, 5 burung, 3 balon udara.
- Kincir angin berputar di pulau kecil, ikan melompat dari kolam kebun, kelinci kedua melompat-lompat di pulau tiang bendera.
- Pulau mengambang & berayun lebih jelas, awan bergerak lebih cepat, kilauan berkedip lebih sering.

## [2.13] · 16 November 2026 — Latar 3D "Pulau Melayang"
- Tema latar diganti menjadi **diorama pulau melayang** (tidak flat lagi): bayangan nyata dari matahari, pantulan cahaya
  lembut, permukaan mengkilap, kabut kedalaman, dan paralaks; warna tetap biru soft + pink soft.
- Setiap pulau = contoh materi: rumah & tangga bersandar 3 : 4 : 5 dengan kelinci, layang-layang (benang = sisi miring)
  dengan kolam & air terjun, kebun petak 3² + 4² = 5² mengelilingi kolam segitiga siku-siku, tiang bendera dengan tali
  penyangga + tanda sudut siku-siku. Ditambah pulau kecil, balon udara bergaris, burung, awan empuk, dan kilauan.

## [2.12] · 16 November 2026 — Latar 3D lebih imut & ramai
- Karakter bergaya **chibi**: mata besar berkilau yang berkedip, pipi merona, mulut terbuka saat diklik, Siku punya tangan
  yang melambai dan memantul lembut; kubus 3² + 4² = 5² membulat dan ikut berwajah.
- **Lebih terasa 3D:** cahaya lembut dari beberapa arah (putih, pink, biru), kabut pastel, dan sudut pandang yang ikut
  bergeser saat tetikus digerakkan/halaman digulir (paralaks).
- **Lebih ramai:** pelangi pastel, 3 balon segitiga siku-siku, 3 awan & 2 bintang berwajah, hati, dan kilauan bercahaya.
- Warna langit biru soft + pink soft yang lebih cerah; di HP objek lebih kecil dan "mengintip" dari tepi agar tulisan tetap jelas.

## [2.11] · 16 November 2026 — Latar 3D "Langit Pythagoras"
- Latar Bawah Laut diganti latar **3D (three.js)** bertema materi, warna **biru soft + pink soft**: Siku segitiga siku-siku berwajah,
  menara kotak 3² + 4² = 5², layang-layang dengan benang (sisi miring), tangga bersandar dengan kelinci; awan, hati, bintang.
  Objek bisa diklik (bereaksi + balon kata). Hemat baterai/kuota; mati saat tes, saat "Animasi: mati", dan prefers-reduced-motion.

## [2.10] · 11 November 2026 — Lebih banyak Python & JavaScript (saran dosen)
- **Python:** `analisis/ekspor_jawaban_literasi.py` (lembar penilaian jawaban uraian dari data Supabase + `skor_literasi.csv`),
  `analisis/test_analisis.py` (17 pengujian pytest), analisis utama melewati tes uraian.
- **JavaScript:** `tests/*.test.mjs` (16 pengujian `node:test`) + `npm test`.
- GitHub Actions menjalankan lint, build, `npm test`, dan pytest backend + analisis setiap push.
- `.gitattributes`: dokumen yang dibuat otomatis (bukti AI, materi & lembar cetak HTML) ditandai dokumentasi, sehingga
  statistik bahasa GitHub menampilkan kode program yang sebenarnya (Python & JavaScript).

## [2.9.1] · 11 November 2026
- Tes Mathematical Literacy **dinyalakan** (`VITE_TES_LITERASI=1`): pre-test & post-test kini 4 soal uraian. Siswa manual memakai
  `docs/instrumen-cetak-literasi`; lembar tes 10 soal lama tidak dipakai lagi.

## [2.9] · 11 November 2026 — Tes Mathematical Literacy (disiapkan)
- 4 soal Mathematical Literacy dari tugas kisi-kisi dosen (Reasoning, Formulating, Employing, Interpreting & Evaluating; total 24)
  disiapkan sebagai pre-test & post-test: menu Tes mode uraian (sakelar `VITE_TES_LITERASI`, **belum dinyalakan**), backend
  menyimpan tanpa skor otomatis, `analisis/analisis_literasi.py` + `templat_skor_literasi.csv`, lembar tes & rubrik cetak
  (`docs/instrumen-cetak-literasi`).

## [2.8] · 11 November 2026 — Lembar latihan cetak
- Lembar **latihan soal pertemuan 4** untuk siswa yang diajar langsung: 12 soal berjenjang (angka → gambar diputar → cerita),
  Strategi 5 Langkah, angka baru (tidak sama dengan materi PDF & pre/post-test); **kunci terpisah** untuk guru. `docs/latihan-cetak`.

## [2.7] · 11 November 2026 — Lembar validasi ahli
- Lembar validasi **ahli materi** & **ahli media** siap cetak (masing-masing 20 butir, skala 1–4, saran, kesimpulan kelayakan)
  di `docs/validasi`, dibuat oleh `scripts/buat-lembar-validasi.mjs`.

## [2.6.1] · 11 November 2026
- Kode siswa `8A-01` s.d. `8F-36` diaktifkan lagi; `8Z-99` (demo) tetap nonaktif. Bukti percakapan AI diperbarui.

## [2.6] · 11 November 2026 — Urutan pertemuan dikunci
- Belajar (cek prasyarat & Sesi 1–3) terbuka setelah pre-test; Latihan setelah Sesi 3; post-test setelah Latihan ≥ 10 soal;
  kuesioner setelah post-test (`src/alur.js`). Skor & tingkat Latihan dilanjutkan dari catatan di perangkat.
- Pre-test, post-test, kuesioner **hanya sekali** per kode: tombol "✓ Sudah dikerjakan", backend menolak 409 `sudah_dikerjakan`.
- Analisis memakai percobaan **pertama** bila ada tes ganda; kelompok `Uji coba peneliti` (kode demo) tidak dianalisis.

## [2.5] · 10 November 2026 — Analisis literasi matematis
- `analisis.py`: skor **literasi matematis per proses** (merumuskan no 1, 4, 8, 10 · menerapkan no 2, 3, 5, 6 · menafsirkan no 7, 9),
  pre → post dan N-gain per proses, per siswa & per kelompok; `rekap_literasi.csv` dan `grafik_literasi.svg`. Soal tes tidak diubah.

## [2.4.1] · 10 November 2026
- Semua kode siswa dinonaktifkan sampai kode siswa penelitian diketahui (hanya 1 siswa memakai aplikasi).
- Bukti percakapan AI diperbarui sampai sesi pindah link.

## [2.4] · 10 November 2026 — Link aplikasi baru
- Aplikasi pindah ke **https://azkiah-safira-pythagoras.vercel.app** (Vercel). Link lama GitHub Pages dimatikan.
- CORS backend hanya mengizinkan link baru; workflow GitHub kini hanya memeriksa lint & build.
- Link memakai nama: **https://azkiah-safira-pythagoras.vercel.app**. Link lama GitHub Pages & `penerapan-pythagoras.vercel.app`
  membalas 404, dan salinan aplikasi di perangkat yang pernah membukanya dihapus otomatis (`sw-mati.js`).

## [2.3.1] · 10 November 2026
- Pemberitahuan **"Versi baru aplikasi sudah tersedia → Perbarui sekarang"** untuk aplikasi yang di-install di HP; cache service worker v4.

## [2.3] · 10 November 2026 — Soal disamakan dengan materi PDF
- Belajar mengikuti urutan & contoh PDF: kuadrat → akar → tabel kuadrat → segitiga siku-siku → sisi miring pada segitiga diputar;
  memilih rumus; Strategi 5 Langkah; panjang tangga 3–4–5, layang-layang 20–21–29, jarak terpendek 15–20–25, diagonal layar 21–28–35, tripel Pythagoras.
- Latihan berjenjang (angka → gambar → cerita) dengan konteks PDF; tripel yang sama dengan pre/post-test tidak dipakai lagi.
- Contoh Kalkulator = Contoh 1–3 PDF + diagonal layar. Pre-test/post-test tidak diubah (sudah sesuai indikator materi).

## [2.2] · 10 November 2026 — Aplikasi tersambung ke backend Python
- Kode siswa `8A-01` s.d. `8F-36` (216 kode) didaftarkan di tabel `siswa`; hanya kode terdaftar yang bisa masuk.
- Aplikasi memakai backend FastAPI di Vercel (`VITE_API_URL`): login dicek server, nilai tes dihitung di server.
- Kode dirapikan otomatis: `8a-1` → `8A-01`.
- Dokumen diselaraskan (backend Vercel), 24 screenshot, bukti percakapan AI diperbarui.

## [2.1] · 10 November 2026 — Fitur dari temuan wawancara
- **Cek prasyarat** kuadrat & akar (4 soal) sebelum Sesi 1; skor < 3 diarahkan ke bagian kuadrat & akar Sesi 1 (IL3).
- Latihan per soal: **1) Diketahui & Ditanya** (ketuk angka di soal, tentukan sisinya) → **2) tunjuk sisi miring** pada segitiga
  yang diputar/dicerminkan → **3) hitung** (EL1, IL1, IL2).
- **Petunjuk bertingkat** 5 tahap; bantuan **memudar** setelah 3 soal benar tanpa bantuan dan muncul lagi bila salah (GL3).
- **Cek kewajaran** sebelum jawaban dinilai (sisi miring harus terpanjang) + kalimat kewajaran di pembahasan (GL2).
- **Refleksi "Mengapa…?"** setiap soal ke-3, dengan alasan tertulis opsional (GL4).
- Data baru di tabel `aktivitas`: kolom `petunjuk` & `catatan`, jenis `prasyarat` & `refleksi`; analisis Python menampilkan
  petunjuk per soal (soal 1–5 vs 6+), refleksi benar, dan skor prasyarat. Animasi tidak diubah.

## [2.0] · 9 November 2026 — Coding (Langkah 4)
- **Backend Python + FastAPI** (`backend/`): masuk dengan kode siswa (token HMAC, batas percobaan), penilaian pre/post-test & Leppink di server,
  simpan hasil & aktivitas (kirim ulang aman), soal latihan berjenjang, rekap & ekspor CSV peneliti; 14 pengujian pytest; `render.yaml`.
- **React**: login **kode siswa** (`8A-07`) menggantikan nama + sekolah di menu Belajar, Latihan, dan Tes; penghubung API dengan cadangan ke Supabase langsung.
- **three.js**: ilustrasi 3D tangga–dinding yang bisa diputar, dengan segitiga siku-siku & label (biru = diketahui, merah muda = dicari); dimuat hanya saat dibuka.
- Tabel `siswa` di `supabase/schema.sql` untuk daftar kode siswa.
- Backend terpasang di **Vercel**: https://pythagoras-api.vercel.app (Render kini meminta kartu pembayaran untuk paket gratis).

## [2.0-rancangan] · 9 November 2026 — Revisi dosen
- Dokumen perancangan: prd, readme, agents, architecture, task, design, api.
- Wawancara kebutuhan Android (AI → pengembang): kuota HP siswa, PWA, kode siswa kelas + absen, 3D tangga–dinding, backend Render, animasi dipertahankan.
- Materi ajar PDF bab Teorema Pythagoras, subbab Penerapan Teorema Pythagoras dalam Menyelesaikan Masalah (11 halaman).
- Dokumen tambahan: testing, deploy, privasi, konten, panduan, changelog.
- Musik latar ceria dengan tombol nyala/mati (mengecil saat Bacakan, berhenti saat tes).

## [1.3] · 8 November 2026 — Penyempurnaan tampilan & instrumen
- Latihan menjadi **Pertemuan 4 (implementasi)**, tercatat ke database.
- Layar perayaan penuh saat benar, pesan semangat saat salah.
- Header halaman sekolah (gedung SMP, Siku, Raka, Nisa berdiri di rumput, bus sekolah), balon kata di atas karakter yang bicara.
- Latar belakang **Bawah Laut** di semua menu; hewan laut bisa diklik; kotak tembus pandang.
- Lembar tes cetak + input jawaban kertas di analisis Python; pilihan kelompok "Diajar langsung" dihapus dari aplikasi.
- Screenshot & bukti percakapan AI diperbarui; bukti AI bisa dibuka sebagai halaman web.

## [1.2] · 7 November 2026 — Tampilan & PWA
- Tema biru muda + pink, maskot Siku, siswa Raka & siswi Nisa, hewan, pelangi, prisma 3D.
- PWA: bisa di-install dan dipakai offline.
- Tombol **Bacakan** (narasi suara), pencatatan aktivitas belajar.
- Workflow agar Supabase tidak dijeda; kelas hanya Kelas 8.

## [1.1] · 7 November 2026 — Penelitian
- Materi 3 sesi berbasis teori beban kognitif.
- Pre-test, post-test, kuesioner Leppink; penyimpanan ke Supabase.
- Script Python analisis (N-gain, Leppink).

## [1.0] · 7 November 2026 — Awal
- Kalkulator teorema Pythagoras dengan langkah penyelesaian, latihan soal, README, deploy GitHub Pages.
