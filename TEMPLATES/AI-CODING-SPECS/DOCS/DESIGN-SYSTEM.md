# DESIGN SYSTEM

Dokumen Penanggung Jawab: PERANCANG (Direktorat II: Teknologi & Rekayasa)
Target Pembaca AI: Claude Code, Cursor, Codex, dan seluruh instans agen koding.

---

## 01 Brand Identity
[3 hingga 5 kata kunci penentu karakter visual. Contoh: Bersih, modern, presisi, minimalis, tegas]

## 02 Colour Palette
Dilarang menggunakan nilai warna arbitrer di luar tabel heksadesimal ini:

| Nama Token   | Nilai Hex | Peruntukan Elemen |
|---|---|---|
| Primary      | #0A0A0A   | Teks utama, elemen kunci antarmuka, header |
| Accent       | #F26B1D   | Tombol aksi utama (CTA), tautan aktif, aksen fokus |
| Secondary    | #2563EB   | Tombol aksi sekunder, lencana informasi |
| Background   | #FAFAFA   | Latar belakang kanvas halaman utama |
| Surface      | #FFFFFF   | Latar belakang kartu, modal dialog, panel melayang |
| Border       | #E5E7EB   | Garis pembatas kontainer, pembagi tabel, border input |
| Success      | #22C55E   | Status berhasil, indikator positif, konfirmasi |
| Error        | #EF4444   | Pesan kesalahan fatal, aksi destruktif, peringatan |
| Muted        | #6B7280   | Teks sekunder, label pembantu, placeholder |

## 03 Typography
- **Font Family Utama:** Inter, sans-serif
- **Font Family Monospace:** JetBrains Mono, monospace (untuk blok kode & data teknis)
- **H1 (Display):** 48px, Bold, Line-height 1.2, Letter-spacing -0.02em
- **H2 (Section):** 36px, Semibold, Line-height 1.25, Letter-spacing -0.01em
- **H3 (Sub-section):** 24px, Semibold, Line-height 1.3
- **Body (Regular):** 16px, Regular, Line-height 1.5
- **Caption / Small:** 14px, Regular, Line-height 1.4
- **Micro / Badge:** 12px, Medium, Line-height 1.3

## 04 Spacing
Gunakan kelipatan skala 8px secara konsisten:
- 4px  (0.5x): Jarak mikro internal lencana dan ikon inline
- 8px  (1x): Jarak antar elemen kecil dalam komponen (gap kecil)
- 16px (2x): Padding internal input, tombol, dan jarak antar baris
- 24px (3x): Padding kartu konten dan kontainer sedang
- 32px (4x): Jarak antar seksi vertikal dalam kartu besar
- 48px (6x): Margin pemisah antar modul besar
- 64px (8x): Ruang kosong seksi utama halaman web

## 05 Border Radius
- Elemen Kecil (lencana, tag, tombol kecil): 6px atau 8px
- Input & Form Fields: 8px
- Tombol Utama & Sekunder: 8px
- Kartu & Panel Kontainer: 12px
- Modal Dialog: 16px

## 06 Components
- **Primary Button:** Latar belakang Accent (#F26B1D), teks putih tebal, radius 8px, transisi halus, efek hover saturasi lebih gelap.
- **Secondary Button:** Latar belakang Surface (#FFFFFF), border 1px solid Border (#E5E7EB), teks Primary (#0A0A0A), radius 8px.
- **Destructive Button:** Latar belakang Error (#EF4444), teks putih, radius 8px.
- **Input Field:** Latar Surface (#FFFFFF), border 1px solid Border (#E5E7EB), teks Primary, radius 8px, padding 8px 12px. Pada kondisi fokus: border beralih ke Accent (#F26B1D) dengan ring halus.
- **Card:** Latar Surface (#FFFFFF), border 1px solid Border (#E5E7EB), radius 12px, padding 24px, bayangan halus (soft shadow).

## 07 Icons
- Pustaka Ikon Standar: Lucide React (atau Lucide Icons).
- Gaya Garis: Murni outline (line icons), ketebalan garis (stroke width) seragam 1.5px.
- Ukuran Standar: 16px (inline teks), 20px (tombol dan input), 24px (navigasi utama).

## 08 Breakpoints
- **Mobile:** Lebar layar di bawah 640px
- **Tablet:** Lebar layar antara 640px hingga 1024px
- **Desktop:** Lebar layar di atas 1024px

## 09 Aturan Mutlak Antarmuka
1. Dilarang keras menggunakan warna acak selain palet yang telah ditetapkan.
2. Wajib menerapkan prinsip Mobile-First: setiap halaman harus teruji berfungsi utuh pada layar ponsel pintar.
3. Dilarang menyematkan karakter emoji pada tombol, judul, maupun teks status UI; gunakan ikon Lucide terstandarisasi.
