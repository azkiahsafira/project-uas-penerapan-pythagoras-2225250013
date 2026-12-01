"""
Analisis data penelitian "Penerapan Teorema Pythagoras" (PELITA).

Desain: 2 siswa, 2 pertemuan. Siswa 1 belajar dengan pendekatan RMT TANPA aplikasi (lembar cetak),
siswa 2 belajar dengan pendekatan RMT DENGAN aplikasi. Keduanya mengerjakan pre-test & post-test
Mathematical Literacy dan Kuesioner Harian Cognitive Load di akhir setiap pertemuan.

Script ini mengolah:
  1. Kuesioner Harian Cognitive Load (EL, IL, GL; skala Paas 1-9) di akhir Pertemuan 1 (beban1) dan
     Pertemuan 2 (beban2), perubahan P1 -> P2, rata-rata, dan perbandingan kelompok
  2. (opsional, --aktivitas) Waktu & jumlah salah per langkah materi, total waktu tiap sesi, serta hasil
     Latihan Soal Pertemuan 2, dari tabel `aktivitas` (hanya ada untuk siswa yang memakai aplikasi)

Pre-test & post-test Mathematical Literacy (uraian) dinilai dengan rubrik dan diolah oleh
analisis_literasi.py (lihat README.md).

Keluaran:
  - laporan di terminal
  - rekap_siswa.csv          (EL/IL/GL per pertemuan per siswa, bisa dibuka di Excel)
  - grafik_beban.svg         (EL, IL, GL per siswa, rata-rata Pertemuan 1 & 2)
  - grafik_beban_pertemuan.svg (EL, IL, GL Pertemuan 1 vs Pertemuan 2 per kelompok)

Cara pakai:
  python analisis.py data.csv
  python analisis.py data.csv --keluaran folder_hasil
  python analisis.py data.csv --aktivitas aktivitas.csv
  python analisis.py data.csv --kertas data_kertas.csv   (kuesioner lembar kertas, siswa tanpa aplikasi)

Hanya memakai library bawaan Python, tidak perlu install apa pun.
"""

import argparse
import csv
import os
import sys
from html import escape

NAMA_BEBAN = {
    "EL": "Extraneous load",
    "IL": "Intrinsic load",
    "GL": "Germane load",
}


# ---------------------------------------------------------------------------
# Membaca data
# ---------------------------------------------------------------------------
def ke_angka(teks):
    """Ubah teks menjadi float; koma dianggap titik desimal. None jika gagal."""
    if teks is None:
        return None
    teks = str(teks).strip().replace(",", ".")
    if teks == "":
        return None
    try:
        return float(teks)
    except ValueError:
        return None


def ambil(baris, *nama_kolom):
    """Ambil nilai kolom pertama yang ada (ekspor Supabase & aplikasi beda nama kolom)."""
    for nama in nama_kolom:
        if nama in baris and baris[nama] not in (None, ""):
            return baris[nama]
    return None


JENIS_KUESIONER = ("beban1", "beban2")  # Kuesioner Harian Cognitive Load, akhir Pertemuan 1 & 2
BUTIR_DIMENSI = {"EL": (0, 3), "IL": (3, 6), "GL": (6, 10)}  # b1-b3, b4-b6, b7-b10
DIMENSI = ("EL", "IL", "GL")
KELOMPOK_UJI = "Uji coba peneliti"  # kode demo/uji coba (alur.js); datanya tidak ikut dianalisis
KELOMPOK_KERTAS = "Tanpa aplikasi (RMT)"


def rata_bagian(xs):
    """Rata-rata butir satu dimensi; None bila ada butir kosong."""
    return round(sum(xs) / len(xs), 2) if xs and None not in xs else None


def baca_csv(path):
    """Baris kuesioner (beban1/beban2) dari ekspor tabel `hasil` Supabase atau tombol Unduh di menu Tes.
    Baris pre-test/post-test dilewati di sini (dinilai dengan rubrik, lihat analisis_literasi.py)."""
    # utf-8-sig agar BOM dari file ekspor aplikasi ikut terbaca dengan benar
    with open(path, encoding="utf-8-sig", newline="") as f:
        baris_baris = list(csv.DictReader(f))
    data = []
    for b in baris_baris:
        jenis = ambil(b, "jenis")
        if jenis not in JENIS_KUESIONER:
            continue
        data.append({
            "jenis": jenis,
            "nama": (ambil(b, "nama") or "").strip(),
            "kelas": ambil(b, "kelas") or "",
            "kelompok": ambil(b, "kelompok") or "",
            "selesai": ambil(b, "selesai", "waktu_selesai") or "",
            "durasi": ke_angka(ambil(b, "durasi_detik")),
            "IL": ke_angka(ambil(b, "il", "IL")),
            "EL": ke_angka(ambil(b, "el", "EL")),
            "GL": ke_angka(ambil(b, "gl", "GL")),
        })
    return data


def baca_kertas(path):
    """Baca Kuesioner Cognitive Load lembar kertas (templat_kertas.csv) untuk siswa yang belajar tanpa aplikasi.
    Kolom: jenis (beban1 = akhir Pertemuan 1, beban2 = akhir Pertemuan 2), nama (kode siswa), kelas, kelompok,
    tanggal, b1..b10 (angka 1-9 yang dicentang). Butir 1-3 = EL, 4-6 = IL, 7-10 = GL (urutan lembar dosen)."""
    with open(path, encoding="utf-8-sig", newline="") as f:
        baris_baris = list(csv.DictReader(f))
    data = []
    for b in baris_baris:
        jenis = (ambil(b, "jenis") or "").strip().lower().replace("-", "")
        if jenis not in JENIS_KUESIONER:
            continue
        skor = [ke_angka(ambil(b, f"b{i}")) for i in range(1, 11)]
        skor = [n if n is not None and 1 <= n <= 9 else None for n in skor]  # di luar 1-9 dianggap kosong
        d = {
            "jenis": jenis,
            "nama": (ambil(b, "nama") or "").strip(),
            "kelas": ambil(b, "kelas") or "8",
            "kelompok": ambil(b, "kelompok") or KELOMPOK_KERTAS,
            "selesai": ambil(b, "tanggal") or "",
            "durasi": None,
        }
        for dim, (awal, akhir) in BUTIR_DIMENSI.items():
            d[dim] = rata_bagian(skor[awal:akhir])
        data.append(d)
    return data


# ---------------------------------------------------------------------------
# Perhitungan
# ---------------------------------------------------------------------------
def kategori_beban(nilai):
    """Skala usaha mental Paas 1-9 dibagi tiga sama lebar: 1-3,66 rendah, 3,67-6,33 sedang (5 = sedang), 6,34-9 tinggi."""
    if nilai is None:
        return "-"
    if nilai < 3.67:
        return "rendah"
    if nilai < 6.34:
        return "sedang"
    return "tinggi"


def rata(nilai):
    nilai = [n for n in nilai if n is not None]
    return sum(nilai) / len(nilai) if nilai else None


def rekap_per_siswa(data):
    """Gabungkan kuesioner Pertemuan 1 & 2 per siswa. Bila satu kuesioner diisi lebih dari sekali, yang dipakai
    adalah yang PERTAMA."""
    siswa = {}
    peringatan = []
    for d in sorted(data, key=lambda x: x["selesai"]):
        s = siswa.setdefault(d["nama"].lower(), {"nama": d["nama"], "kelas": d["kelas"], "kelompok": d["kelompok"]})
        if d["jenis"] in s:
            peringatan.append(f"{d['nama']} mengisi {d['jenis']} lebih dari sekali; yang dipakai yang pertama.")
            continue
        s[d["jenis"]] = d
        s["kelas"] = d["kelas"] or s["kelas"]
        s["kelompok"] = d["kelompok"] or s["kelompok"]

    rekap = []
    for s in siswa.values():
        r = {"nama": s["nama"], "kelas": s["kelas"], "kelompok": s["kelompok"]}
        for no, jenis in enumerate(JENIS_KUESIONER, start=1):
            k = s.get(jenis)
            for dim in DIMENSI:
                r[f"{dim}{no}"] = k[dim] if k else None
        for dim in DIMENSI:  # rata-rata pertemuan yang sudah diisi & perubahan P1 -> P2
            ada = [r[f"{dim}{no}"] for no in (1, 2) if r[f"{dim}{no}"] is not None]
            r[dim] = round(sum(ada) / len(ada), 2) if ada else None
            r[f"{dim}_ubah"] = round(r[f"{dim}2"] - r[f"{dim}1"], 2) if len(ada) == 2 else None
        rekap.append(r)
    return rekap, peringatan


# ---------------------------------------------------------------------------
# Laporan terminal
# ---------------------------------------------------------------------------
def fmt(n, desimal=0):
    if n is None:
        return "-"
    return f"{n:.{desimal}f}"


def fmt_ubah(n):
    return "-" if n is None else f"{n:+.2f}"


def cetak_tabel(judul, kolom, baris):
    print(f"\n{judul}")
    lebar = [max(len(str(k)), *(len(str(b[i])) for b in baris)) if baris else len(str(k)) for i, k in enumerate(kolom)]
    garis = "-+-".join("-" * w for w in lebar)
    print(garis)
    print(" | ".join(str(k).ljust(w) for k, w in zip(kolom, lebar)))
    print(garis)
    for b in baris:
        print(" | ".join(str(v).ljust(w) for v, w in zip(b, lebar)))
    print(garis)


def laporan(rekap, peringatan):
    print("=" * 72)
    print("ANALISIS KUESIONER HARIAN COGNITIVE LOAD (skala Paas 1-9)")
    print(f"Jumlah siswa: {len(rekap)}")
    print("=" * 72)
    cetak_tabel(
        "1. PER PERTEMUAN (P1 = akhir Pertemuan 1, P2 = akhir Pertemuan 2)",
        ["Nama", "Kelompok", "EL P1", "EL P2", "IL P1", "IL P2", "GL P1", "GL P2"],
        [[r["nama"], r["kelompok"], *(fmt(r[f"{dim}{no}"], 2) for dim in DIMENSI for no in (1, 2))] for r in rekap],
    )
    cetak_tabel(
        "2. RATA-RATA KEDUA PERTEMUAN DAN PERUBAHAN P1 -> P2",
        ["Nama", "Kelompok", "EL", "IL", "GL", "Ubah EL", "Ubah IL", "Ubah GL"],
        [[r["nama"], r["kelompok"], *(f"{fmt(r[dim], 2)} ({kategori_beban(r[dim])})" for dim in DIMENSI),
          *(fmt_ubah(r[f"{dim}_ubah"]) for dim in DIMENSI)] for r in rekap],
    )
    print("   Harapan (Activation/Balance Model): EL serendah mungkin, IL dikelola, GL setinggi mungkin.")

    kelompok = sorted({r["kelompok"] for r in rekap if r["kelompok"]})
    if len(kelompok) > 1:
        cetak_tabel(
            "3. PERBANDINGAN KELOMPOK (rata-rata)",
            ["Kelompok", "Siswa", "EL P1", "EL P2", "IL P1", "IL P2", "GL P1", "GL P2"],
            [[k, len(rs := [r for r in rekap if r["kelompok"] == k]),
              *(fmt(rata(r[f"{dim}{no}"] for r in rs), 2) for dim in DIMENSI for no in (1, 2))] for k in kelompok],
        )
        print("   Dengan 1 siswa per kelompok, hasil dibaca sebagai perbandingan dua kasus (deskriptif), bukan uji statistik.")

    belum = [r["nama"] for r in rekap if r["EL1"] is None or r["EL2"] is None]
    if belum:
        print("\nCatatan: kuesioner Pertemuan 1 & 2 belum lengkap untuk: " + ", ".join(belum))
    for p in peringatan:
        print("PERINGATAN: " + p)


# ---------------------------------------------------------------------------
# Simpan rekap & grafik
# ---------------------------------------------------------------------------
def simpan_rekap_csv(rekap, path):
    kolom = ["nama", "kelas", "kelompok", "EL_P1", "IL_P1", "GL_P1", "EL_P2", "IL_P2", "GL_P2",
             "EL_rata", "IL_rata", "GL_rata", "EL_ubah", "IL_ubah", "GL_ubah"]
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(kolom)
        for r in rekap:
            w.writerow([r["nama"], r["kelas"], r["kelompok"], *(r[f"{dim}{no}"] for no in (1, 2) for dim in DIMENSI),
                        *(r[dim] for dim in DIMENSI), *(r[f"{dim}_ubah"] for dim in DIMENSI)])


def svg_batang(judul, label_grup, seri, nilai_maks, path, satuan=""):
    """
    Grafik batang berkelompok sederhana dalam format SVG.
    seri: list of (nama_seri, warna, [nilai per grup])
    """
    lebar_grup = max(120, 40 * len(seri) + 40)
    kiri, atas, tinggi_area = 60, 50, 260
    lebar_legenda = sum(30 + 7 * len(nama) for nama, _, _ in seri)
    lebar = max(kiri + lebar_grup * len(label_grup) + 30, kiri + lebar_legenda + 20)
    tinggi = atas + tinggi_area + 90
    bagian = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{lebar}" height="{tinggi}" '
        f'font-family="Segoe UI, Arial, sans-serif" font-size="12">',
        f'<rect width="100%" height="100%" fill="#ffffff"/>',
        f'<text x="{kiri}" y="24" font-size="15" font-weight="bold" fill="#1c1f2a">{escape(judul)}</text>',
    ]
    # garis bantu
    for k in range(6):
        nilai = nilai_maks * k / 5
        y = atas + tinggi_area - tinggi_area * k / 5
        bagian.append(f'<line x1="{kiri}" y1="{y:.1f}" x2="{lebar - 20}" y2="{y:.1f}" stroke="#e3e5ec"/>')
        bagian.append(f'<text x="{kiri - 8}" y="{y + 4:.1f}" text-anchor="end" fill="#5b6172">{nilai:g}{satuan}</text>')
    # batang
    lebar_batang = 28
    for g, label in enumerate(label_grup):
        x0 = kiri + g * lebar_grup + (lebar_grup - lebar_batang * len(seri) - 4 * (len(seri) - 1)) / 2
        for s, (_, warna, nilai) in enumerate(seri):
            v = nilai[g]
            x = x0 + s * (lebar_batang + 4)
            if v is None:
                bagian.append(f'<text x="{x + lebar_batang / 2:.1f}" y="{atas + tinggi_area - 4}" text-anchor="middle" fill="#9aa0b0">-</text>')
                continue
            h = tinggi_area * min(v, nilai_maks) / nilai_maks
            y = atas + tinggi_area - h
            bagian.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{lebar_batang}" height="{h:.1f}" rx="3" fill="{warna}"/>')
            bagian.append(f'<text x="{x + lebar_batang / 2:.1f}" y="{y - 4:.1f}" text-anchor="middle" fill="#1c1f2a">{v:g}</text>')
        bagian.append(
            f'<text x="{kiri + g * lebar_grup + lebar_grup / 2:.1f}" y="{atas + tinggi_area + 18}" '
            f'text-anchor="middle" fill="#1c1f2a">{escape(str(label))}</text>'
        )
    # legenda
    lx = kiri
    for nama, warna, _ in seri:
        bagian.append(f'<rect x="{lx}" y="{tinggi - 28}" width="12" height="12" rx="2" fill="{warna}"/>')
        bagian.append(f'<text x="{lx + 18}" y="{tinggi - 18}" fill="#1c1f2a">{escape(nama)}</text>')
        lx += 30 + 7 * len(nama)
    bagian.append("</svg>")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(bagian))


def simpan_grafik(rekap, folder):
    nama = [r["nama"] for r in rekap]
    svg_batang(
        "Cognitive Load, rata-rata Pertemuan 1 & 2 (skala 1-9)", nama,
        [("Extraneous (EL)", "#c4302b", [r["EL"] for r in rekap]),
         ("Intrinsic (IL)", "#e0a33a", [r["IL"] for r in rekap]),
         ("Germane (GL)", "#1e7a3c", [r["GL"] for r in rekap])],
        9, os.path.join(folder, "grafik_beban.svg"),
    )
    # per kelompok: Pertemuan 1 vs Pertemuan 2 untuk tiap komponen
    warna = [("#9aa6f0", "#4b5bdc"), ("#f6b3cf", "#db2777"), ("#a7e3c3", "#1e7a3c")]
    seri = []
    for k, kel in enumerate(sorted({r["kelompok"] or "-" for r in rekap})):
        rs = [r for r in rekap if (r["kelompok"] or "-") == kel]
        w1, w2 = warna[k % len(warna)]
        bulat = lambda v: None if v is None else round(v, 2)
        seri.append((f"{kel} - P1", w1, [bulat(rata(r[f"{dim}1"] for r in rs)) for dim in DIMENSI]))
        seri.append((f"{kel} - P2", w2, [bulat(rata(r[f"{dim}2"] for r in rs)) for dim in DIMENSI]))
    svg_batang("Cognitive Load per Pertemuan (skala 1-9)", list(DIMENSI), seri, 9,
               os.path.join(folder, "grafik_beban_pertemuan.svg"))


# ---------------------------------------------------------------------------
# Analisis proses belajar (tabel `aktivitas`): waktu & kesalahan per langkah
# ---------------------------------------------------------------------------
def baca_aktivitas(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        baris_baris = list(csv.DictReader(f))
    data = []
    for b in baris_baris:
        jenis = ambil(b, "jenis")
        if jenis not in ("langkah", "sesi", "latihan", "prasyarat", "refleksi"):
            continue
        data.append({
            "jenis": jenis,
            "nama": (ambil(b, "nama") or "").strip(),
            "kelompok": ambil(b, "kelompok") or "",
            "sesi": int(ke_angka(ambil(b, "sesi")) or 0),
            "langkah": int(ke_angka(ambil(b, "langkah")) or 0),
            "judul": ambil(b, "judul") or "",
            "durasi": ke_angka(ambil(b, "durasi_detik")) or 0,
            "salah": int(ke_angka(ambil(b, "salah")) or 0),
            "hasil": ambil(b, "hasil") or "",
            "dibacakan": int(ke_angka(ambil(b, "dibacakan")) or 0),
            "petunjuk": int(ke_angka(ambil(b, "petunjuk")) or 0),
            "catatan": ambil(b, "catatan") or "",
        })
    return data


def rekap_langkah(aktivitas):
    """Gabungkan per langkah: total waktu tiap siswa dijumlahkan dulu (bila langkah dibuka
    lebih dari sekali), lalu dirata-rata antarsiswa."""
    per_langkah = {}
    for a in aktivitas:
        if a["jenis"] != "langkah":
            continue
        kunci = (a["sesi"], a["langkah"])
        r = per_langkah.setdefault(kunci, {"judul": a["judul"], "siswa": {}})
        s = r["siswa"].setdefault(a["nama"].lower(), {"durasi": 0, "salah": 0, "dibuka": False, "dibacakan": 0})
        s["durasi"] += a["durasi"]
        s["salah"] += a["salah"]
        s["dibuka"] = s["dibuka"] or a["hasil"] == "dibuka"
        s["dibacakan"] += a["dibacakan"]
    hasil = []
    for (sesi, langkah), r in sorted(per_langkah.items()):
        siswa = list(r["siswa"].values())
        hasil.append({
            "sesi": sesi,
            "langkah": langkah,
            "judul": r["judul"],
            "siswa": len(siswa),
            "rata_detik": rata(s["durasi"] for s in siswa),
            "total_salah": sum(s["salah"] for s in siswa),
            "dibuka": sum(1 for s in siswa if s["dibuka"]),
            "dibacakan": sum(s["dibacakan"] for s in siswa),
        })
    return hasil


def laporan_aktivitas(aktivitas, langkah):
    cetak_tabel(
        "4. PROSES BELAJAR PER LANGKAH (menu Belajar)",
        ["Sesi", "Langkah", "Judul", "Siswa", "Rata-rata waktu", "Total salah", "Jawaban dibuka", "Dibacakan"],
        [
            [l["sesi"], l["langkah"], l["judul"][:34], l["siswa"], f"{fmt(l['rata_detik'])} dtk", l["total_salah"], l["dibuka"], f"{l['dibacakan']}x"]
            for l in langkah
        ],
    )
    print("   Jawaban dibuka = siswa salah 2 kali sehingga aplikasi menampilkan jawabannya.")
    print("   Dibacakan = berapa kali tombol \"Bacakan\" (narasi suara) dipakai di langkah itu.")

    per_sesi = {}
    for a in aktivitas:
        if a["jenis"] != "sesi":
            continue
        kunci = (a["nama"], a["sesi"])
        r = per_sesi.setdefault(kunci, {"durasi": 0, "salah": 0, "selesai": False, "keluar": 0})
        r["durasi"] += a["durasi"]
        r["salah"] += a["salah"]
        r["selesai"] = r["selesai"] or a["hasil"] == "selesai"
        r["keluar"] += 1 if a["hasil"] == "keluar" else 0
    cetak_tabel(
        "5. WAKTU BELAJAR PER SESI",
        ["Nama", "Sesi", "Total waktu", "Total salah", "Status", "Keluar di tengah"],
        [
            [nama, sesi, f"{fmt(r['durasi'] / 60, 1)} mnt", r["salah"], "selesai" if r["selesai"] else "belum selesai", f"{r['keluar']}x"]
            for (nama, sesi), r in sorted(per_sesi.items())
        ],
    )

    if langkah:
        terlama = sorted(langkah, key=lambda l: l["rata_detik"] or 0, reverse=True)[:3]
        tersulit = sorted(langkah, key=lambda l: (l["total_salah"], l["dibuka"]), reverse=True)[:3]
        print("\n   Langkah paling lama dipelajari:")
        for l in terlama:
            print(f"   - Sesi {l['sesi']} langkah {l['langkah']} ({l['judul']}): {fmt(l['rata_detik'])} detik")
        print("   Langkah dengan kesalahan terbanyak (indikasi intrinsic load tinggi):")
        for l in tersulit:
            print(f"   - Sesi {l['sesi']} langkah {l['langkah']} ({l['judul']}): {l['total_salah']} salah, {l['dibuka']} jawaban dibuka")


def rekap_latihan(aktivitas):
    """Rekap Latihan Soal Pertemuan 2 per siswa dari baris jenis 'latihan', ditambah
    jumlah petunjuk (GL3), refleksi (GL4), dan skor cek prasyarat (IL3)."""
    per_siswa = {}
    baru = lambda: {"soal": 0, "benar": 0, "salah": 0, "menyerah": 0, "durasi": [], "dibacakan": 0, "petunjuk": 0,
                    "petunjuk_awal": [], "petunjuk_akhir": [], "refleksi": 0, "refleksi_benar": 0, "prasyarat": {}}
    for a in aktivitas:
        if a["jenis"] == "refleksi":
            r = per_siswa.setdefault(a["nama"], baru())
            r["refleksi"] += 1
            r["refleksi_benar"] += a["hasil"] == "benar"
            continue
        if a["jenis"] == "prasyarat":
            # nomor soal 1-4; bila cek diulang, yang tercatat terakhir dipakai
            per_siswa.setdefault(a["nama"], baru())["prasyarat"][a["langkah"]] = a["hasil"] == "benar"
            continue
        if a["jenis"] != "latihan":
            continue
        r = per_siswa.setdefault(a["nama"], baru())
        r["soal"] += 1
        r["petunjuk"] += a["petunjuk"]
        (r["petunjuk_awal"] if a["langkah"] <= 5 else r["petunjuk_akhir"]).append(a["petunjuk"])
        r[a["hasil"] if a["hasil"] in ("benar", "salah", "menyerah") else "salah"] += 1
        r["durasi"].append(a["durasi"])
        r["dibacakan"] += a["dibacakan"]
    hasil = []
    for nama, r in sorted(per_siswa.items()):
        hasil.append({
            "nama": nama,
            "soal": r["soal"],
            "benar": r["benar"],
            "salah": r["salah"],
            "menyerah": r["menyerah"],
            "persen": 100 * r["benar"] / r["soal"] if r["soal"] else None,
            "rata_detik": rata(r["durasi"]),
            "dibacakan": r["dibacakan"],
            "petunjuk": r["petunjuk"],
            "petunjuk_awal": rata(r["petunjuk_awal"]),
            "petunjuk_akhir": rata(r["petunjuk_akhir"]),
            "refleksi": f"{r['refleksi_benar']}/{r['refleksi']}" if r["refleksi"] else "-",
            "prasyarat": f"{sum(r['prasyarat'].values())}/{len(r['prasyarat'])}" if r["prasyarat"] else "-",
        })
    return hasil


def laporan_latihan(latihan):
    if not latihan:
        print("\n6. LATIHAN SOAL PERTEMUAN 2: belum ada data.")
        return
    cetak_tabel(
        "6. LATIHAN SOAL PERTEMUAN 2 (menu Latihan Soal)",
        ["Nama", "Soal", "Benar", "Salah", "Lihat jawaban", "% benar", "Rata-rata waktu/soal", "Dibacakan",
         "Petunjuk", "Petunjuk/soal 1-5", "Petunjuk/soal 6+", "Refleksi benar", "Prasyarat"],
        [
            [l["nama"], l["soal"], l["benar"], l["salah"], l["menyerah"], f"{fmt(l['persen'])}%", f"{fmt(l['rata_detik'])} dtk", f"{l['dibacakan']}x",
             l["petunjuk"], fmt(l["petunjuk_awal"], 1), fmt(l["petunjuk_akhir"], 1), l["refleksi"], l["prasyarat"]]
            for l in latihan
        ],
    )
    print("   Lihat jawaban = siswa menekan \"Lihat jawaban\" tanpa menjawab. Target Pertemuan 2: minimal 5 soal.")
    print("   Petunjuk/soal yang menurun dari soal 1-5 ke soal 6+ menandakan bantuan berhasil dipudarkan (GL3).")


def simpan_latihan(latihan, folder):
    with open(os.path.join(folder, "rekap_latihan.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["nama", "jumlah_soal", "benar", "salah", "lihat_jawaban", "persen_benar", "rata_rata_detik", "dibacakan",
                    "petunjuk", "petunjuk_per_soal_1_5", "petunjuk_per_soal_6_dst", "refleksi_benar", "prasyarat"])
        for l in latihan:
            w.writerow([l["nama"], l["soal"], l["benar"], l["salah"], l["menyerah"],
                        None if l["persen"] is None else round(l["persen"], 1),
                        None if l["rata_detik"] is None else round(l["rata_detik"], 1), l["dibacakan"], l["petunjuk"],
                        None if l["petunjuk_awal"] is None else round(l["petunjuk_awal"], 2),
                        None if l["petunjuk_akhir"] is None else round(l["petunjuk_akhir"], 2), l["refleksi"], l["prasyarat"]])


def simpan_aktivitas(langkah, folder):
    with open(os.path.join(folder, "rekap_langkah.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sesi", "langkah", "judul", "jumlah_siswa", "rata_rata_detik", "total_salah", "jawaban_dibuka", "dibacakan"])
        for l in langkah:
            w.writerow([l["sesi"], l["langkah"], l["judul"], l["siswa"],
                        None if l["rata_detik"] is None else round(l["rata_detik"], 1), l["total_salah"], l["dibuka"], l["dibacakan"]])
    label = [f"S{l['sesi']}-L{l['langkah']}" for l in langkah]
    waktu = [None if l["rata_detik"] is None else round(l["rata_detik"]) for l in langkah]
    salah = [l["total_salah"] for l in langkah]
    svg_batang(
        "Rata-rata Waktu per Langkah (detik)", label,
        [("Waktu (detik)", "#5fb4ff", waktu)],
        max([w for w in waktu if w is not None] + [10]), os.path.join(folder, "grafik_waktu_langkah.svg"),
    )
    svg_batang(
        "Jumlah Jawaban Salah per Langkah", label,
        [("Salah", "#f472b6", salah)],
        max(salah + [3]), os.path.join(folder, "grafik_salah_langkah.svg"),
    )


def main():
    parser = argparse.ArgumentParser(description="Analisis Kuesioner Harian Cognitive Load & proses belajar (PELITA)")
    parser.add_argument("csv", help="file CSV ekspor tabel hasil dari Supabase atau dari menu Tes")
    parser.add_argument("--keluaran", default="hasil_analisis", help="folder untuk rekap CSV dan grafik")
    parser.add_argument("--aktivitas", help="(opsional) file CSV ekspor tabel aktivitas dari Supabase")
    parser.add_argument("--kertas", help="(opsional) file CSV kuesioner lembar kertas (lihat templat_kertas.csv)")
    args = parser.parse_args()

    if not os.path.exists(args.csv):
        sys.exit(f"File tidak ditemukan: {args.csv}")

    data = baca_csv(args.csv)
    if args.kertas:
        if not os.path.exists(args.kertas):
            sys.exit(f"File tidak ditemukan: {args.kertas}")
        data += baca_kertas(args.kertas)
    uji = [d for d in data if d["kelompok"] == KELOMPOK_UJI]
    data = [d for d in data if d["kelompok"] != KELOMPOK_UJI]
    if uji:
        print(f"Catatan: {len(uji)} baris kelompok '{KELOMPOK_UJI}' (demo/uji coba) tidak ikut dianalisis.")
    print("Catatan: pre-test & post-test Mathematical Literacy dinilai dengan rubrik; olah dengan "
          "ekspor_jawaban_literasi.py lalu analisis_literasi.py.")
    if not data:
        sys.exit("Tidak ada data Kuesioner Harian (beban1/beban2) di file tersebut.")

    rekap, peringatan = rekap_per_siswa(data)
    laporan(rekap, peringatan)

    os.makedirs(args.keluaran, exist_ok=True)
    simpan_rekap_csv(rekap, os.path.join(args.keluaran, "rekap_siswa.csv"))
    simpan_grafik(rekap, args.keluaran)
    berkas = ["rekap_siswa.csv", "grafik_beban.svg", "grafik_beban_pertemuan.svg"]

    if args.aktivitas:
        if not os.path.exists(args.aktivitas):
            sys.exit(f"File tidak ditemukan: {args.aktivitas}")
        aktivitas = [a for a in baca_aktivitas(args.aktivitas) if a["kelompok"] != KELOMPOK_UJI]
        langkah = rekap_langkah(aktivitas)
        laporan_aktivitas(aktivitas, langkah)
        simpan_aktivitas(langkah, args.keluaran)
        latihan = rekap_latihan(aktivitas)
        laporan_latihan(latihan)
        simpan_latihan(latihan, args.keluaran)
        berkas += ["rekap_langkah.csv", "grafik_waktu_langkah.svg", "grafik_salah_langkah.svg", "rekap_latihan.csv"]

    print(f"\nFile tersimpan di folder '{args.keluaran}': " + ", ".join(berkas))


if __name__ == "__main__":
    # Agar karakter seperti ² dan − tampil benar di terminal Windows
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
