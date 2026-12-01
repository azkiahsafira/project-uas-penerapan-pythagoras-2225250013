"""Pengujian otomatis script analisis data penelitian (jalankan: python -m pytest analisis -q)."""
import csv
import json
import os

import pytest

import analisis as A
import analisis_literasi as L
import ekspor_jawaban_literasi as E

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def baris_tes(nama, jenis, jawaban, selesai, kelompok="Belajar dengan aplikasi"):
    return {"jenis": jenis, "nama": nama, "kelompok": kelompok, "selesai": selesai, "jawaban": jawaban}


def tulis(tmp_path, nama, baris):
    p = tmp_path / nama
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(baris)
    return str(p)


# --- Kuesioner Harian Cognitive Load (Pertemuan 1 & 2, skala 1-9) -----------
def test_kuesioner_harian_kertas_per_pertemuan_dan_rata_rata(tmp_path):
    kepala = ["jenis", "nama", "kelompok", "tanggal"] + [f"b{i}" for i in range(1, 11)]
    p = tulis(tmp_path, "kertas.csv", [kepala,
                                       ["beban1", "8A-01", "Tanpa aplikasi (RMT)", "2026-11-17", 3, 3, 3, 5, 5, 5, 7, 7, 7, 7],
                                       ["beban2", "8A-01", "Tanpa aplikasi (RMT)", "2026-11-24", 1, 2, 3, 4, 4, 4, 9, 9, 8, 8],
                                       ["leppink", "8A-01", "Tanpa aplikasi (RMT)", "2026-11-24", 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]])
    data = A.baca_kertas(p)
    assert [d["jenis"] for d in data] == ["beban1", "beban2"]  # jenis lama (Leppink 0-10) diabaikan
    assert (data[0]["EL"], data[0]["IL"], data[0]["GL"]) == (3, 5, 7)  # b1-3 EL, b4-6 IL, b7-10 GL
    rekap, _ = A.rekap_per_siswa(data)
    r = rekap[0]
    assert (r["EL1"], r["EL2"], r["IL2"], r["GL2"]) == (3, 2, 4, 8.5)
    assert (r["EL"], r["IL"], r["GL"]) == (2.5, 4.5, 7.75)


def test_kuesioner_harian_butir_di_luar_skala_dianggap_kosong(tmp_path):
    kepala = ["jenis", "nama"] + [f"b{i}" for i in range(1, 11)]
    p = tulis(tmp_path, "kertas.csv", [kepala, ["beban1", "8A-02", 0, 5, 5, 5, 5, 5, 10, 5, 5, 5]])
    d = A.baca_kertas(p)[0]
    assert (d["EL"], d["IL"], d["GL"]) == (None, 5, None)


def test_kuesioner_ganda_memakai_yang_pertama(tmp_path):
    kepala = ["jenis", "nama", "tanggal"] + [f"b{i}" for i in range(1, 11)]
    p = tulis(tmp_path, "kertas.csv", [kepala, ["beban1", "8A-01", "2026-11-17", *[2] * 10],
                                       ["beban1", "8A-01", "2026-11-18", *[9] * 10]])
    rekap, peringatan = A.rekap_per_siswa(A.baca_kertas(p))
    assert rekap[0]["EL1"] == 2 and "lebih dari sekali" in peringatan[0]
    assert rekap[0]["kelompok"] == A.KELOMPOK_KERTAS


def test_baca_csv_hanya_kuesioner_tanpa_tes_uraian(tmp_path):
    kepala = ["jenis", "nama", "kelompok", "selesai", "il", "el", "gl", "jawaban"]
    p = tulis(tmp_path, "hasil.csv", [kepala, ["pretest1", "8A-01", "Belajar dengan aplikasi", "2026-11-10", "", "", "", '{"0": "x"}'],
                                      ["beban2", "8A-01", "Belajar dengan aplikasi", "2026-11-24", "4", "2", "8", "{}"]])
    data = A.baca_csv(p)
    assert [(d["jenis"], d["EL"], d["IL"], d["GL"]) for d in data] == [("beban2", 2, 4, 8)]
    assert [d["jenis"] for d in E.baca_csv(p)] == ["pretest1"]


def test_kategori_beban_skala_paas():
    assert [A.kategori_beban(n) for n in (1, 3.5, 5, 6.33, 6.5, 9, None)] == (
        ["rendah", "rendah", "sedang", "sedang", "tinggi", "tinggi", "-"])


# --- tes Mathematical Literacy per pertemuan (uraian) ----------------------
def test_skor_literasi_per_pertemuan_gabungan_dan_n_gain(tmp_path):
    kel = "Belajar dengan aplikasi"
    p = tulis(tmp_path, "skor.csv", [["nama", "kelompok", "jenis", "s1", "s2"],
                                     ["8A-01", kel, "pretest1", 2, 1], ["8A-01", kel, "post-test1", 5, 6],
                                     ["8A-01", kel, "pretest2", 3, 0], ["8A-01", kel, "posttest2", 6, 4]])
    data, peringatan = L.baca_skor(p)
    hasil, _ = L.rekap(data)
    h = hasil[0]
    assert not peringatan and L.MAKS_TES == 12
    assert (h[1]["total_pre"], h[1]["total_post"], h[1]["selisih"]) == (3, 11, 8)
    assert h[1]["n_gain"] == pytest.approx((11 / 12 * 100 - 25) / 75)
    assert (h["gabungan"]["total_pre"], h["gabungan"]["total_post"]) == (6, 21)
    assert h["gabungan"]["n_gain"] == pytest.approx((87.5 - 25) / 75)


def test_skor_literasi_di_luar_rentang_ditandai(tmp_path):
    p = tulis(tmp_path, "skor.csv", [["nama", "kelompok", "jenis", "s1", "s2"],
                                     ["8A-01", "x", "pretest1", 9, "dua"], ["8A-01", "x", "pretest", 1, 1]])
    data, peringatan = L.baca_skor(p)
    assert data[0]["skor"] == [0, 0] and len(peringatan) == 3  # dua skor salah + jenis lama "pretest"


def test_soal_aplikasi_sama_dengan_rubrik_dan_dibagi_per_pertemuan():
    soal = json.load(open(os.path.join(AKAR, "src", "data", "soal-literasi.json"), encoding="utf-8"))
    kisi = E.muat_kisi()
    assert len(soal) == len(kisi) == 4
    for s, k in zip(soal, kisi):
        assert (s["pertemuan"], s["judul"], s["teks"], s["tanya"]) == (k["pertemuan"], k["judul"], k["teks"], k["tanya"])
        assert sum(t["skor"] for t in k["tahap"]) == L.SKOR_MAKS
    assert L.INDIKATOR == {1: ["Formulating", "Employing"], 2: ["Mathematical", "Interpreting"]}


def test_ekspor_jawaban_hanya_uraian_pertama_tanpa_demo():
    uraian = {"0": "c² = 120² + 160²", "_instrumen": "literasi"}
    data = [
        baris_tes("8A-02", "posttest1", uraian, "2026-11-20"),
        baris_tes("8A-02", "pretest2", uraian, "2026-11-21"),
        baris_tes("8A-02", "pretest1", uraian, "2026-11-10"),
        baris_tes("8A-02", "pretest1", {**uraian, "0": "ulang"}, "2026-11-11"),
        baris_tes("8Z-99", "pretest1", uraian, "2026-11-10", kelompok=A.KELOMPOK_UJI),
        baris_tes("8A-03", "pretest1", {"0": "x"}, "2026-11-10"),  # bukan tes literasi
    ]
    hasil = E.jawaban_literasi(data)
    assert [(d["nama"], d["jenis"]) for d in hasil] == [("8A-02", "pretest1"), ("8A-02", "posttest1"), ("8A-02", "pretest2")]
    assert hasil[0]["jawaban"]["0"] == "c² = 120² + 160²"


def test_lembar_penilaian_aman_dan_soal_sesuai_pertemuan(tmp_path):
    d = baris_tes("8A-02", "pretest2", {"0": "<b>260</b>\nTangga B", "_instrumen": "literasi"}, "2026-11-10")
    html = E.lembar_html([d], E.muat_kisi())
    assert "&lt;b&gt;260&lt;/b&gt;<br>Tangga B" in html  # jawaban siswa di-escape, baris baru dipertahankan
    assert html.count("<h3>Soal") == 2 and "Memilih Tangga" in html and "Tali Penyangga" not in html
    assert "Pre-test Pertemuan 2" in html and "(tidak dijawab)" in html
    p = tmp_path / "skor.csv"
    E.tulis_csv_skor([d], p)
    assert p.read_text(encoding="utf-8-sig").splitlines() == ["nama,kelompok,jenis,s1,s2",
                                                              "8A-02,Belajar dengan aplikasi,pretest2,,"]
