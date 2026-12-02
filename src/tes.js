// Instrumen penelitian di aplikasi: Kuesioner Harian Cognitive Load.
// (Pre-test & post-test = tes Mathematical Literacy, soalnya di src/data/soal-literasi.json.)

// Kuesioner Harian Cognitive Load (instrumen dari dosen pembimbing; rujukan Paas 1992, Paas dkk. 2003, Sweller dkk. 1998,
// Leppink dkk. 2013, Klepsch dkk. 2017): 10 butir usaha mental skala 1–9 (Paas), diisi di AKHIR Pertemuan 1 dan AKHIR
// Pertemuan 2. Butir 1–3 extraneous load (EL), 4–6 intrinsic load (IL), 7–10 germane load (GL). Teks butir SAMA PERSIS
// dengan lembar dosen (kecuali kata "guru" di butir 1 & 3 diganti netral) agar kelompok aplikasi dan tanpa aplikasi
// mengisi instrumen yang sama.
export const SKALA_PAAS = [
  'Sangat rendah',
  'Sangat rendah hingga rendah',
  'Rendah',
  'Agak rendah',
  'Sedang',
  'Agak tinggi',
  'Tinggi',
  'Sangat tinggi',
  'Amat sangat tinggi',
]

export const BAGIAN_KUESIONER = {
  EL: 'Extraneous Load (usaha berpikir karena cara penyajian pembelajaran)',
  IL: 'Intrinsic Load (usaha berpikir karena tingkat kesulitan materi)',
  GL: 'Germane Load (usaha berpikir untuk membangun pemahaman)',
}

export const KUESIONER_HARIAN = [
  { id: 'b1', dimensi: 'EL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk memahami maksud penjelasan dan petunjuk yang diberikan hari ini?' },
  { id: 'b2', dimensi: 'EL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk memahami tampilan media atau lembar kerja yang digunakan hari ini?' },
  { id: 'b3', dimensi: 'EL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk mencari dan mencocokkan informasi dari penjelasan, papan tulis, dan lembar kerja hari ini?' },
  { id: 'b4', dimensi: 'IL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk memahami materi matematika yang dipelajari hari ini?' },
  { id: 'b5', dimensi: 'IL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk menyelesaikan soal-soal matematika hari ini?' },
  { id: 'b6', dimensi: 'IL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk memahami hubungan antara konsep, rumus, dan langkah penyelesaian yang dipelajari hari ini?' },
  { id: 'b7', dimensi: 'GL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk benar-benar memahami materi hari ini, bukan sekadar menghafal?' },
  { id: 'b8', dimensi: 'GL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk meningkatkan pemahamanmu tentang topik yang dibahas hari ini?' },
  { id: 'b9', dimensi: 'GL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk meningkatkan pengetahuan dan pemahamanmu tentang matematika melalui kegiatan hari ini?' },
  { id: 'b10', dimensi: 'GL', teks: 'Seberapa besar usaha berpikir yang kamu keluarkan untuk meningkatkan pemahamanmu tentang rumus yang dipelajari hari ini?' },
]

export const NAMA_DIMENSI = {
  IL: 'Intrinsic load (beban karena kesulitan materi)',
  EL: 'Extraneous load (beban karena penyajian/gangguan)',
  GL: 'Germane load (beban yang membantu belajar)',
}


// Skor tiap komponen = rata-rata butirnya (rentang 1–9), sesuai pedoman penskoran dosen
export function nilaiHarian(jawaban) {
  const rata = (dim) => {
    const nilai = KUESIONER_HARIAN.filter((b) => b.dimensi === dim).map((b) => jawaban[b.id])
    return Math.round((nilai.reduce((t, n) => t + n, 0) / nilai.length) * 100) / 100
  }
  return { EL: rata('EL'), IL: rata('IL'), GL: rata('GL') }
}
