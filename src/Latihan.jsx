import { useEffect, useRef, useState } from 'react'
import TombolBacakan from './Bacakan.jsx'
import FormKode from './Masuk.jsx'
import { HewanHidup } from './Hewan.jsx'
import { Konfeti } from './Hiasan.jsx'
import Maskot from './Maskot.jsx'
import SegitigaPutar from './SegitigaPutar.jsx'
import {
  BATAS_LANCAR,
  PERAN,
  SETIAP_REFLEKSI,
  TAHAP_PETUNJUK,
  buatOrientasi,
  buatRefleksi,
  cekKewajaran,
  kalimatKewajaran,
  pecahCerita,
  peranSisi,
  petunjuk,
} from './bantuan.js'
import { rayakan, semangati } from './perayaan.js'
import { INPUT, bulat, hitung, keAngka } from './pythagoras.js'
import { catatAktivitas, daftarAktivitas, identitasTerakhir, kirimTertunda } from './penyimpanan.js'
import Terkunci from './Terkunci.jsx'
import { TARGET_LATIHAN, kunciLatihan } from './alur.js'

// Pertemuan 2 (latihan, setelah Sesi 3): siswa menerapkan Pythagoras pada soal sehari-hari.
// Setiap soal yang dijawab dicatat ke tabel `aktivitas` (jenis 'latihan', kode sesi 4 agar tidak tertukar dengan Sesi 1–3).
// Alur tiap soal (temuan wawancara, prd.md §5): 1) Diketahui & Ditanya (EL1), 2) tunjuk sisi miring
// pada segitiga yang diputar (IL1), 3) hitung dengan petunjuk bertingkat (GL3) dan cek kewajaran (GL2).
// Langkah 1-2 dipudarkan setelah siswa lancar; refleksi "Mengapa…?" (GL4) setiap soal ke-3.
export const PERTEMUAN_LATIHAN = 2 // label di layar
const KODE_SESI_LATIHAN = 4 // kolom `sesi` tabel aktivitas (sama dengan data sebelumnya)
export const TARGET_SOAL = TARGET_LATIHAN

// Tripel Pythagoras (a, b, c) agar jawaban selalu bilangan bulat. Diambil dari materi PDF dan kelipatannya;
// angkanya tidak sama dengan soal pre-test/post-test Mathematical Literacy (120-160-200, 72-96-120, 100-240-260,
// 80-150-170) agar latihan tidak membocorkan soal tes (konten.md §5; diuji di tests/instrumen.test.mjs).
const TRIPEL = [
  [3, 4, 5],
  [15, 20, 25],
  [20, 21, 29],
  [10, 24, 26],
  [21, 28, 35],
  [16, 30, 34],
  [14, 48, 50],
  [9, 40, 41],
  [18, 24, 30],
  [24, 32, 40],
]

// Latihan berjenjang seperti materi PDF (docs/materi): tingkat 1 angka langsung (soal 1–3),
// tingkat 2 dengan gambar yang diputar (soal 4–6), tingkat 3 soal cerita (soal 7 dst.).
const NAMA_TINGKAT = { 1: 'Angka langsung', 2: 'Dengan gambar', 3: 'Soal cerita' }
const tingkatSoal = (nomor) => (nomor <= 3 ? 1 : nomor <= 6 ? 2 : 3)

const SOAL_ANGKA = {
  c: [(s) => `Segitiga siku-siku dengan a = ${s.a} cm dan b = ${s.b} cm. Berapa cm panjang c?`],
  a: [(s) => `Segitiga siku-siku dengan c = ${s.c} cm dan b = ${s.b} cm. Berapa cm panjang a?`],
  b: [(s) => `Segitiga siku-siku dengan c = ${s.c} cm dan a = ${s.a} cm. Berapa cm panjang b?`],
}

const SOAL_GAMBAR = {
  c: [
    (s) =>
      `Perhatikan segitiga siku-siku pada gambar (posisinya diputar). Dua sisi yang mengapit sudut siku-siku panjangnya ${s.a} cm dan ${s.b} cm. Tentukan dulu sisi miringnya, lalu hitung panjangnya.`,
  ],
  a: [
    (s) =>
      `Perhatikan segitiga siku-siku pada gambar (posisinya diputar). Sisi miringnya ${s.c} cm dan salah satu sisi siku-sikunya ${s.b} cm. Hitung panjang sisi yang ditandai "?".`,
  ],
  b: [
    (s) =>
      `Perhatikan segitiga siku-siku pada gambar (posisinya diputar). Sisi miringnya ${s.c} cm dan salah satu sisi siku-sikunya ${s.a} cm. Hitung panjang sisi yang ditandai "?".`,
  ],
}

// Konteks soal cerita sama dengan materi PDF: tangga–dinding, benang layang-layang, diagonal layar,
// jarak berjalan, perahu, kawat penopang tiang bendera, dan diagonal taman.
// a = sisi mendatar, b = sisi tegak, c = sisi miring.
const CERITA = {
  c: [
    (s) =>
      `Sebuah tangga disandarkan pada dinding. Jarak kaki tangga ke dinding ${s.a} m, dan ujung atas tangga menyentuh dinding pada ketinggian ${s.b} m. Berapa meter panjang tangga?`,
    (s) => `Andi berjalan ${s.a} m ke timur, lalu ${s.b} m ke utara. Berapa meter jarak terpendek Andi dari titik awal?`,
    (s) => `Layar laptop berukuran lebar ${s.a} cm dan tinggi ${s.b} cm. Berapa cm panjang diagonal layarnya?`,
    (s) => `Sebuah perahu berlayar ${s.b} km ke utara, lalu ${s.a} km ke barat. Berapa km jarak perahu dari titik berangkat?`,
    (s) =>
      `Taman berbentuk persegi panjang berukuran ${s.a} m × ${s.b} m. Rina berjalan memotong diagonal taman. Berapa meter panjang jalannya?`,
  ],
  b: [
    (s) =>
      `Tangga sepanjang ${s.c} m disandarkan pada dinding. Jarak kaki tangga ke dinding ${s.a} m. Berapa meter tinggi dinding yang dicapai ujung tangga?`,
    (s) =>
      `Benang layang-layang yang terulur panjangnya ${s.c} m. Jarak mendatar dari Dimas ke titik tepat di bawah layang-layang ${s.a} m. Berapa meter tinggi layang-layang?`,
    (s) => `Layar televisi diagonalnya ${s.c} inci dan lebarnya ${s.a} inci. Berapa inci tinggi layar televisi itu?`,
    (s) =>
      `Kawat sepanjang ${s.c} m dipasang dari puncak tiang bendera ke tanah. Ujung kawat di tanah berjarak ${s.a} m dari kaki tiang. Berapa meter tinggi tiang bendera?`,
  ],
  a: [
    (s) =>
      `Sebuah tiang bendera setinggi ${s.b} m ditopang kawat dari puncak tiang ke tanah. Panjang kawat ${s.c} m. Berapa meter jarak ujung kawat di tanah ke kaki tiang?`,
    (s) =>
      `Tangga sepanjang ${s.c} m disandarkan pada dinding dan ujungnya menyentuh dinding pada ketinggian ${s.b} m. Berapa meter jarak kaki tangga ke dinding?`,
    (s) =>
      `Benang layang-layang yang terulur panjangnya ${s.c} m dan layang-layang terbang setinggi ${s.b} m. Berapa meter jarak mendatar dari pemegang benang ke titik tepat di bawah layang-layang?`,
  ],
}

const BANK = { 1: SOAL_ANGKA, 2: SOAL_GAMBAR, 3: CERITA }

const acak = (arr) => arr[Math.floor(Math.random() * arr.length)]

// nomor = nomor soal (1, 2, 3, ...) untuk menentukan tingkat
function buatSoal(sebelumnya, nomor = 1) {
  const tingkat = tingkatSoal(nomor)
  for (;;) {
    const [a, b, c] = acak(TRIPEL)
    const sisi = { a, b, c }
    const cari = acak(['a', 'b', 'c'])
    const cerita = acak(BANK[tingkat][cari])(sisi)
    if (cerita !== sebelumnya?.cerita) return { sisi, cari, cerita, tingkat, orientasi: buatOrientasi() }
  }
}

// Jumlah soal latihan yang sudah dikerjakan siswa ini (dari catatan aktivitas di perangkat)
function skorTersimpan() {
  const kode = identitasTerakhir()?.kode
  const soal = kode ? daftarAktivitas().filter((a) => a.jenis === 'latihan' && (a.kode === kode || a.nama === kode)) : []
  return { benar: soal.filter((a) => a.hasil === 'benar').length, total: soal.length }
}

const NAMA_SISI = { a: 'sisi a', b: 'sisi b', c: 'sisi miring c' }

// Keadaan awal setiap soal. `penuh` = bantuan langkah (Diketahui/Ditanya & tunjuk sisi miring) ditampilkan.
const awalSoal = (penuh) => ({
  tahap: penuh ? 'diketahui' : 'hitung', // 'diketahui' | 'miring' | 'hitung'
  diambil: [], // sisi yang angkanya sudah diketuk siswa, mis. ['a', 'b']
  peran: {}, // sisi -> 'siku' | 'miring' (pilihan siswa)
  ditanya: null, // 'siku' | 'miring'
  salahDiketahui: 0,
  pesanDiketahui: null,
  salahMiring: [], // sisi yang keliru diketuk
  petunjuk: 0, // jumlah petunjuk yang dibuka
  peringatan: null, // pesan cek kewajaran yang sedang tampil
  kewajaran: 0, // berapa kali cek kewajaran muncul
})

// F5 Langkah 1: ketuk angka di soal → tentukan perannya → tentukan yang ditanya
function LangkahDiketahui({ soal, keadaan, ubah, onBenar }) {
  const potongan = pecahCerita(soal)
  const diketahui = INPUT[soal.cari]
  const dibuka = keadaan.salahDiketahui >= 2
  const lengkap = keadaan.diambil.length > 0 && keadaan.diambil.every((k) => keadaan.peran[k]) && keadaan.ditanya

  const ambil = (k) =>
    ubah((s) => ({
      ...s,
      pesanDiketahui: null,
      diambil: s.diambil.includes(k) ? s.diambil.filter((x) => x !== k) : [...s.diambil, k],
    }))

  const periksa = () => {
    let pesan = null
    if (diketahui.some((k) => !keadaan.diambil.includes(k)))
      pesan = 'Masih ada angka yang diketahui yang belum kamu ketuk di soal.'
    else if (keadaan.diambil.some((k) => keadaan.peran[k] !== peranSisi(k)))
      pesan =
        'Ada sisi yang tertukar. Ingat: sisi miring berada di depan sudut siku-siku dan paling panjang (misalnya tangga yang bersandar, diagonal, atau jarak lurus).'
    else if (keadaan.ditanya !== peranSisi(soal.cari))
      pesan = 'Yang ditanya belum tepat. Baca lagi kalimat tanya di akhir soal: sisi mana yang dicari?'
    if (!pesan) return onBenar()
    ubah((s) => ({ ...s, salahDiketahui: s.salahDiketahui + 1, pesanDiketahui: pesan }))
  }

  return (
    <div className="langkah-bantu">
      <p className="judul-langkah">
        <span className="no-langkah">1</span> Diketahui &amp; Ditanya
      </p>
      <p className="ket">Ketuk angka yang diketahui pada soal, lalu tentukan sisinya.</p>
      <p className="soal soal-ketuk">
        {potongan.map((p, i) =>
          p.sisi ? (
            <button
              key={i}
              type="button"
              className={`chip-angka ${keadaan.diambil.includes(p.sisi) ? 'aktif' : ''}`}
              aria-pressed={keadaan.diambil.includes(p.sisi)}
              disabled={dibuka}
              onClick={() => ambil(p.sisi)}
            >
              {p.teks}
            </button>
          ) : (
            <span key={i}>{p.teks}</span>
          ),
        )}
      </p>

      <div className="tabel-diketahui">
        <p className="kepala-tabel">Diketahui</p>
        {(dibuka ? diketahui : keadaan.diambil).map((k) => (
          <div key={k} className="baris-diketahui">
            <span className="nilai">{potongan.find((p) => p.sisi === k)?.teks}</span>
            <div className="opsi">
              {Object.entries(PERAN).map(([id, nama]) => (
                <button
                  key={id}
                  type="button"
                  disabled={dibuka}
                  className={(dibuka ? peranSisi(k) : keadaan.peran[k]) === id ? 'aktif' : ''}
                  onClick={() => ubah((s) => ({ ...s, pesanDiketahui: null, peran: { ...s.peran, [k]: id } }))}
                >
                  {nama}
                </button>
              ))}
            </div>
          </div>
        ))}
        {!dibuka && keadaan.diambil.length === 0 && <p className="ket">Belum ada angka yang diketuk.</p>}
        <p className="kepala-tabel">Ditanya</p>
        <div className="opsi">
          {Object.entries(PERAN).map(([id, nama]) => (
            <button
              key={id}
              type="button"
              disabled={dibuka}
              className={(dibuka ? peranSisi(soal.cari) : keadaan.ditanya) === id ? 'aktif' : ''}
              onClick={() => ubah((s) => ({ ...s, pesanDiketahui: null, ditanya: id }))}
            >
              {nama}
            </button>
          ))}
        </div>
      </div>

      {keadaan.pesanDiketahui && !dibuka && <p className="umpan salah">{keadaan.pesanDiketahui}</p>}
      {dibuka ? (
        <>
          <p className="umpan">Tidak apa-apa, ini Diketahui &amp; Ditanya yang benar. Perhatikan baik-baik, ya.</p>
          <button type="button" className="hitung" onClick={onBenar}>
            Lanjut ke langkah 2
          </button>
        </>
      ) : (
        <button type="button" className="hitung" disabled={!lengkap} onClick={periksa}>
          Periksa Diketahui &amp; Ditanya
        </button>
      )}
    </div>
  )
}

// Ringkasan Diketahui & Ditanya yang tetap terlihat saat menghitung (mengurangi bolak-balik membaca soal)
function RingkasanDiketahui({ soal }) {
  const potongan = pecahCerita(soal)
  return (
    <div className="ringkas-diketahui">
      <p>
        <strong>Diketahui:</strong>{' '}
        {INPUT[soal.cari].map((k, i) => (
          <span key={k}>
            {i > 0 && ', '}
            {k} = {potongan.find((p) => p.sisi === k)?.teks} ({PERAN[peranSisi(k)].toLowerCase()})
          </span>
        ))}
      </p>
      <p>
        <strong>Ditanya:</strong> {soal.cari} ({PERAN[peranSisi(soal.cari)].toLowerCase()})
      </p>
    </div>
  )
}

export default function Latihan() {
  // identitas dibaca ulang dari perangkat agar ikut berubah bila diisi/diganti di menu Belajar
  const [, segarkan] = useState(0)
  const identitas = identitasTerakhir()
  const [soal, setSoal] = useState(() => buatSoal(null, skorTersimpan().total + 1))
  const [jawaban, setJawaban] = useState('')
  const [status, setStatus] = useState(null) // null | 'benar' | 'salah' | 'menyerah'
  // skor dilanjutkan dari catatan di perangkat agar progres latihan tidak hilang saat aplikasi ditutup
  const [skor, setSkor] = useState(skorTersimpan)
  const [beruntun, setBeruntun] = useState(0) // jumlah benar berturut-turut
  // F6 fading: jumlah soal benar berturut-turut TANPA bantuan apa pun
  const [lancar, setLancar] = useState(0)
  const [mintaBantuan, setMintaBantuan] = useState(false)
  const penuh = lancar < BATAS_LANCAR || mintaBantuan
  const [k, setK] = useState(() => awalSoal(true))
  const [refleksi, setRefleksi] = useState(null) // { tanya, opsi, benar, jelas, pilih, teks }
  const masukan = useRef(null)

  // waktu mulai & pemakaian Bacakan untuk soal yang sedang tampil
  const catatan = useRef({ mulai: null, dibacakan: 0 })
  useEffect(() => {
    catatan.current = { mulai: new Date(), dibacakan: 0 }
  }, [soal])

  const rekamSoal = (hasil) => {
    const selesai = new Date()
    const mulai = catatan.current.mulai ?? selesai
    catatAktivitas({
      jenis: 'latihan',
      ...identitasTerakhir(),
      sesi: KODE_SESI_LATIHAN,
      langkah: skor.total + 1, // nomor soal
      judul: soal.cerita,
      mulai: mulai.toISOString(),
      selesai: selesai.toISOString(),
      durasiDetik: Math.round((selesai - mulai) / 1000),
      salah: hasil === 'benar' ? 0 : 1,
      hasil,
      dibacakan: catatan.current.dibacakan,
      petunjuk: k.petunjuk,
      catatan: [
        `tingkat:${soal.tingkat}`,
        `bantuan:${penuh ? 'penuh' : 'pudar'}`,
        `diketahui_salah:${k.salahDiketahui}`,
        `miring_salah:${k.salahMiring.length}`,
        `kewajaran:${k.kewajaran}`,
      ].join(';'),
    })
    kirimTertunda()
  }

  const selesai = status !== null
  const kunci = soal.sisi[soal.cari]
  const pembahasan = hitung(soal.cari, soal.sisi)
  const daftarPetunjuk = petunjuk(soal)
  const batasPetunjuk = penuh ? TAHAP_PETUNJUK.length : 3

  const akhiri = (hasil) => {
    const benar = hasil === 'benar'
    setStatus(hasil)
    rekamSoal(hasil)
    setBeruntun((b) => (benar ? b + 1 : 0))
    const mandiri = benar && k.petunjuk === 0 && k.salahDiketahui === 0 && k.salahMiring.length === 0 && k.kewajaran === 0
    setLancar((n) => (mandiri ? n + 1 : 0))
    setSkor((s) => ({ benar: s.benar + (benar ? 1 : 0), total: s.total + 1 }))
    // F7 refleksi pada soal kunci (setiap soal ke-3)
    if ((skor.total + 1) % SETIAP_REFLEKSI === 0) setRefleksi({ ...buatRefleksi(soal), pilih: null, teks: '' })
    if (benar) rayakan({ beruntun: beruntun + 1 })
    else semangati({ jenis: 'pembahasan' })
  }

  const nilai = (e, abaikanKewajaran = false) => {
    e?.preventDefault()
    if (selesai) return
    const n = keAngka(jawaban)
    if (!Number.isFinite(n)) return
    // F8 cek kewajaran: jawaban yang mustahil tidak langsung dinilai salah, siswa diajak memeriksa dulu
    const tidakWajar = cekKewajaran(soal, n)
    if (tidakWajar && !abaikanKewajaran) {
      if (!k.peringatan) setK((s) => ({ ...s, peringatan: tidakWajar, kewajaran: s.kewajaran + 1 }))
      return
    }
    setK((s) => ({ ...s, peringatan: null }))
    akhiri(Math.abs(n - kunci) < 0.01 ? 'benar' : 'salah')
  }

  const rekamRefleksi = () => {
    if (!refleksi?.pilih) return
    const sekarang = new Date().toISOString()
    catatAktivitas({
      jenis: 'refleksi',
      ...identitasTerakhir(),
      sesi: KODE_SESI_LATIHAN,
      langkah: skor.total, // nomor soal kunci
      judul: refleksi.tanya,
      mulai: sekarang,
      selesai: sekarang,
      durasiDetik: 0,
      salah: refleksi.pilih === refleksi.benar ? 0 : 1,
      hasil: refleksi.pilih === refleksi.benar ? 'benar' : 'salah',
      catatan: refleksi.teks.trim().slice(0, 300) || null,
    })
    kirimTertunda()
  }

  const berikutnya = () => {
    rekamRefleksi()
    setRefleksi(null)
    setMintaBantuan(false)
    setSoal(buatSoal(soal, skor.total + 1))
    setK(awalSoal(lancar < BATAS_LANCAR))
    setJawaban('')
    setStatus(null)
  }

  if (!identitas) {
    return (
      <FormKode
        tombol="Masuk & mulai latihan"
        onMasuk={() => {
          catatan.current = { mulai: new Date(), dibacakan: 0 } // waktu soal pertama dihitung setelah kenalan
          const tersimpan = skorTersimpan()
          setSkor(tersimpan)
          setSoal(buatSoal(null, tersimpan.total + 1))
          segarkan((n) => n + 1)
        }}
      />
    )
  }

  // Pertemuan 2: dibuka setelah Sesi 3 (alur.js)
  const terkunci = kunciLatihan()
  if (terkunci) return <Terkunci judul="Latihan Soal belum dibuka" pesan={terkunci} />

  const tercapai = skor.total >= TARGET_SOAL
  const tunjuk = k.tahap === 'miring' && !selesai

  return (
    <div className="grid grid-latihan">
      <section className="kartu ada-hewan">
        <HewanHidup jenis="katak" className="hinggap kanan" />
        <div className="kepala-latihan">
          <span className="nomor-sesi warna-4">Pertemuan {PERTEMUAN_LATIHAN} · Latihan</span>
          <span className="skor" aria-live="polite">
            Skor: {skor.benar} / {skor.total}
          </span>
        </div>
        <h2>Latihan Soal Sehari-hari</h2>
        {/* RMT: latihan berjenjang = Fase III (latihan konstruksi konseptual) */}
        <p className="label-rmt fase-3">
          <span className="label-rmt-langkah">Fase III · Langkah RMT 6: Berlatih & merefleksi</span>
          <span className="label-rmt-fungsi">🧠 Fungsi kognitif: mendefinisikan masalah, memodelkan, memeriksa kewajaran</span>
        </p>
        <p className="ket">
          Terapkan teorema Pythagoras pada masalah sehari-hari. Kerjakan minimal {TARGET_SOAL} soal, ya {identitas.nama}!
        </p>
        <div
          className="progres"
          role="progressbar"
          aria-label="Target soal latihan"
          aria-valuemin={0}
          aria-valuemax={TARGET_SOAL}
          aria-valuenow={Math.min(skor.total, TARGET_SOAL)}
        >
          <div style={{ width: `${(Math.min(skor.total, TARGET_SOAL) / TARGET_SOAL) * 100}%` }} />
        </div>
        <p className="ket target-latihan" aria-live="polite">
          {tercapai
            ? `🎯 Target ${TARGET_SOAL} soal tercapai! Boleh lanjut berlatih kalau masih mau.`
            : `${skor.total} dari ${TARGET_SOAL} soal dikerjakan`}
        </p>
        {beruntun >= 2 && (
          <p className="combo" key={beruntun} aria-live="polite">
            <span className="api">🔥</span> {beruntun} benar berturut-turut!
            {beruntun >= 5 && ' Luar biasa!'}
          </p>
        )}

        <p className="tingkat-soal">
          Tingkat {soal.tingkat} · {NAMA_TINGKAT[soal.tingkat]}
        </p>

        {/* F6 fading: bantuan langkah disembunyikan bila siswa sudah lancar, tetapi bisa dibuka lagi */}
        {!penuh && !selesai && (
          <p className="info-pudar">
            💪 Kamu sudah lancar, jadi langkah bantuan disembunyikan.
            <button
              type="button"
              className="kecil"
              onClick={() => {
                setMintaBantuan(true)
                setK((s) => ({ ...s, tahap: 'diketahui' }))
              }}
            >
              Tampilkan bantuan
            </button>
          </p>
        )}
        {penuh && (
          <ol className="jejak-langkah" aria-label="Langkah mengerjakan">
            {[
              ['diketahui', 'Diketahui & Ditanya'],
              ['miring', 'Sisi miring'],
              ['hitung', 'Hitung'],
            ].map(([id, nama], i) => {
              const urut = ['diketahui', 'miring', 'hitung'].indexOf(k.tahap)
              return (
                <li key={id} className={i < urut || selesai ? 'beres' : i === urut ? 'aktif' : ''}>
                  {nama}
                </li>
              )
            })}
          </ol>
        )}

        {k.tahap === 'diketahui' && !selesai ? (
          <LangkahDiketahui soal={soal} keadaan={k} ubah={setK} onBenar={() => setK((s) => ({ ...s, tahap: 'miring' }))} />
        ) : (
          <p className="soal">{soal.cerita}</p>
        )}
        <TombolBacakan
          key={soal.cerita}
          bagian={[soal.cerita]}
          label="Bacakan soal"
          onMulai={() => {
            catatan.current.dibacakan += 1
          }}
        />

        {k.tahap !== 'diketahui' && penuh && <RingkasanDiketahui soal={soal} />}

        {tunjuk && (
          <div className="langkah-bantu">
            <p className="judul-langkah">
              <span className="no-langkah">2</span> Tunjuk sisi miring
            </p>
            <p className="ket">
              Segitiga pada gambar sudah diputar. Ketuk sisi miringnya: sisi di depan tanda sudut siku-siku (kotak kecil).
            </p>
            {k.salahMiring.length > 0 && (
              <p className="umpan salah">
                Itu sisi siku-siku, karena menempel pada tanda sudut siku-siku. Cari sisi yang berhadapan dengan kotak kecil.
              </p>
            )}
          </div>
        )}

        {k.tahap === 'hitung' && penuh && k.salahMiring.length >= 2 && !selesai && (
          <p className="umpan">Sisi miringnya adalah sisi c, yang berhadapan dengan tanda sudut siku-siku.</p>
        )}

        {k.tahap === 'hitung' && (
          <form onSubmit={nilai}>
            {penuh && (
              <p className="judul-langkah">
                <span className="no-langkah">3</span> Hitung
              </p>
            )}
            <label>
              Jawaban kamu ({NAMA_SISI[soal.cari]})
              <input
                ref={masukan}
                type="text"
                inputMode="decimal"
                autoComplete="off"
                value={jawaban}
                disabled={selesai}
                onChange={(e) => {
                  setJawaban(e.target.value)
                  if (k.peringatan) setK((s) => ({ ...s, peringatan: null }))
                }}
              />
            </label>

            {k.peringatan && !selesai && (
              <div className="peringatan-wajar" role="alert">
                <p>
                  🤔 <strong>Cek kewajaran:</strong> {k.peringatan} Yakin dengan jawabanmu?
                </p>
                <div className="opsi">
                  <button
                    type="button"
                    className="hitung"
                    onClick={() => {
                      setK((s) => ({ ...s, peringatan: null }))
                      masukan.current?.focus()
                    }}
                  >
                    Perbaiki jawaban
                  </button>
                  <button type="button" onClick={() => nilai(null, true)}>
                    Tetap periksa
                  </button>
                </div>
              </div>
            )}

            {!selesai && !k.peringatan && (
              <div className="aksi">
                <button type="submit" className="hitung" disabled={!Number.isFinite(keAngka(jawaban))}>
                  Periksa
                </button>
                <button type="button" onClick={() => akhiri('menyerah')}>
                  Lihat jawaban
                </button>
              </div>
            )}

            {/* F6 petunjuk bertingkat: dibuka satu per satu */}
            {!selesai && (
              <div className="petunjuk-bertingkat">
                {daftarPetunjuk.slice(0, k.petunjuk).map((p, i) => (
                  <p key={TAHAP_PETUNJUK[i]} className="petunjuk-isi">
                    <span className="no-langkah kecil">{i + 1}</span>
                    <span>
                      <strong>{TAHAP_PETUNJUK[i]}.</strong> {p}
                    </span>
                  </p>
                ))}
                {k.petunjuk < batasPetunjuk && (
                  <button type="button" className="kecil" onClick={() => setK((s) => ({ ...s, petunjuk: s.petunjuk + 1 }))}>
                    💡 {k.petunjuk === 0 ? 'Minta petunjuk' : 'Petunjuk berikutnya'} ({k.petunjuk}/{batasPetunjuk})
                  </button>
                )}
              </div>
            )}
          </form>
        )}

        {status && (
          <div className="umpan-maskot" key={`${status}-${skor.total}`}>
            <div className="maskot-wadah">
              {status === 'benar' && <Konfeti />}
              <Maskot suasana={status === 'benar' ? 'senang' : 'mikir'} ukuran={64} />
            </div>
            {status === 'benar' && (
              <p className="umpan benar">
                Benar! {soal.cari} = {kunci}.
              </p>
            )}
            {status === 'salah' && (
              <p className="umpan salah">
                Belum tepat. Jawaban kamu {jawaban}, seharusnya {kunci}.
              </p>
            )}
            {status === 'menyerah' && (
              <p className="umpan">
                Jawabannya {soal.cari} = {kunci}.
              </p>
            )}
          </div>
        )}

        {selesai && (
          <div className="hasil">
            <p className="jawaban">Pembahasan</p>
            <ol>
              {pembahasan.langkah.map((l) => (
                <li key={l}>
                  <code>{l}</code>
                </li>
              ))}
            </ol>
            <p className="ket kewajaran">✔ {kalimatKewajaran(soal)}</p>
          </div>
        )}

        {/* F7 refleksi "Mengapa…?" pada soal kunci */}
        {selesai && refleksi && (
          <div className="refleksi">
            <p className="judul-langkah">🧠 Refleksi</p>
            <p className="cek-tanya">{refleksi.tanya}</p>
            <div className="opsi opsi-tegak">
              {refleksi.opsi.map((o) => (
                <button
                  key={o}
                  type="button"
                  disabled={!!refleksi.pilih}
                  className={refleksi.pilih && o === refleksi.benar ? 'aktif' : refleksi.pilih === o ? 'keliru' : ''}
                  onClick={() => setRefleksi((r) => ({ ...r, pilih: o }))}
                >
                  {o}
                </button>
              ))}
            </div>
            {refleksi.pilih && (
              <>
                <p className={`umpan ${refleksi.pilih === refleksi.benar ? 'benar' : 'salah'}`}>
                  {refleksi.pilih === refleksi.benar ? 'Tepat! ' : 'Belum tepat. '}
                  {refleksi.jelas}
                </p>
                <label>
                  Jelaskan dengan kata-katamu sendiri (boleh singkat, tidak wajib)
                  <textarea
                    rows={2}
                    maxLength={300}
                    value={refleksi.teks}
                    onChange={(e) => setRefleksi((r) => ({ ...r, teks: e.target.value }))}
                  />
                </label>
              </>
            )}
          </div>
        )}

        {selesai && (
          <button type="button" className="hitung tombol-berikutnya" onClick={berikutnya} disabled={refleksi && !refleksi.pilih}>
            Soal berikutnya
          </button>
        )}
        {selesai && refleksi && !refleksi.pilih && <p className="ket">Jawab pertanyaan refleksi dulu, ya.</p>}
      </section>

      <section className="kartu gambar">
        <h2>Gambar</h2>
        <SegitigaPutar
          key={soal.cerita}
          sisi={soal.sisi}
          cari={soal.cari}
          orientasi={soal.orientasi}
          sembunyikan={!selesai}
          tampilLabel={k.tahap === 'hitung' || selesai}
          pilihan={{ salah: k.salahMiring }}
          onPilih={
            tunjuk
              ? (sisi) => {
                  if (sisi === 'c') setK((s) => ({ ...s, tahap: 'hitung' }))
                  else
                    setK((s) => {
                      const salahMiring = s.salahMiring.includes(sisi) ? s.salahMiring : [...s.salahMiring, sisi]
                      // setelah 2 sisi keliru, hanya tersisa sisi miring: langsung ditunjukkan
                      return { ...s, salahMiring, tahap: salahMiring.length >= 2 ? 'hitung' : s.tahap }
                    })
                }
              : undefined
          }
        />
        <p className="ket">
          {selesai
            ? `Sisi ${soal.cari} = ${bulat(kunci)}.`
            : k.tahap === 'diketahui'
              ? 'Label sisi muncul setelah langkah 1 dan 2.'
              : tunjuk
                ? 'Ketuk sisi miring pada segitiga ini.'
                : `Cari panjang sisi yang berwarna (${soal.cari}).`}
        </p>
      </section>
    </div>
  )
}
