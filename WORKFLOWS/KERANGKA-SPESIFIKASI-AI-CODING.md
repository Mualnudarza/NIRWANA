---
id: KERANGKA-SPESIFIKASI-AI-CODING
title: "KERANGKA SPESIFIKASI AI CODING"
type: concept
tags:
  - ai-coding
  - rekayasa-perangkat-lunak
  - spesifikasi
  - standardisasi
  - 10-agen
aliases:
  - AI-CODING-FRAMEWORK
  - THE-4-FILES-FRAMEWORK
  - SPESIFIKASI-AI-CODING
created: 2026-10-25
updated: 2026-11-01
status: evergreen
summary: Metodologi penyusunan arahan tertulis pra-koding (The 4 Files Framework) untuk mengeliminasi asumsi liar agen AI dan memastikan konsistensi rekayasa perangkat lunak.
---

# KERANGKA SPESIFIKASI AI CODING (THE 4 FILES FRAMEWORK)

## 1. Hakikat & Masalah yang Diselesaikan

Ketika agen koding AI (Claude Code, Cursor, Codex, Windsurf) diminta membangun suatu sistem perangkat lunak tanpa spesifikasi tertulis, AI memulai setiap sesi kerja dari nol konteks (*zero context*). AI tidak mengetahui target audiens, standar estetika visual, maupun arsitektur kode yang diinginkan.

Ketiadaan konteks ini memicu kegagalan sistemik:
- **Tebakan Acak (*Random Guessing*)**: AI menebak apa yang harus dibangun, dan setiap sesi menghasilkan variasi tebakan yang berbeda.
- **Inkonsistensi Antarmuka**: Halaman yang dibangun terlihat seolah dirancang oleh pengembang berbeda-beda.
- **Degradasi Skalabilitas**: Kode menjadi rapuh, tumpang tindih, dan mudah rusak seiring bertambahnya kompleksitas fitur.

Solusi definitif adalah **The 4 Files Framework**: empat berkas spesifikasi Markdown yang ditulis sekali, disimpan di dalam repositori proyek, dan dijadikan referensi wajib (*written brief*) yang dibaca AI sebelum menulis satu baris kode pun.

---

## 2. Struktur Arsitektur dan Penempatan Berkas

Struktur direktori memisahkan secara tegas antara aturan operasional tingkat akar (*root*) dan spesifikasi teknis di folder `docs/`:

```text
my-app/
├── docs/
│   ├── PRD.md                       # File 01: Apa yang dibangun dan tujuannya
│   ├── DESIGN-SYSTEM.md             # File 02: Bagaimana tampilan dan visualnya
│   └── ARCHITECTURE.md              # File 03: Bagaimana sistem dibangun dan terhubung
├── AGENTS.md                        # File 04: Aturan operasional yang dipatuhi AI
├── CLAUDE.md                        # Root Bridge: Memuat @AGENTS.md
└── README.md                        # Root Guide: Panduan orientasi pengembang manusia
```

### 2.1 Kebijakan Root vs Docs
- `AGENTS.md` WAJIB diletakkan pada akar repositori (*root*), bukan di dalam `docs/`, karena perkakas AI secara otomatis mencari panduan agen di root folder.
- `CLAUDE.md` diletakkan di root dan berisi satu baris instruksi: `@AGENTS.md`. Baris ini memastikan Claude Code memuat seluruh aturan `AGENTS.md` pada setiap sesi.
- Catatan Kompatibilitas Versi: Claude Code v2.1.277+ dapat membaca `AGENTS.md` secara mandiri jika tidak terdapat `CLAUDE.md`. Namun begitu `CLAUDE.md` hadir, Claude Code memprioritaskan membaca `CLAUDE.md`. Oleh karena itu, jembatan satu baris `@AGENTS.md` adalah konfigurasi teraman untuk interoperabilitas lintas alat (Claude Code, Cursor, Codex).
- Pemuatan Konteks Spesifik: Pada prompt tugas tertentu, panggil dokumen relevan menggunakan sintaks `@`, contoh: `@docs/PRD.md kerjakan implementasi fitur 1`.

---

## 3. Urutan Penulisan Dokumen Spesifikasi

Setiap berkas dibangun di atas landasan berkas sebelumnya. Penulisan WAJIB didahului oleh wawancara klarifikasi dan mengikuti urutan linier:

```mermaid
flowchart LR
    G0["00. Wawancara Pra-Spesifikasi<br/>(GRILL-ME: AskUserQuestion)"] --> F1["01. PRD.md<br/>(Apa yang dibuat & tujuannya)"]
    F1 --> F2["02. DESIGN-SYSTEM.md<br/>(Bagaimana tampilannya)"]
    F2 --> F3["03. ARCHITECTURE.md<br/>(Bagaimana dibangunnya)"]
    F3 --> F4["04. AGENTS.md<br/>(Aturan yang dipatuhi AI)"]
```

### 3.0 Gerbang Wawancara Wajib Pra-Spesifikasi (GRILL-ME Integration)
Sebelum dokumen apa pun ditulis, agen dilarang menebak ruang lingkup dan asumsi bisnis. Wawancara interaktif terstruktur WAJIB dijalankan terlebih dahulu melalui widget `AskUserQuestion` untuk mengunci:
1. Batasan MVP dan pengecualian mutlak (`Out of Scope`).
2. Karakter visual, palet hex primer/aksen, dan tipografi.
3. Arsitektur framework, metode autentikasi, dan basis data.
4. Protokol rahasia (.env), validasi batas server, dan aturan AI.

Hasil wawancara ini menjadi dasar parameter deterministik untuk menyusun 4 berkas spesifikasi di bawah.

### 3.1 Berkas 01: docs/PRD.md (Product Requirements Document)
Mendefinisikan apa yang dibangun, untuk siapa, dan batasannya. Mencegah AI membangun fitur yang tidak relevan.
1. **01 Product Overview**: Nama aplikasi, tagline satu kalimat, dan deskripsi esensial 2-3 kalimat (apa produk ini, siapa yang dibantu, apa keunggulannya).
2. **02 Problem**: Masalah konkret dan titik friksi nyata yang dialami pengguna.
3. **03 Goal**: Satu hasil akhir kuantitatif yang terukur (misal: "Membantu pengguna menerbitkan portofolio dalam waktu kurang dari 10 menit").
4. **04 Target Users**: Daftar segmen persona pengguna yang dituju.
5. **05 Core Features (Version 1)**: Fitur wajib untuk rilis awal (MVP). Harus dijaga sangat ketat dan terfokus.
6. **06 Out of Scope (for now)**: Daftar fungsionalitas yang secara sadar TIDAK dibangun pada versi ini. Bagian ini adalah rem paling krusial untuk mencegah AI membangun modul berlebih (misal: membangun sistem dasbor admin penuh ketika hanya diminta halaman registrasi).
7. **07 Success Metrics**: Indikator kuantitatif keberhasilan produk (misal: 1.000 pengguna aktif dalam 3 bulan, konversi onboarding 50%).

### 3.2 Berkas 02: docs/DESIGN-SYSTEM.md (Visual Rules)
Mendefinisikan warna, font, skala jarak, komponen, dan tata letak. Mencegah tampilan antarmuka terlihat tidak konsisten.
1. **01 Brand Identity**: 3 hingga 5 kata sifat pengarah rasa visual (contoh: "Clean, modern, confident, friendly").
2. **02 Colour Palette**: Tabel heksadesimal pasti untuk setiap peruntukan (Primary `#0A0A0A`, Accent `#F26B1D`, Secondary `#2563EB`, Background `#FAFAFA`, Success `#22C55E`, Error `#EF4444`, Muted `#687280`). Kode heksadesimal bersifat deterministik; kata "biru" memiliki ratusan arti bagi AI, sedangkan `#2563EB` hanya bermakna satu warna pasti.
3. **03 Typography**: Font family (Inter), hierarki ukuran piksel dan ketebalan font: H1 (48px Bold), H2 (36px Semibold), H3 (24px Semibold), Body (16px Regular), Caption (14px Regular).
4. **04 Spacing**: Skala berbasis kelipatan 8px (4, 8, 16, 24, 32, 48, 64px).
5. **05 Border Radius**: Elemen kecil/input/badge (8px), kartu (12px), tombol (8px).
6. **06 Components**: Aturan visual tombol utama (aksen, radius 8px, teks putih), tombol sekunder (latar putih, border 1px abu-abu), dan input (border 1px abu-abu, radius 8px, border aksen saat fokus).
7. **07 Icons**: Pustaka ikon standar Lucide React, jenis line icons murni, ketebalan seragam 1.5px stroke.
8. **08 Breakpoints**: Mobile (< 640px), Tablet (640px - 1024px), Desktop (> 1024px).
9. **Aturan Mutlak**: Selalu utamakan mobile-first, dan dilarang keras menggunakan warna di luar palet resmi.

### 3.3 Berkas 03: docs/ARCHITECTURE.md (System Blueprint)
Menjelaskan struktur teknis dan bagaimana seluruh sub-sistem terhubung. Mencegah AI menempatkan berkas sembarangan, memasang basis data ganda, atau merekonstruksi modul yang telah ada.
1. **01 System Overview**: Diagram aliran arsitektur makro: Klien (web/mobile) -> Frontend -> Backend & API -> Layanan Eksternal.
2. **02 Tech Stack**: Tabel alat resmi per fungsi (Frontend, Backend, Auth, Payments, Email, Analytics, Deployment). AI dilarang memasang alat baru di luar tabel ini.
3. **03 Project Structure**: Denah hierarki folder proyek (`app/`, `components/`, `lib/`, `hooks/`, `services/`, `types/`, `public/`, `docs/`).
4. **04 Data Flow**: Alur pemrosesan 5 langkah: 1. Interaksi pengguna -> 2. Pengiriman request ke backend -> 3. Pemrosesan & penyimpanan data -> 4. Respons kembali ke klien -> 5. Pembaruan status UI.
5. **05 Scalability**: Menjaga kode dalam modul terpisah dan terisolasi; dilarang menambah dependensi baru tanpa memperbarui dokumen arsitektur ini.

### 3.4 Berkas 04: AGENTS.md (Agent Operational Rules)
Manual orientasi (*onboarding doc*) yang dibaca AI setiap sesi kerja. Berisi aturan kerja dan penunjuk ke tiga berkas lainnya.
1. **01 Purpose**: Pernyataan tujuan berkas sebagai aturan baku kerja AI.
2. **02 Before You Start**: Checklist sebelum menulis kode:
   - Baca `docs/PRD.md` untuk memahami produk dan batasan lingkup.
   - Baca `docs/DESIGN-SYSTEM.md` sebelum membangun antarmuka.
   - Baca `docs/ARCHITECTURE.md` sebelum membuat berkas atau menambah pustaka.
   - Periksa komponen yang sudah ada sebelum membuat komponen baru.
3. **03 General Rules**: Wajib TypeScript; ikuti design system persis tanpa warna/font baru; gunakan ulang komponen; terapkan satu fungsi per komponen; jangan buat berkas tak perlu; hanya bangun apa yang ada di PRD.
4. **04 Code Guidelines**: Komponen fungsional; penamaan lugas; tangani status loading, error, dan kosong; pastikan responsif di ponsel.
5. **05 Security**: Jangan pernah membocorkan rahasia di kode; gunakan `.env` untuk variabel sensitif; validasi seluruh input pengguna di batas server.
6. **06 Useful Commands**: Daftar perintah instalasi, server dev, build, dan test (`npm install`, `npm run dev`, `npm run build`, `npm run test`).
7. **07 When Unsure**: Periksa folder `docs/` terlebih dahulu; amati pola kode eksisting; tanyakan kepada pengguna sebelum melakukan perubahan besar.

---

## 4. Ekstensi Spesifikasi Lanjutan (Next Level Components)

Untuk proyek tingkat produksi, tambahkan empat berkas pendukung:
- **docs/CODE-STYLE.md**: Standar penamaan, urutan impor, dan modularitas fungsi.
- **docs/SECURITY.md**: Standar penanganan rahasia (.env), validasi Zod, autentikasi, dan otorisasi.
- **docs/TESTING.md**: Strategi pengujian otomatis, ambang batas coverage, dan verifikasi CI/CD.
- **README.md**: Panduan orientasi untuk pengembang manusia.

---

## 5. Generator Shortcut Prompt

Jika ingin AI menyusun draf awal seluruh berkas secara cepat, gunakan template prompt berikut:

```text
Saya sedang membangun [deskripsikan aplikasi dalam 2 hingga 3 kalimat konkret]. Aplikasi ini ditujukan untuk [sebutkan siapa target pengguna utama dan masalahnya].

Berdasarkan struktur baku kerangka 4 berkas spesifikasi, susunlah draf lengkap untuk:
1. docs/PRD.md
2. docs/DESIGN-SYSTEM.md
3. docs/ARCHITECTURE.md
4. AGENTS.md

Pertahankan struktur judul dan penomoran resmi.
Gunakan nilai pasti (kode Hex warna, ukuran piksel font dan jarak 8px, daftar dependensi resmi).
Jangan gunakan karakter emoji apa pun.
Sebelum menulis draf berkas, ajukan maksimal 5 pertanyaan klarifikasi terpenting jika terdapat detail kunci yang belum jelas.
```

---

## 6. Empat Kesalahan Fatal yang Wajib Dihindari

1. **Bersifat Ambigu (*Being Vague*)**:
   Instruksi seperti "buat agar terlihat modern" tidak bermakna bagi AI. Gunakan nilai kuantitatif pasti: kode hex, ukuran piksel, dan nama pustaka terdaftar.
2. **Menulis Esai Naratif (*Writing an Essay*)**:
   Format butir (*bullet points*) dan tabel jauh lebih efektif. AI mematuhi instruksi ringkas berbutir dengan akurasi jauh lebih tinggi dibanding paragraf panjang.
3. **Dokumen Ditinggalkan (*Abandoning Living Documents*)**:
   Berkas spesifikasi adalah dokumen hidup. Jika tech stack berganti, fitur bergeser, atau warna disesuaikan, perbarui berkas spesifikasi terlebih dahulu sebelum menyentuh kode.
4. **Mengabaikan Bagian Out of Scope (*Skipping Out of Scope*)**:
   Melewatkan `Out of Scope` adalah penyebab utama AI membangun fitur liar di luar rencana.

---

## 7. Penyelarasan Sistem 10 Agen MUALNURDARZA

| Berkas Spesifikasi | Lokasi | Agen Penanggung Jawab | Direktorat | Fokus Tugas |
|---|---|---|---|---|
| `PRD.md` | `docs/` | `ANALIS` | Direktorat I (Bisnis) | Definisi masalah, cakupan MVP, Out of Scope, KPI |
| `README.md` | Root | `KURATOR` & `ANALIS` | Direktorat I (Bisnis) | Dokumentasi repositori, onboarding manusia |
| `DESIGN-SYSTEM.md` | `docs/` | `PERANCANG` | Direktorat II (Rekayasa) | UI tokens, palet hex, skala 8px, komponen |
| `ARCHITECTURE.md` | `docs/` | `PEREKAYASA` | Direktorat II (Rekayasa) | Topologi sistem, tech stack resmi, denah folder |
| `CODE-STYLE.md` | `docs/` | `PEREKAYASA` | Direktorat II (Rekayasa) | Konvensi penamaan, linting, pola modular |
| `SECURITY.md` | `docs/` | `PENGUJI` | Direktorat III (Mutu) | Model ancaman, validasi Zod, sanitasi data |
| `TESTING.md` | `docs/` | `PENGUJI` & `AUDITOR` | Direktorat III (Mutu) | Piramida uji, verifikasi regresi, ambang QA |
| `AGENTS.md` / `CLAUDE.md` | Root | `ORKESTRATOR` | Lintas Direktorat | Pre-flight checklist, aturan operasional AI |

---

## 8. Catatan Terkait / Rujukan Silang

- [[SOP-SPESIFIKASI-SISTEM]]
- [[VAULT-GOVERNANCE]]
- [[DUAL-FRAMEWORK-KARPATHY]]
- [[PROTOKOL-ROLLBACK]]
