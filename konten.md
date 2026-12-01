# konten.md — Spesifikasi Isi Pembelajaran

| | |
| --- | --- |
| Jenjang | SMP kelas VIII |
| Bab | **Teorema Pythagoras** |
| Subbab | **Penerapan Teorema Pythagoras dalam Menyelesaikan Masalah** |
| Kemampuan sasaran | **Literasi matematis** |
| Bahasa | Bahasa Indonesia, kalimat pendek, satu ide per layar |

## 1. Tujuan pembelajaran
1. Menghitung kuadrat dan akar kuadrat (prasyarat).
2. Menunjukkan sisi miring segitiga siku-siku pada berbagai posisi.
3. Menuliskan teorema Pythagoras dan memilih bentuk rumus sesuai sisi yang dicari.
4. Menyelesaikan masalah sehari-hari dengan teorema Pythagoras.
5. Memeriksa kewajaran jawaban dalam konteks masalah.

## 2. Indikator literasi matematis
| Proses | Indikator | Contoh kegiatan |
| --- | --- | --- |
| **Merumuskan** | mengubah situasi nyata menjadi segitiga siku-siku, menuliskan Diketahui–Ditanya | menggambar tangga–dinding sebagai segitiga |
| **Menerapkan** | memilih rumus yang tepat dan menghitung | b² = c² − a² untuk tinggi layang-layang |
| **Menafsirkan** | menjelaskan arti hasil & memeriksa kewajarannya | "jalan memotong lebih hemat 10 m" |

## 3. Peta isi
| Isi | Aplikasi | Materi PDF | Temuan wawancara |
| --- | --- | --- | --- |
| Kuadrat & akar kuadrat | Sesi 1 | Bagian 1 | IL3 |
| Segitiga siku-siku & sisi miring | Sesi 1 | Bagian 2 | IL1 |
| Teorema Pythagoras (pola luas 9 + 16 = 25) | Sesi 2 | Bagian 3 | IL2, GL1 |
| Mencari sisi miring & sisi siku-siku | Sesi 2, Kalkulator | Bagian 3 | IL2 |
| Strategi 5 langkah soal cerita | Sesi 3 | Bagian 4 | EL1, EL5, GL3 |
| Penerapan sehari-hari | Sesi 3, Latihan (Pertemuan 2) | Bagian 5, Latihan | IL4, GL5 |

## 4. Konteks masalah yang dipakai
Sama dengan materi PDF (Bagian 5 "Pola yang sama, cerita berbeda"): tangga–dinding, benang layang-layang, jarak berjalan,
perahu berlayar, diagonal layar (laptop, TV, monitor), kawat penopang tiang bendera, dan diagonal taman.

Latihan Soal Pertemuan 2 berjenjang seperti "Latihan Berjenjang" di PDF: soal 1–3 **angka langsung**, soal 4–6 **dengan gambar**
(segitiga diputar), soal 7 dst. **soal cerita**. Contoh soal di Kalkulator = Contoh 1–3 PDF (panjang tangga 3–4–5,
tinggi layang-layang 20–21–29, jarak terpendek 15–20–25) + diagonal layar.

Siswa RMT tanpa aplikasi mengerjakan [lembar latihan Pertemuan 2](docs/latihan-cetak) dengan jenjang & konteks yang sama
(4 angka langsung, 4 dengan gambar diputar, 4 soal cerita), angka baru yang tidak ada di materi PDF maupun soal pre/post-test.

## 5. Aturan menulis soal
- Angka memakai **tripel Pythagoras** agar hasil bilangan bulat (3–4–5, 5–12–13, 8–15–17, 7–24–25, 20–21–29, 9–40–41 dan kelipatannya).
- Satuan selalu ditulis (cm, m, km, inci) dan masuk akal untuk konteksnya.
- Kalimat ≤ 2 kalimat untuk soal tingkat 1–2; soal cerita tingkat 3 boleh 2–3 kalimat.
- Kalimat pertanyaan jelas menyebut **apa yang dicari**.
- **Soal latihan & materi tidak boleh memakai angka/konteks yang sama dengan soal pre-test/post-test** ([src/data/soal-literasi.json](src/data/soal-literasi.json)).

## 6. Bank soal latihan (berjenjang)
| Tingkat | Bentuk | Contoh |
| --- | --- | --- |
| 1 | angka langsung | a = 15, b = 20, c = ? |
| 2 | gambar segitiga (diputar/dicerminkan) | tentukan sisi miring, lalu hitung |
| 3 | soal cerita | tiang bendera & kawat penopang |

Target: ≥ 10 soal per tingkat. Soal tingkat 3 di aplikasi dibuat acak dari tripel × konteks ([src/Latihan.jsx](src/Latihan.jsx)).

## 7. Instrumen penelitian
- **Pre-test & post-test Mathematical Literacy di setiap pertemuan**: 2 soal uraian per pertemuan (pre = post dalam satu pertemuan), dinilai dengan rubrik ([src/data/soal-literasi.json](src/data/soal-literasi.json)); versi cetak di [docs/instrumen-cetak-literasi](docs/instrumen-cetak-literasi).
- **Kuesioner Harian Cognitive Load** (lembar dosen): 10 butir usaha mental skala Paas 1–9 (EL 3, IL 3, GL 4), diisi di akhir Pertemuan 1 dan Pertemuan 2.
- Kunci jawaban harus sama di `src/tes.js`, `analisis/analisis.py`, dan lembar kunci cetak.

## 8. Sumber
- Buku siswa matematika kelas VIII, bab Teorema Pythagoras.
- Leppink, J., dkk. (2013). Development of an instrument for measuring different types of cognitive load. *Behavior Research Methods*, 45, 1058–1072.
- Pedoman wawancara Cognitive Load (ADDIE) dan temuan informan S01 (simulasi).
