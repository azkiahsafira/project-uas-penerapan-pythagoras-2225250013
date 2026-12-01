# Analisis Data Penelitian (Python)

Desain uji coba: **2 siswa, 2 pertemuan**. Siswa 1 belajar dengan pendekatan **RMT tanpa aplikasi** (lembar cetak),
siswa 2 dengan pendekatan **RMT dan bantuan aplikasi PELITA**. Keduanya mengerjakan pre-test & post-test di setiap pertemuan (Mathematical
Literacy) dan Kuesioner Harian Cognitive Load di akhir kegiatan belajar setiap pertemuan. Semua script hanya memakai library bawaan Python 3.

| Script | Mengolah |
| --- | --- |
| [ekspor_jawaban_literasi.py](ekspor_jawaban_literasi.py) | mencetak jawaban uraian keempat tes dari aplikasi + rubrik, agar mudah dinilai |
| [analisis_literasi.py](analisis_literasi.py) | skor rubrik pre/post-test tiap pertemuan: total /12, nilai 0–100, N-gain per pertemuan & gabungan (/24), skor per indikator |
| [analisis.py](analisis.py) | Kuesioner Harian Cognitive Load (EL, IL, GL) Pertemuan 1 & 2, plus jejak belajar di aplikasi (`--aktivitas`) |

## Langkah

1. **Unduh data** dari Supabase: dashboard → proyek `penelitian-pythagoras` → **Table Editor** → tabel `hasil` → **Export → Export to CSV**
   (bisa juga dari tombol *Unduh semua hasil* di menu Tes). Lakukan juga untuk tabel `aktivitas`. Simpan di folder `analisis/`,
   misalnya `hasil.csv` dan `aktivitas.csv`.
2. **Pre-test & post-test Mathematical Literacy**
   - Siswa dengan aplikasi: `python ekspor_jawaban_literasi.py hasil.csv` → `lembar_penilaian_literasi.html` (soal + jawaban + rubrik)
     dan `skor_literasi.csv` (baris siswa sudah terisi, kolom skor kosong).
   - Siswa tanpa aplikasi: nilai keempat lembar kertas ([instrumen-cetak-literasi](../docs/instrumen-cetak-literasi) nomor 1–4)
     dengan [rubrik](../docs/instrumen-cetak-literasi/5-Rubrik-Penilaian-Mathematical-Literacy.pdf), lalu tambahkan barisnya ke `skor_literasi.csv`.
   - Format ([templat_skor_literasi.csv](templat_skor_literasi.csv)): `nama,kelompok,jenis,s1,s2`; `jenis` = `pretest1`,
     `posttest1`, `pretest2`, atau `posttest2`; `s1`, `s2` = skor soal 1 dan 2 pada tes itu (0–6).
   - Jalankan `python analisis_literasi.py skor_literasi.csv`.
3. **Kuesioner Harian Cognitive Load**
   - Siswa dengan aplikasi: datanya sudah ada di `hasil.csv` (jenis `beban1` = akhir Pertemuan 1, `beban2` = akhir Pertemuan 2).
   - Siswa tanpa aplikasi: salin [templat_kertas.csv](templat_kertas.csv) menjadi `data_kertas.csv`, hapus baris contoh, lalu
     isi satu baris per lembar kuesioner:

     | Kolom | Isi |
     | ----- | --- |
     | `jenis` | `beban1` (kuesioner akhir Pertemuan 1) atau `beban2` (akhir Pertemuan 2) |
     | `nama` | **kode siswa** (mis. `8A-01`), bukan nama asli |
     | `kelas`, `tanggal` | dari lembar |
     | `kelompok` | `Tanpa aplikasi (RMT)` |
     | `b1`–`b10` | angka 1–9 yang dicentang (butir 1–3 EL, 4–6 IL, 7–10 GL) |

   - Jalankan `python analisis.py hasil.csv --kertas data_kertas.csv --aktivitas aktivitas.csv`.
4. Hasil tampil di terminal dan tersimpan di folder `hasil_analisis/`:

   | File | Isi |
   | ---- | --- |
   | `rekap_mathematical_literacy.csv` | skor tiap soal, total, N-gain Pertemuan 1, Pertemuan 2, dan gabungan per siswa |
   | `grafik_mathematical_literacy.svg` | skor per indikator & pertemuan, pre vs post |
   | `rekap_siswa.csv` | EL/IL/GL Pertemuan 1, Pertemuan 2, rata-rata, dan perubahan P1 → P2 per siswa |
   | `grafik_beban.svg` | EL, IL, GL per siswa (rata-rata kedua pertemuan) |
   | `grafik_beban_pertemuan.svg` | EL, IL, GL Pertemuan 1 vs Pertemuan 2 per kelompok |
   | `rekap_langkah.csv`, `grafik_waktu_langkah.svg`, `grafik_salah_langkah.svg` | waktu & salah per langkah menu Belajar (dengan `--aktivitas`) |
   | `rekap_latihan.csv` | Latihan Soal Pertemuan 2: jumlah soal, benar, salah, lihat jawaban, rata-rata waktu (dengan `--aktivitas`) |

   File SVG bisa dibuka di browser, atau dimasukkan ke Word lewat **Insert → Pictures**.

Mau mencoba dulu dengan data contoh (fiktif)?

```bash
python analisis_literasi.py templat_skor_literasi.csv --keluaran contoh_hasil
python analisis.py contoh_data.csv --kertas templat_kertas.csv --aktivitas contoh_aktivitas.csv --keluaran contoh_hasil
```

Contoh keluarannya ada di folder [contoh_hasil/](contoh_hasil/).

## Yang dihitung

| Analisis | Rumus / aturan |
| -------- | -------------- |
| Skor Mathematical Literacy | per tes: jumlah skor rubrik 2 soal (maks. 12), nilai = skor ÷ 12 × 100; gabungan P1 + P2 maks. 24 |
| N-gain (Hake) | (nilai post − nilai pre) ÷ (100 − nilai pre), dihitung per pertemuan dan gabungan; ≥ 0,7 tinggi, 0,3–0,7 sedang, < 0,3 rendah |
| Cognitive load per pertemuan | rata-rata butir tiap komponen (EL = butir 1–3, IL = 4–6, GL = 7–10; skala usaha mental Paas 1–9) |
| Cognitive load keseluruhan | rata-rata Pertemuan 1 & 2, serta perubahan P2 − P1. Kategori: < 3,67 rendah, 3,67–6,33 sedang, ≥ 6,34 tinggi. Harapan: EL rendah, IL terkelola, GL tinggi |
| Perbandingan kelompok | RMT dengan aplikasi vs RMT tanpa aplikasi. Karena tiap kelompok 1 siswa, dibaca sebagai perbandingan dua kasus (deskriptif), bukan uji statistik |
| Proses belajar per langkah (aplikasi) | waktu tiap siswa dijumlah per langkah, lalu dirata-rata; jumlah salah, jawaban dibuka, pemakaian Bacakan; 3 langkah terlama & 3 langkah dengan salah terbanyak |

Setiap instrumen hanya bisa dikerjakan **satu kali** di aplikasi (backend menolak percobaan kedua). Jika data tetap berisi
isian ganda (mis. dari lembar kertas), yang dipakai yang **pertama**, dan script memberi PERINGATAN. Baris kelompok
`Uji coba peneliti` (kode demo) tidak ikut dianalisis.

## Catatan

- File CSV data asli **tidak ikut di-upload ke GitHub** (diatur di `.gitignore`). Simpan di laptop sendiri.
- Selalu pakai kode siswa, jangan nama asli.
