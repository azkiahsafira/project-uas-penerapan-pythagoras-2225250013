// Urutan penelitian dalam 2 PERTEMUAN (revisi dosen; README "Alur Penelitian"). SETIAP pertemuan punya pre-test
// dan post-test sendiri, plus Kuesioner Harian Cognitive Load di akhir kegiatan belajar:
//   Pertemuan 1 : Pre-test P1 → cek prasyarat → Sesi 1 & Sesi 2 → Kuesioner P1 (beban1) → Post-test P1
//   Pertemuan 2 : Pre-test P2 → Sesi 3 → Latihan Soal (minimal TARGET_LATIHAN soal) → Kuesioner P2 (beban2) → Post-test P2
// Kuesioner diisi segera setelah kegiatan belajar (Paas dkk., 2003), sebelum post-test.
// Kunci ini menjaga validitas data: pre-test mengukur kemampuan SEBELUM belajar, post-test SESUDAH kegiatan
// pertemuan itu, dan tiap instrumen hanya dikerjakan satu kali. Kode kelompok "Uji coba peneliti" (mis. untuk
// demo ke dosen) tidak dikunci, dan datanya dikeluarkan dari analisis.
import { daftarAktivitas, daftarHasil, identitasTerakhir } from './penyimpanan.js'

export const KELOMPOK_UJI = 'Uji coba peneliti'
export const TARGET_LATIHAN = 5 // Latihan Soal muat dalam Pertemuan 2 bersama Sesi 3
export const JENIS_INSTRUMEN = ['pretest1', 'beban1', 'posttest1', 'pretest2', 'beban2', 'posttest2']
const KUNCI_PROGRES = 'pythagoras-sesi-selesai'

function sesiSelesai() {
  try {
    return JSON.parse(localStorage.getItem(KUNCI_PROGRES)) ?? []
  } catch {
    return []
  }
}

const milik = (x, kode) => kode && (x.kode === kode || x.nama === kode)

// Status alur siswa yang sedang masuk di perangkat ini (dibaca ulang setiap kali dipakai)
export function statusAlur() {
  const id = identitasTerakhir()
  const kode = id?.kode
  const hasil = daftarHasil().filter((h) => milik(h, kode))
  const ada = (jenis) => hasil.some((h) => h.jenis === jenis)
  return {
    kode,
    bebas: id?.kelompok === KELOMPOK_UJI,
    ...Object.fromEntries(JENIS_INSTRUMEN.map((j) => [j, ada(j)])),
    sesi: sesiSelesai(),
    latihan: daftarAktivitas().filter((a) => a.jenis === 'latihan' && milik(a, kode)).length,
  }
}

const PESAN_PRETEST1 = 'Kerjakan Pre-test Pertemuan 1 dulu di menu Tes, lalu kembali ke sini.'

// Pesan bila Belajar (cek prasyarat & Sesi 1–3) masih terkunci, atau null bila boleh dibuka
export function kunciBelajar(st = statusAlur()) {
  if (st.bebas) return null
  return st.pretest1 ? null : PESAN_PRETEST1
}

export function kunciLatihan(st = statusAlur()) {
  if (st.bebas) return null
  if (!st.pretest1) return PESAN_PRETEST1
  if (!st.sesi.includes(3)) return 'Latihan Soal dibuka di Pertemuan 2, setelah Sesi 3 di menu Belajar selesai.'
  return null
}

// Pesan bila satu sesi Belajar masih terkunci: berurutan; Sesi 3 (Pertemuan 2) dibuka setelah Post-test P1 dan Pre-test P2
export function kunciSesi(id, st = statusAlur()) {
  if (id > 1 && !st.sesi.includes(id - 1)) return 'Selesaikan sesi sebelumnya dulu'
  if (st.bebas) return null
  if (id === 3 && !st.posttest1) return 'Dibuka di Pertemuan 2. Selesaikan dulu Kuesioner & Post-test Pertemuan 1 di menu Tes'
  if (id === 3 && !st.pretest2) return 'Kerjakan Pre-test Pertemuan 2 dulu di menu Tes'
  return null
}

// { terkunci: pesan | null, sudah: boolean } untuk tiap instrumen di menu Tes
export function kunciTes(jenis, st = statusAlur()) {
  const sudah = st[jenis] === true
  if (st.bebas) return { terkunci: null, sudah: false }
  if (sudah) return { terkunci: null, sudah }
  const kunci = (pesan) => ({ terkunci: pesan, sudah })
  if (jenis !== 'pretest1' && !st.pretest1) return kunci('Kerjakan Pre-test Pertemuan 1 dulu.')
  if (jenis === 'beban1' && !(st.sesi.includes(1) && st.sesi.includes(2)))
    return kunci('Dibuka setelah Sesi 1 dan Sesi 2 selesai (akhir Pertemuan 1).')
  if (jenis === 'posttest1' && !st.beban1) return kunci('Dibuka setelah Kuesioner Pertemuan 1.')
  if (jenis === 'pretest2' && !st.posttest1) return kunci('Dibuka di awal Pertemuan 2, setelah Post-test Pertemuan 1.')
  if (jenis === 'beban2') {
    if (!st.pretest2) return kunci('Kerjakan Pre-test Pertemuan 2 dulu.')
    if (!st.sesi.includes(3)) return kunci('Dibuka setelah Sesi 3 selesai.')
    if (st.latihan < TARGET_LATIHAN) return kunci(`Dibuka setelah Latihan Soal minimal ${TARGET_LATIHAN} soal (baru ${st.latihan}).`)
  }
  if (jenis === 'posttest2' && !st.beban2) return kunci('Dibuka setelah Kuesioner Pertemuan 2 (akhir Pertemuan 2).')
  return { terkunci: null, sudah }
}
