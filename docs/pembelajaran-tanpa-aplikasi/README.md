# Pembelajaran tanpa aplikasi (model RMT)

Bahan cetak untuk siswa yang belajar dengan **pendekatan RMT tanpa aplikasi** (uji coba 2 siswa: satu tanpa aplikasi, satu dengan aplikasi PELITA), isinya sama dengan menu Belajar di aplikasi PELITA dan
mengikuti model **Rigorous Mathematical Thinking** (Kinard & Kozulin, 2008): Fase I Pengembangan Kognitif, Fase II Konten
sebagai Proses, Fase III Latihan Konstruksi Konseptual.

Penelitian berlangsung **2 pertemuan**, sama dengan kelompok yang memakai aplikasi:

| Pertemuan | Urutan kegiatan |
| --- | --- |
| **Pertemuan 1** | **Pre-test P1** → cek prasyarat → Sesi 1 → Sesi 2 → **Kuesioner Cognitive Load P1** → **Post-test P1** |
| **Pertemuan 2** | **Pre-test P2** → Sesi 3 → Latihan Soal (minimal 5 soal) → **Kuesioner Cognitive Load P2** → **Post-test P2** |

| Berkas | Untuk | Isi |
| --- | --- | --- |
| [0-Modul-Ajar-RMT-Teorema-Pythagoras.pdf](0-Modul-Ajar-RMT-Teorema-Pythagoras.pdf) | Mahasiswa (pengajar) | Model RMT (3 fase, 6 langkah), kriteria mediasi MLE, alur & langkah pembelajaran Pertemuan 1–2, asesmen |
| [1-LKPD-Sesi-1-Pertemuan-1.pdf](1-LKPD-Sesi-1-Pertemuan-1.pdf) | Siswa | Cek prasyarat, lalu Sesi 1: kuadrat, akar, dan segitiga siku-siku |
| [2-LKPD-Sesi-2-Pertemuan-1.pdf](2-LKPD-Sesi-2-Pertemuan-1.pdf) | Siswa | Sesi 2: teorema Pythagoras |
| [3-LKPD-Sesi-3-Pertemuan-2.pdf](3-LKPD-Sesi-3-Pertemuan-2.pdf) | Siswa | Sesi 3: soal cerita sehari-hari |
| [4-Kunci-Jawaban-LKPD.pdf](4-Kunci-Jawaban-LKPD.pdf) | Mahasiswa (pengajar) | Kunci & penjelasan LKPD Sesi 1–3 |
| [../latihan-cetak](../latihan-cetak) | Siswa & mahasiswa | Latihan Soal Pertemuan 2 (Fase III) dan kuncinya |
| [../instrumen-cetak](../instrumen-cetak) | Siswa | Kuesioner Cognitive Load Pertemuan 1 dan Pertemuan 2 |
| [../instrumen-cetak-literasi](../instrumen-cetak-literasi) | Siswa & mahasiswa | Pre-test & post-test Pertemuan 1 (no. 1–2) dan Pertemuan 2 (no. 3–4), 5-Rubrik + tabel rekap skor |
| [../materi/Materi-Teorema-Pythagoras.pdf](../materi/Materi-Teorema-Pythagoras.pdf) | Siswa | Materi ringkas |

**Paket siap cetak per pertemuan** (folder untuk mahasiswa yang mengajar & menguji: *1 Pertemuan 1 - dibagikan ke siswa*,
*2 Pertemuan 2 - dibagikan ke siswa*, *3 Pegangan saya - jangan dibagikan*, plus *0 Petunjuk - baca dulu*):
`python scripts/buat_paket_cetak.py "<folder tujuan>"`.

Membuat ulang (setelah materi di `src/materi.js` diubah): `python scripts/buat_modul_rmt.py`, lalu cetak tiap HTML ke PDF.
