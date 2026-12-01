"""Penilaian Kuesioner Harian Cognitive Load DI SERVER (butir & skala sama dengan src/tes.js).

Pre-test & post-test (tes Mathematical Literacy, uraian) TIDAK dinilai otomatis: peneliti menilainya dengan rubrik
lalu mengolahnya dengan analisis/analisis_literasi.py.
"""

# Kuesioner Harian Cognitive Load (lembar dosen): butir 1–3 extraneous, 4–6 intrinsic, 7–10 germane; skala Paas 1–9
BUTIR_HARIAN = {
    "EL": ["b1", "b2", "b3"],
    "IL": ["b4", "b5", "b6"],
    "GL": ["b7", "b8", "b9", "b10"],
}


def ke_angka(nilai):
    """Ubah teks menjadi angka; koma dianggap titik desimal. None bila bukan angka."""
    if nilai is None:
        return None
    teks = str(nilai).strip().replace(",", ".")
    if not teks:
        return None
    try:
        return float(teks)
    except ValueError:
        return None


def nilai_harian(jawaban):
    """Rata-rata EL, IL, GL (skala 1-9) Kuesioner Harian. Butir kosong/di luar 1-9 membuat komponennya None."""
    hasil = {}
    for dimensi, butir in BUTIR_HARIAN.items():
        nilai = [ke_angka(jawaban.get(b)) for b in butir]
        if any(n is None or n < 1 or n > 9 for n in nilai):
            hasil[dimensi] = None
        else:
            hasil[dimensi] = round(sum(nilai) / len(nilai), 2)
    return hasil
