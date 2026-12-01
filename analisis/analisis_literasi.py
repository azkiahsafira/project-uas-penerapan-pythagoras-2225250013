"""
Analisis tes Mathematical Literacy per pertemuan (soal uraian dari kisi-kisi dosen).

Desain: SETIAP pertemuan punya pre-test dan post-test sendiri (soal pre = soal post dalam satu pertemuan):
  Pertemuan 1 (Sesi 1-2): 2 soal  -> jenis pretest1 / posttest1
  Pertemuan 2 (Sesi 3)  : 2 soal  -> jenis pretest2 / posttest2
Soal tiap pertemuan & indikatornya dibaca dari scripts/kisi-literasi.json (kolom "pertemuan").

Jawaban uraian dinilai MANUAL dengan rubrik (docs/instrumen-cetak-literasi/5-Rubrik-...pdf), lalu skor tiap soal (0-6)
diketik ke CSV dengan format templat_skor_literasi.csv:

    nama,kelompok,jenis,s1,s2
    8A-01,Belajar dengan aplikasi,pretest1,2,1

  nama      : kode siswa (jangan nama asli)
  kelompok  : "Belajar dengan aplikasi" atau "Tanpa aplikasi (RMT)"
  jenis     : pretest1, posttest1, pretest2, atau posttest2
  s1, s2    : skor soal 1 dan soal 2 pada tes pertemuan itu, masing-masing 0-6 (maks 12 per tes)

Menghitung per pertemuan: skor pre & post (/12), nilai (0-100), selisih, N-gain; gabungan kedua pertemuan (/24);
skor per indikator pre -> post; dan perbandingan kelompok.

Pemakaian:  python analisis_literasi.py skor_literasi.csv [--keluaran hasil_analisis]
Hanya memakai library bawaan Python.
"""

import argparse
import csv
import json
import os
import sys

from analisis import KELOMPOK_UJI, cetak_tabel, fmt, rata, svg_batang

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KISI = json.load(open(os.path.join(AKAR, "scripts", "kisi-literasi.json"), encoding="utf-8"))
PERTEMUAN = (1, 2)
SKOR_MAKS = 6  # per soal
# indikator tiap soal per pertemuan, urut seperti di lembar tes, mis. {1: ["Formulating", "Employing"], ...}
INDIKATOR = {p: [k["indikator"].split(" ")[0].rstrip(",") for k in KISI if k["pertemuan"] == p] for p in PERTEMUAN}
SOAL_PER_TES = len(INDIKATOR[1])
MAKS_TES = SKOR_MAKS * SOAL_PER_TES  # 12
JENIS = [f"{j}{p}" for p in PERTEMUAN for j in ("pretest", "posttest")]


def n_gain(pre, post):
    """N-gain Hake dalam persen skor: (post - pre) / (100 - pre)."""
    if pre is None or post is None or pre >= 100:
        return None  # tidak terdefinisi jika pre-test sudah 100
    return (post - pre) / (100 - pre)


def kategori_n_gain(g):
    """Kategori Hake: >= 0,7 tinggi, 0,3-0,7 sedang, < 0,3 rendah."""
    if g is None:
        return "-"
    return "tinggi" if g >= 0.7 else "sedang" if g >= 0.3 else "rendah"


def baca_skor(path):
    """Baca CSV skor rubrik; tiap baris = satu tes (pre/post satu pertemuan) satu siswa."""
    data, peringatan = [], []
    with open(path, encoding="utf-8-sig", newline="") as f:
        for i, b in enumerate(csv.DictReader(f), start=2):
            jenis = (b.get("jenis") or "").strip().lower().replace("-", "")
            if jenis not in JENIS:
                peringatan.append(f"baris {i}: jenis '{b.get('jenis')}' bukan {'/'.join(JENIS)}, dilewati.")
                continue
            skor = []
            for k in range(1, SOAL_PER_TES + 1):
                teks = (b.get(f"s{k}") or "").strip().replace(",", ".")
                try:
                    n = float(teks)
                except ValueError:
                    n = None
                if n is None or not 0 <= n <= SKOR_MAKS:
                    peringatan.append(f"baris {i}: s{k} = '{teks}' harus angka 0-{SKOR_MAKS}; dianggap 0.")
                    n = 0
                skor.append(n)
            data.append({"nama": (b.get("nama") or "").strip(), "kelompok": (b.get("kelompok") or "").strip(),
                         "jenis": jenis, "skor": skor})
    return data, peringatan


def persen(total, maks):
    return None if total is None else 100 * total / maks


def rekap(data):
    """Gabungkan pre & post tiap pertemuan per siswa. Bila satu tes tercatat dua kali, yang dipakai yang pertama."""
    siswa, peringatan = {}, []
    for d in data:
        s = siswa.setdefault(d["nama"].lower(), {"nama": d["nama"], "kelompok": d["kelompok"]})
        if d["jenis"] in s:
            peringatan.append(f"{d['nama']}: {d['jenis']} tercatat lebih dari sekali; yang dipakai baris pertama.")
            continue
        s[d["jenis"]] = d["skor"]
        s["kelompok"] = s["kelompok"] or d["kelompok"]
    hasil = []
    for s in siswa.values():
        h = {"nama": s["nama"], "kelompok": s["kelompok"]}
        for p in PERTEMUAN:
            pre, post = s.get(f"pretest{p}"), s.get(f"posttest{p}")
            tp, tq = (sum(pre) if pre else None), (sum(post) if post else None)
            h[p] = {"pre": pre, "post": post, "total_pre": tp, "total_post": tq,
                    "selisih": None if tp is None or tq is None else tq - tp,
                    "n_gain": n_gain(persen(tp, MAKS_TES), persen(tq, MAKS_TES))}
        lengkap = all(h[p]["total_pre"] is not None and h[p]["total_post"] is not None for p in PERTEMUAN)
        gp = sum(h[p]["total_pre"] for p in PERTEMUAN) if lengkap else None
        gq = sum(h[p]["total_post"] for p in PERTEMUAN) if lengkap else None
        h["gabungan"] = {"total_pre": gp, "total_post": gq,
                         "n_gain": n_gain(persen(gp, 2 * MAKS_TES), persen(gq, 2 * MAKS_TES))}
        hasil.append(h)
    return hasil, peringatan


def laporan(hasil):
    print("=" * 74)
    print(f"ANALISIS TES MATHEMATICAL LITERACY PER PERTEMUAN ({SOAL_PER_TES} soal uraian per tes, skor maks {MAKS_TES})")
    print("=" * 74)
    for p in PERTEMUAN:
        cetak_tabel(
            f"PERTEMUAN {p}: PRE-TEST -> POST-TEST (soal: {', '.join(INDIKATOR[p])})",
            ["Nama", "Kelompok", f"Pre (/{MAKS_TES})", f"Post (/{MAKS_TES})", "Nilai pre", "Nilai post", "Selisih", "N-gain", "Kategori"],
            [[h["nama"], h["kelompok"], fmt(h[p]["total_pre"], 1), fmt(h[p]["total_post"], 1),
              fmt(persen(h[p]["total_pre"], MAKS_TES)), fmt(persen(h[p]["total_post"], MAKS_TES)), fmt(h[p]["selisih"], 1),
              fmt(h[p]["n_gain"], 2), kategori_n_gain(h[p]["n_gain"])] for h in hasil],
        )
    cetak_tabel(
        f"GABUNGAN PERTEMUAN 1 + 2 (skor maks {2 * MAKS_TES})",
        ["Nama", "Kelompok", "Pre", "Post", "N-gain", "Kategori"],
        [[h["nama"], h["kelompok"], fmt(h["gabungan"]["total_pre"], 1), fmt(h["gabungan"]["total_post"], 1),
          fmt(h["gabungan"]["n_gain"], 2), kategori_n_gain(h["gabungan"]["n_gain"])] for h in hasil],
    )
    print("   N-gain dihitung dari persentase skor. Kategori Hake: >= 0,7 tinggi; 0,3-0,7 sedang; < 0,3 rendah.")

    def sel(h, p, k):
        pre = None if h[p]["pre"] is None else h[p]["pre"][k]
        post = None if h[p]["post"] is None else h[p]["post"][k]
        return f"{fmt(pre, 1)} -> {fmt(post, 1)}"

    kolom = [f"P{p} {ind}" for p in PERTEMUAN for ind in INDIKATOR[p]]
    cetak_tabel("SKOR PER INDIKATOR (0-6, pre -> post)", ["Nama", "Kelompok", *kolom],
                [[h["nama"], h["kelompok"], *(sel(h, p, k) for p in PERTEMUAN for k in range(SOAL_PER_TES))] for h in hasil])
    kelompok = sorted({h["kelompok"] for h in hasil if h["kelompok"]})
    if len(kelompok) > 1:
        cetak_tabel(
            "PERBANDINGAN KELOMPOK (rata-rata N-gain)",
            ["Kelompok", "Siswa", "N-gain P1", "N-gain P2", "N-gain gabungan"],
            [[k, len(hs := [h for h in hasil if h["kelompok"] == k]), fmt(rata(h[1]["n_gain"] for h in hs), 2),
              fmt(rata(h[2]["n_gain"] for h in hs), 2), fmt(rata(h["gabungan"]["n_gain"] for h in hs), 2)] for k in kelompok],
        )
        print("   Dengan 1 siswa per kelompok, hasil dibaca sebagai perbandingan dua kasus (deskriptif), bukan uji statistik.")
    belum = [f"{h['nama']} (P{p})" for h in hasil for p in PERTEMUAN if h[p]["pre"] is None or h[p]["post"] is None]
    if belum:
        print("\nCatatan: pre-test/post-test belum lengkap untuk: " + ", ".join(belum))


def simpan(hasil, folder):
    os.makedirs(folder, exist_ok=True)
    bulat = lambda v, d=3: None if v is None else round(v, d)
    with open(os.path.join(folder, "rekap_mathematical_literacy.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        kepala = ["nama", "kelompok"]
        for p in PERTEMUAN:
            kepala += [f"P{p}_pre", f"P{p}_post", f"P{p}_selisih", f"P{p}_n_gain", f"P{p}_kategori",
                       *(f"P{p}_pre_{k}" for k in INDIKATOR[p]), *(f"P{p}_post_{k}" for k in INDIKATOR[p])]
        w.writerow(kepala + ["gabungan_pre", "gabungan_post", "gabungan_n_gain", "gabungan_kategori"])
        for h in hasil:
            baris = [h["nama"], h["kelompok"]]
            for p in PERTEMUAN:
                r = h[p]
                baris += [r["total_pre"], r["total_post"], r["selisih"], bulat(r["n_gain"]), kategori_n_gain(r["n_gain"]),
                          *(r["pre"] or [None] * SOAL_PER_TES), *(r["post"] or [None] * SOAL_PER_TES)]
            g = h["gabungan"]
            w.writerow(baris + [g["total_pre"], g["total_post"], bulat(g["n_gain"]), kategori_n_gain(g["n_gain"])])
    warna = [("#9aa6f0", "#4b5bdc"), ("#f6b3cf", "#db2777"), ("#a7e3c3", "#1e7a3c")]
    label = [f"P{p} {ind}" for p in PERTEMUAN for ind in INDIKATOR[p]]
    seri = []
    for k, kel in enumerate(sorted({h["kelompok"] or "-" for h in hasil})):
        hs = [h for h in hasil if (h["kelompok"] or "-") == kel]
        w_pre, w_post = warna[k % len(warna)]
        for nama, kunci, wr in ((f"{kel} - pre", "pre", w_pre), (f"{kel} - post", "post", w_post)):
            seri.append((nama, wr, [bulat(rata(h[p][kunci][i] for h in hs if h[p][kunci]), 1)
                                    for p in PERTEMUAN for i in range(SOAL_PER_TES)]))
    svg_batang("Mathematical Literacy per Indikator & Pertemuan (skor 0-6)", label, seri, SKOR_MAKS,
               os.path.join(folder, "grafik_mathematical_literacy.svg"))


def main():
    parser = argparse.ArgumentParser(description="Analisis tes Mathematical Literacy per pertemuan (skor rubrik)")
    parser.add_argument("csv", help="CSV skor rubrik (lihat templat_skor_literasi.csv)")
    parser.add_argument("--keluaran", default="hasil_analisis", help="folder untuk rekap CSV dan grafik")
    args = parser.parse_args()
    if not os.path.exists(args.csv):
        sys.exit(f"File tidak ditemukan: {args.csv}")
    data, peringatan = baca_skor(args.csv)
    uji = [d for d in data if d["kelompok"] == KELOMPOK_UJI]
    data = [d for d in data if d["kelompok"] != KELOMPOK_UJI]
    if uji:
        print(f"Catatan: {len(uji)} baris kelompok '{KELOMPOK_UJI}' (demo/uji coba) tidak ikut dianalisis.")
    if not data:
        sys.exit("Tidak ada skor pre-test/post-test di file tersebut.")
    hasil, p2 = rekap(data)
    laporan(hasil)
    for p in peringatan + p2:
        print("PERINGATAN: " + p)
    simpan(hasil, args.keluaran)
    print(f"\nFile tersimpan di folder '{args.keluaran}': rekap_mathematical_literacy.csv, grafik_mathematical_literacy.svg")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    main()
