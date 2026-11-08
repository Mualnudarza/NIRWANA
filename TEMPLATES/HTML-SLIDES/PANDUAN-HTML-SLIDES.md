# PANDUAN PENGGUNAAN DAN KUSTOMISASI TEMPLATE SLIDE HTML

Dokumen ini memuat panduan komprehensif bagi Agen `VISUALISATOR` (Direktorat IV) dan `PERANCANG` (Direktorat II) dalam mengoperasikan, memodifikasi, serta merombak gaya visual (*style revamping*) dari koleksi template slide HTML di dalam vault `MUALNURDARZA`.

---

## 1. Katalog & Arketipe Template

Koleksi template ini diisolasi di dalam direktori `TEMPLATES/HTML-SLIDES/` dan mencakup 5 arketipe visual:

| Nama Direktori | Arketipe Visual | Arsitektur Teknis | Target Penggunaan |
| :--- | :--- | :--- | :--- |
| `BLUE-PROFESSIONAL` | Corporate Consulting / B2B SaaS | Fluid Viewport (Space Grotesk + Inter) | Tinjauan kuartalan, proposal eksekutif, analisis pasar |
| `EDITORIAL-FOREST` | Monograf Klasik / Jurnal Naratif | `<deck-stage>` (Cinzel + Cormorant) | Kajian strategis, laporan mendalam, rilis tahunan |
| `MONOCHROME` | Archival Ledger / Minimalis Hitam-Gading | Fluid Viewport (Jost + Lora Italic) | Sintesis akademik, white paper, audit hukum |
| `NEO-GRID-BOLD` | Neo-Brutalism / Grid 12x8 Elektrik | `<deck-stage>` (Space Grotesk + Neon) | Peluncuran produk teknologi, keynote pengembang |
| `SIGNAL` | Institutional Briefing / Dwi-Permukaan | Fluid Viewport (Source Serif 4 + Gold) | Rapat dewan direksi, komite investasi, paparan resmi |

---

## 2. Arsitektur Teknis & Runtime

### A. Komponen Bersama: `<deck-stage>` (`SHARED/DECK-STAGE.js`)
- Runtime web component mandiri seberat 71 KB yang menangani:
  - *Viewport auto-scaling*: Menyesuaikan kanvas 1920x1080 ke resolusi layar apa pun dengan letterboxing otomatis.
  - *Keyboard navigation*: Tombol panah kiri/kanan, spasi, Home, End.
  - *Print CSS*: Format siap ekspor PDF 1 halaman per slide tanpa margin browser yang merusak tata letak.
  - *Speaker notes & rails*: Dukungan catatan presenter internal.

### B. Model Fluid Viewport
- Model yang menggunakan satuan `vw`, `vh`, dan fungsi CSS `clamp()` (`BLUE-PROFESSIONAL`, `MONOCHROME`, `SIGNAL`).
- Memberikan fleksibilitas tata letak responsif penuh dengan navigasi skrip vanilla bawaan.

---

## 3. Protokol Perombakan Gaya Visual (Style Revamping)

Sesuai arahan pengguna untuk merombak gaya visual di masa mendatang, seluruh penyesuaian wajib mengikuti metodologi berikut:

### Langkah 1: Isolasi ke Folder Deliverable
Jangan pernah memodifikasi langsung berkas induk di `TEMPLATES/HTML-SLIDES/`. Buat salinan berkas `TEMPLATE.html` ke dalam direktori deliverable aktif:
```text
DELIVERABLES/<NAMA-PROYEK>/SLIDE-PRESENTASI.html
```

### Langkah 2: Modifikasi Token Desain (CSS Variables)
Setiap template dikendalikan oleh blok `:root` di bagian atas dokumen. Modifikasi variabel berikut untuk mengubah tema secara menyeluruh:
1. **Palet Warna Surface & Ink**:
   - Ganti `--bg`, `--c-dark`, `--c-light` untuk mengubah nuansa latar belakang.
   - Ganti `--primary`, `--c-accent`, `--c-volt` untuk mengubah warna sorotan utama.
2. **Tipografi & Hirarki**:
   - Sesuaikan `@import` Google Fonts atau font lokal.
   - Perbarui token font keluarga seperti `--font-display`, `--font-serif`, dan `--font-sans`.
   - Gunakan aturan letter-spacing negatif untuk tajuk besar bergaya sans-serif modern (`letter-spacing: -0.03em`).

### Langkah 3: Menghilangkan Elemen yang Tidak Diperlukan (YAGNI)
- Hapus slide yang tidak memiliki relevansi naratif dengan proyek.
- Kurangi dekorasi geometris jika konten membutuhkan densitas tinggi.

---

## 4. Ekspor ke PDF Berkualitas Tinggi

Untuk menghasilkan berkas presentasi PDF resmi:
1. Buka berkas HTML di peramban (Chrome, Edge, atau Chromium).
2. Tekan pintasan cetak `Ctrl + P`.
3. Pilih tujuan: **Save as PDF** / **Simpan sebagai PDF**.
4. Atur tata letak: **Landscape**.
5. Atur ukuran kertas: **16:9** atau **A4 Landscape**.
6. Atur margin: **None** (Nir-margin).
7. Centang opsi: **Background graphics** (Grafik latar belakang).
8. Simpan berkas hasil ekspor ke `DELIVERABLES/<NAMA-PROYEK>/<NAMA-BERKAS>.pdf`.

---

## 5. Kepatuhan Aturan Utama Vault MUALNURDARZA

1. **Larangan Mutlak Emoji**:
   - Seluruh teks, judul slide, diagram, komentar kode, dan catatan presenter dilarang keras menyematkan karakter emoji atau emoticon apa pun.
2. **Format Penamaan Huruf Kapital**:
   - Berkas dan folder baru wajib menggunakan format huruf kapital dengan pemisah tanda hubung tunggal (contoh: `SLIDE-LAPORAN-Q3.html`).
3. **Penyajian Diagram**:
   - Jika slide memuat diagram alur proses, gunakan format SVG bersih atau sematkan blok Mermaid yang dirender.
