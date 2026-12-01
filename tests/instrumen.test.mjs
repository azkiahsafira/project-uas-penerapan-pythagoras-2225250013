// Pengujian instrumen penelitian & isi materi: Kuesioner Harian Cognitive Load, kesesuaian materi, tes Mathematical Literacy,
// dan aturan "soal latihan tidak boleh membocorkan butir tes" (konten.md §5).
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { test } from 'node:test'
import { JENIS_INSTRUMEN, TARGET_LATIHAN, kunciBelajar, kunciSesi, kunciTes } from '../src/alur.js'
import { SESI } from '../src/materi.js'
import { KUESIONER_HARIAN, SKALA_PAAS, nilaiHarian } from '../src/tes.js'

const baca = (p) => readFileSync(new URL(`../${p}`, import.meta.url), 'utf8')

test('Kuesioner Harian Cognitive Load: 10 butir (3 EL, 3 IL, 4 GL) urut seperti lembar dosen, skala Paas 1–9', () => {
  assert.equal(KUESIONER_HARIAN.length, 10)
  assert.deepEqual(
    KUESIONER_HARIAN.map((b) => b.dimensi),
    ['EL', 'EL', 'EL', 'IL', 'IL', 'IL', 'GL', 'GL', 'GL', 'GL'],
  )
  assert.equal(SKALA_PAAS.length, 9)
  for (const b of KUESIONER_HARIAN) assert.match(b.teks, /^Seberapa besar usaha berpikir yang kamu keluarkan untuk .+\?$/)
  const jawaban = Object.fromEntries(KUESIONER_HARIAN.map((b) => [b.id, b.dimensi === 'GL' ? 8 : b.dimensi === 'IL' ? 5 : 2]))
  assert.deepEqual(nilaiHarian(jawaban), { EL: 2, IL: 5, GL: 8 })
})

test('materi: 3 sesi, kunci setiap cek pilihan ada di opsinya, tanpa kata "geometri"', () => {
  assert.equal(SESI.length, 3)
  for (const sesi of SESI)
    for (const l of sesi.langkah) {
      if (l.cek?.tipe === 'pilihan') assert.ok(l.cek.opsi.includes(l.cek.jawab), l.judul)
      if (l.cek?.tipe === 'angka') assert.equal(typeof l.cek.jawab, 'number', l.judul)
    }
  assert.doesNotMatch(JSON.stringify(SESI).toLowerCase(), /geometri/)
})

test('angka latihan tidak sama dengan tripel soal pre/post-test Mathematical Literacy', () => {
  const latihan = baca('src/Latihan.jsx')
  const awal = latihan.indexOf('const TRIPEL = [')
  const blok = latihan.slice(awal, latihan.indexOf(']\n', awal))
  const tripel = [...blok.matchAll(/\[(\d+), (\d+), (\d+)\]/g)].map((m) => m.slice(1, 4).map(Number))
  assert.ok(tripel.length >= 8)
  for (const [a, b, c] of tripel) assert.equal(a * a + b * b, c * c, `${a}-${b}-${c} bukan tripel`)
  for (const soal of JSON.parse(baca('src/data/soal-literasi.json'))) {
    const angka = new Set(((soal.teks + ' ' + soal.tanya).match(/\d+/g) || []).map(Number))
    for (const t of tripel)
      assert.ok(!t.every((n) => angka.has(n)), `latihan ${t} membocorkan: ${soal.judul}`)
  }
})

test('tes Mathematical Literacy: 4 soal (2 per pertemuan) sama persis dengan rubrik, skor maks 6 per soal', () => {
  const soal = JSON.parse(baca('src/data/soal-literasi.json'))
  const kisi = JSON.parse(baca('scripts/kisi-literasi.json'))
  assert.equal(soal.length, 4)
  soal.forEach((s, i) => {
    assert.deepEqual([s.pertemuan, s.judul, s.teks, s.tanya], [kisi[i].pertemuan, kisi[i].judul, kisi[i].teks, kisi[i].tanya])
    assert.equal(
      kisi[i].tahap.reduce((t, x) => t + x.skor, 0),
      6,
    )
  })
  assert.deepEqual(
    soal.map((s) => s.indikator.split(' ')[0]),
    ['Formulating', 'Employing', 'Mathematical', 'Interpreting,'],
  )
})

test('alur 2 pertemuan: tiap pertemuan pre-test → belajar → kuesioner → post-test', () => {
  const st = (x = {}) => ({ bebas: false, sesi: [], latihan: 0, ...Object.fromEntries(JENIS_INSTRUMEN.map((j) => [j, false])), ...x })
  const buka = (jenis, x) => kunciTes(jenis, st(x)).terkunci === null
  assert.ok(buka('pretest1') && !buka('beban1') && kunciBelajar(st()) !== null)
  assert.ok(buka('beban1', { pretest1: true, sesi: [1, 2] }) && !buka('posttest1', { pretest1: true, sesi: [1, 2] }))
  assert.ok(buka('posttest1', { pretest1: true, sesi: [1, 2], beban1: true }))
  const p1 = { pretest1: true, sesi: [1, 2], beban1: true }
  assert.match(kunciSesi(3, st(p1)), /Post-test Pertemuan 1/)
  assert.ok(buka('pretest2', { ...p1, posttest1: true }))
  assert.match(kunciSesi(3, st({ ...p1, posttest1: true })), /Pre-test Pertemuan 2/)
  const p2 = { ...p1, posttest1: true, pretest2: true }
  assert.equal(kunciSesi(3, st(p2)), null)
  assert.ok(!buka('beban2', { ...p2, sesi: [1, 2, 3], latihan: TARGET_LATIHAN - 1 }))
  assert.ok(buka('beban2', { ...p2, sesi: [1, 2, 3], latihan: TARGET_LATIHAN }))
  assert.ok(!buka('posttest2', { ...p2, sesi: [1, 2, 3], latihan: 9 }) && buka('posttest2', { ...p2, beban2: true }))
  assert.ok(buka('posttest2', { bebas: true })) // kode uji coba peneliti tidak dikunci
})
