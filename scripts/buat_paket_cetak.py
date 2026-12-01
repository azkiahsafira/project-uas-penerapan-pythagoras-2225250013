"""Menyusun folder PAKET CETAK untuk siswa yang belajar dengan pendekatan RMT TANPA aplikasi.

Folder disusun dari sudut pandang mahasiswa yang mengajar & menguji:
  0 Petunjuk - baca dulu.html/.pdf            cara memakai folder ini (tiap pertemuan: pre-test, belajar, kuesioner, post-test)
  1 Pertemuan 1 - dibagikan ke siswa/        dicetak, dikerjakan siswa di Pertemuan 1
  2 Pertemuan 2 - dibagikan ke siswa/        dicetak, dikerjakan siswa di Pertemuan 2
  3 Pegangan saya - jangan dibagikan/        panduan mengajar, kunci jawaban, rubrik penilaian

Semua PDF diambil dari docs/ (dibuat dari isi aplikasi), jadi jalankan dulu pembuat bahan cetak lainnya.
Pemakaian:  python scripts/buat_paket_cetak.py "<folder tujuan>"
Lalu cetak "0 Petunjuk - baca dulu.html" ke PDF (Edge/Chrome → Print → Save as PDF).
"""
import os
import shutil
import sys
from html import escape

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(AKAR, "docs")

P1 = "1 Pertemuan 1 - dibagikan ke siswa"
P2 = "2 Pertemuan 2 - dibagikan ke siswa"
SAYA = "3 Pegangan saya - jangan dibagikan"

# (folder, nama berkas di paket, sumber di docs/)
BERKAS = [
    (P1, "1 Pre-test Pertemuan 1.pdf", "instrumen-cetak-literasi/1-Pre-test-Pertemuan-1.pdf"),
    (P1, "2 LKPD Sesi 1 (diawali Cek Prasyarat).pdf", "pembelajaran-tanpa-aplikasi/1-LKPD-Sesi-1-Pertemuan-1.pdf"),
    (P1, "3 LKPD Sesi 2.pdf", "pembelajaran-tanpa-aplikasi/2-LKPD-Sesi-2-Pertemuan-1.pdf"),
    (P1, "4 Kuesioner Cognitive Load Pertemuan 1.pdf", "instrumen-cetak/3-Kuesioner-Cognitive-Load-Pertemuan-1.pdf"),
    (P1, "5 Post-test Pertemuan 1.pdf", "instrumen-cetak-literasi/2-Post-test-Pertemuan-1.pdf"),
    (P2, "1 Pre-test Pertemuan 2.pdf", "instrumen-cetak-literasi/3-Pre-test-Pertemuan-2.pdf"),
    (P2, "2 LKPD Sesi 3.pdf", "pembelajaran-tanpa-aplikasi/3-LKPD-Sesi-3-Pertemuan-2.pdf"),
    (P2, "3 Latihan Soal.pdf", "latihan-cetak/1-Lembar-Latihan-Pertemuan-2.pdf"),
    (P2, "4 Kuesioner Cognitive Load Pertemuan 2.pdf", "instrumen-cetak/4-Kuesioner-Cognitive-Load-Pertemuan-2.pdf"),
    (P2, "5 Post-test Pertemuan 2.pdf", "instrumen-cetak-literasi/4-Post-test-Pertemuan-2.pdf"),
    (SAYA, "1 Modul Ajar RMT (panduan cara mengajar).pdf", "pembelajaran-tanpa-aplikasi/0-Modul-Ajar-RMT-Teorema-Pythagoras.pdf"),
    (SAYA, "2 Kunci Jawaban LKPD Sesi 1-3.pdf", "pembelajaran-tanpa-aplikasi/4-Kunci-Jawaban-LKPD.pdf"),
    (SAYA, "3 Kunci Jawaban Latihan Soal.pdf", "latihan-cetak/2-Kunci-Latihan-Pertemuan-2.pdf"),
    (SAYA, "4 Rubrik Nilai Pre-test & Post-test.pdf", "instrumen-cetak-literasi/5-Rubrik-Penilaian-Mathematical-Literacy.pdf"),
    (SAYA, "5 Materi Ringkas (bacaan tambahan).pdf", "materi/Materi-Teorema-Pythagoras.pdf"),
]

# Urutan kegiatan: (lembar, yang dikerjakan siswa, yang Anda lakukan, waktu)
LANGKAH = {
    1: [
        ("1 Pre-test P1", "Mengerjakan 2 soal sendiri, tanpa bantuan.",
         "Bagikan, tunggu sampai selesai, kumpulkan. Jangan dibantu dan jangan diajari dulu.", "15 menit"),
        ("2 LKPD Sesi 1", "Mengerjakan Cek Prasyarat di halaman pertama, lalu LKPD Sesi 1.",
         "Mengajar mengikuti Modul Ajar bagian Sesi 1. Cocokkan jawaban siswa dengan Kunci LKPD.", "40 menit"),
        ("3 LKPD Sesi 2", "Mengerjakan LKPD Sesi 2.",
         "Mengajar mengikuti Modul Ajar bagian Sesi 2. Cocokkan dengan Kunci LKPD.", "35 menit"),
        ("4 Kuesioner P1", "Mencentang angka 1–9 untuk 10 pertanyaan.",
         "Bagikan setelah Sesi 2, kumpulkan. Tidak dinilai benar/salah.", "10 menit"),
        ("5 Post-test P1", "Mengerjakan 2 soal yang SAMA dengan Pre-test P1, sendiri.",
         "Bagikan paling akhir, kumpulkan. Jangan dibantu.", "15 menit"),
    ],
    2: [
        ("1 Pre-test P2", "Mengerjakan 2 soal baru (berbeda dari Pertemuan 1), sendiri.",
         "Bagikan di awal, kumpulkan. Jangan dibantu.", "15 menit"),
        ("2 LKPD Sesi 3", "Mengerjakan LKPD Sesi 3 (soal cerita).",
         "Ulas singkat Sesi 1–2, lalu mengajar mengikuti Modul Ajar bagian Sesi 3.", "40 menit"),
        ("3 Latihan Soal", "Mengerjakan minimal 5 soal latihan.",
         "Dampingi dengan petunjuk bertingkat (lihat Modul Ajar). Periksa dengan Kunci Latihan.", "30 menit"),
        ("4 Kuesioner P2", "Mencentang angka 1–9 untuk 10 pertanyaan.",
         "Bagikan setelah latihan, kumpulkan.", "10 menit"),
        ("5 Post-test P2", "Mengerjakan 2 soal yang SAMA dengan Pre-test P2, sendiri.",
         "Bagikan paling akhir, kumpulkan. Jangan dibantu.", "15 menit"),
    ],
}


def tabel_langkah(no):
    baris = "".join(f"<tr><td><b>{escape(l)}</b></td><td>{escape(s)}</td><td>{escape(a)}</td><td>{w}</td></tr>"
                    for l, s, a, w in LANGKAH[no])
    return ('<table><tr><th style="width:20%">Lembar (urut)</th><th>Yang dikerjakan siswa</th>'
            f'<th>Yang Anda lakukan</th><th style="width:11%">Waktu</th></tr>{baris}</table>')


def petunjuk_html():
    isi_folder = "".join(
        f"<tr><td><b>{escape(f)}</b></td><td>{ket}</td><td>"
        + "<br>".join(escape(n) for g, n, _ in BERKAS if g == f) + "</td></tr>"
        for f, ket in [(P1, "<b>Dicetak & dibagikan ke siswa.</b> Dikerjakan siswa di Pertemuan 1."),
                       (P2, "<b>Dicetak & dibagikan ke siswa.</b> Dikerjakan siswa di Pertemuan 2."),
                       (SAYA, "<b>Untuk Anda sendiri, jangan dibagikan ke siswa.</b> Cara mengajar, kunci jawaban, "
                              "dan cara menilai.")])
    return f"""<!doctype html><html lang="id"><head><meta charset="utf-8"><title>Petunjuk Folder Bahan Cetak</title><style>
@page {{ size: A4; margin: 14mm; }}
body {{ font-family: 'Segoe UI', Arial, sans-serif; color: #1d2a4d; font-size: 10.5pt; line-height: 1.45; margin: 0; }}
.kepala {{ border: 2px solid #7cc3ff; border-radius: 12px; padding: 10px 14px; background: #f3f9ff; margin-bottom: 10px; }}
h1 {{ margin: 0 0 4px; font-size: 16pt; }} h2 {{ font-size: 12.5pt; margin: 14px 0 6px; color: #c2185b; }}
table {{ border-collapse: collapse; width: 100%; font-size: 9.5pt; margin-bottom: 6px; }}
th, td {{ border: 1px solid #b7c3dc; padding: 5px 6px; vertical-align: top; text-align: left; }}
th {{ background: #eef6ff; }} .catatan {{ background: #fff5fa; border-left: 4px solid #f9a8d4; padding: 6px 10px; }}
ul {{ margin: 4px 0; padding-left: 18px; }}
</style></head><body>
<div class="kepala"><h1>Petunjuk Folder Bahan Cetak · PELITA</h1>
<div>Uji coba pembelajaran Teorema Pythagoras dengan pendekatan RMT · 2 pertemuan · setiap pertemuan: pre-test → belajar →
kuesioner → post-test · Azkiah Safira (2225250013)</div></div>

<div class="catatan">Folder ini untuk <b>siswa yang belajar TANPA aplikasi</b>. Anda (mahasiswa) yang mengajar dan
menguji siswa itu. Siswa yang belajar <b>dengan aplikasi PELITA</b> tidak memakai kertas ini; ia mengerjakan pre-test,
materi, latihan, kuesioner, dan post-test yang <b>sama isinya</b> di aplikasi.</div>

<h2>1. Isi folder</h2>
<table><tr><th style="width:28%">Folder</th><th style="width:30%">Untuk siapa</th><th>Isi</th></tr>{isi_folder}</table>
<ul><li>Cetak <b>1 lembar per siswa</b> untuk setiap file di folder 1 dan 2 (siswa tanpa aplikasi hanya 1 orang).</li>
<li>Folder 3 boleh dibaca di laptop saja; cetak bila perlu.</li>
<li>Di semua lembar, siswa menulis <b>kode siswa</b> (mis. 8A-01), bukan nama, dan mencentang kelompok
"RMT tanpa aplikasi".</li></ul>

<h2>2. Pertemuan 1 (3 × 40 menit)</h2>{tabel_langkah(1)}
<h2>3. Pertemuan 2 (3 × 40 menit)</h2>{tabel_langkah(2)}

<h2>4. Setelah kedua pertemuan selesai</h2>
<ul><li><b>Nilai keempat tes</b> (pre &amp; post Pertemuan 1, pre &amp; post Pertemuan 2) memakai <i>4 Rubrik Nilai Pre-test &amp; Post-test</i>
(skor tiap soal 0–6, total 12 per tes). Tulis skornya di tabel rekap pada halaman terakhir rubrik, lalu hitung nilai dan
N-gain tiap pertemuan.</li>
<li><b>Kuesioner Pertemuan 1 &amp; 2</b> tidak dinilai benar/salah: rata-ratakan angka butir 1–3 (EL), 4–6 (IL), dan 7–10 (GL).
Bisa dihitung otomatis dengan <code>analisis/analisis.py</code> (lihat analisis/README.md di GitHub).</li>
<li>Bandingkan hasilnya dengan siswa yang memakai aplikasi (datanya ada di Supabase).</li></ul>
</body></html>"""


def main():
    tujuan = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(AKAR), "Bahan Ajar PELITA (Tanpa Aplikasi)")
    for folder in (P1, P2, SAYA):
        os.makedirs(os.path.join(tujuan, folder), exist_ok=True)
    for folder, nama, sumber in BERKAS:
        shutil.copyfile(os.path.join(DOCS, sumber), os.path.join(tujuan, folder, nama))
    with open(os.path.join(tujuan, "0 Petunjuk - baca dulu.html"), "w", encoding="utf-8") as f:
        f.write(petunjuk_html())
    print("paket tersusun di:", tujuan)


if __name__ == "__main__":
    main()
