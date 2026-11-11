---
name: REQUIREMENTS-ENGINEERING
description: Standar rekayasa kebutuhan formal dan perancangan sistem informasi berbasis The 4 Files Framework yang mengintegrasikan wawancara interaktif GRILL-ME pra-spesifikasi.
---

# PANDUAN OPERASIONAL SKILL REQUIREMENTS-ENGINEERING

Modul ini memandu agen ANALIS (Direktorat I: Bisnis & Pengetahuan) dan tim rekayasa MUALNURDARZA dalam merencanakan, merumuskan, dan menyusun spesifikasi sistem informasi secara komprehensif. Modul ini memadukan metodologi wawancara terstruktur **GRILL-ME** dengan **Kerangka Spesifikasi AI Coding Modern (The 4 Files Framework)** serta standar formal enterprise (BRD, FRD, RTM, RACI+).

---

## 1. Prinsip Utama: Wawancara Wajib Pra-Spesifikasi (Think Before Specifying)

Mengacu pada prinsip anti-bias Karpathy Business Analyst (*Think Before Specifying*):
**AGEN DILARANG KERAS langsung membuat atau menulis berkas spesifikasi (PRD, DESIGN-SYSTEM, ARCHITECTURE, AGENTS, atau BRD/FRD) sebelum menjalankan wawancara interaktif terstruktur menggunakan tool `AskUserQuestion`.**

### Alasan Penguncian:
Tanpa wawancara klarifikasi awal, AI akan mengasumsikan detail yang tidak jelas (*zero-context guessing*), memicu 4 kesalahan fatal:
1. **Bersifat Ambigu (*Being Vague*)**: Menghasilkan deskripsi subjektif seperti "modern" tanpa kode Hex pasti.
2. **Melewatkan Out of Scope**: AI membangun modul liar yang tidak dibutuhkan pengguna karena batasan penolakan tidak dipatok sejak awal.
3. **Arsitektur Liar**: AI memasang dependensi sembarangan karena tech stack tidak dikunci.
4. **Dokumen Esai**: AI menulis paragraf naratif panjang alih-alih aturan terstruktur yang dapat dipatuhi koding agent.

---

## 2. Alur Eksekusi Terpadu: GRILL-ME x REQUIREMENTS-ENGINEERING

Ketika skill `requirements-engineering` dipicu atau pengguna meminta merencanakan sistem informasi:

```text
+-------------------------------------------------------------------------+
| TAHAP 1: ASESMEN INTAKE & PEMETAAN FRONTIER                             |
| Identifikasi ide awal aplikasi, domain masalah, dan target pengguna.   |
+-------------------------------------------------------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
| TAHAP 2: WAWANCARA INTERAKTIF GRILL-ME (Via Tool AskUserQuestion)      |
| Ajukan 1 s.d. 4 pertanyaan frontier terbuka untuk mengunci parameter    |
| kritis (Lingkup/Out of Scope, Desain/Hex, Tech Stack, Aturan Agen).     |
+-------------------------------------------------------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
| TAHAP 3: KONSOLIDASI KEPUTUSAN & RINGKASAN FRONTIER                     |
| Sajikan ringkasan parameter yang disepakati pengguna sebelum koding.    |
+-------------------------------------------------------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
| TAHAP 4: PENYUSUNAN DOKUMEN BERTAHAP (THE 4 FILES FRAMEWORK)            |
| Susun berurutan: PRD.md -> DESIGN-SYSTEM.md -> ARCHITECTURE.md ->       |
| AGENTS.md & CLAUDE.md. (Tambahkan BRD/FRD/RTM jika enterprise formal).  |
+-------------------------------------------------------------------------+
```

---

## 3. Matriks Pertanyaan Wawancara Pra-Spesifikasi (Tool AskUserQuestion)

Setiap sesi perencanaan sistem WAJIB mengelompokkan keputusan ke dalam 4 domain frontier menggunakan parameter terstruktur pada `AskUserQuestion`:

### 3.1 Domain 1: Batasan Lingkup & Out of Scope (Mencegah Overengineering)
- **Header**: `Lingkup MVP` (maksimal 12 karakter)
- **Fokus Pertanyaan**: Mengunci apa yang secara eksplisit DITOLAK untuk versi satu.
- **Contoh Opsi**:
  - Opsi A `(Recommended)`: "Fokus Alur Inti Saja (Tolak Dasbor Admin, Multi-Role, & Payment Gateway untuk V1)"
  - Opsi B: "Sertakan Dasbor Admin Dasar (Memperpanjang estimasi dan dependensi awal)"

### 3.2 Domain 2: Bahasa Visual & Identitas Desain (Mencegah Ambiguitas)
- **Header**: `Tema Desain` (maksimal 12 karakter)
- **Fokus Pertanyaan**: Menentukan karakter visual, palet warna dengan kode Hex pasti, dan tipografi.
- **Contoh Opsi**:
  - Opsi A `(Recommended)`: "Monokrom Minimalis Modern (Primary #0A0A0A, Accent #F26B1D, Font Inter)"
  - Opsi B: "Corporate Clean Navy (Primary #0F172A, Accent #2563EB, Font Inter)"

### 3.3 Domain 3: Topologi Arsitektur & Tech Stack (Mencegah Dependensi Liar)
- **Header**: `Tech Stack` (maksimal 12 karakter)
- **Fokus Pertanyaan**: Mengunci framework frontend, backend, basis data, dan metode autentikasi.
- **Contoh Opsi**:
  - Opsi A `(Recommended)`: "Next.js App Router + TypeScript + Tailwind + Supabase (Database & Auth)"
  - Opsi B: "TALL Stack: Laravel + Livewire + Alpine.js + Tailwind + PostgreSQL"
  - Opsi C: "Vite React SPA + Fastify/Node.js + SQLite/PostgreSQL"

### 3.4 Domain 4: Keamanan & Tata Tertib Agen AI
- **Header**: `Aturan Agen` (maksimal 12 karakter)
- **Fokus Pertanyaan**: Mengunci protokol keamanan lingkungan (.env), batasan modifikasi file, dan strategi pengujian.
- **Contoh Opsi**:
  - Opsi A `(Recommended)`: "Strict TypeScript + Zod Server Validation + Pre-flight Docs Checklist"
  - Opsi B: "Rapid Prototype Mode (Validasi standar tanpa strict testing pipeline)"

---

## 4. Struktur Penempatan Berkas Proyek & Sumber Template

Seluruh penyusunan spesifikasi WAJIB merujuk dan menyalin berkas template resmi dari direktori master vault:
`E:\WORKSPACE\MUALNURDARZA\TEMPLATES\AI-CODING-SPECS/`

Rujukan operasional eksekusi: `.claude/skills/AI-CODING-SPECS/SKILL.md`

Setelah wawancara GRILL-ME tuntas, berkas spesifikasi ditempatkan sesuai aturan letak:

```text
my-app/
├── docs/
│   ├── PRD.md                       # File 01: Disalin dari TEMPLATES/AI-CODING-SPECS/DOCS/PRD.md
│   ├── DESIGN-SYSTEM.md             # File 02: Disalin dari TEMPLATES/AI-CODING-SPECS/DOCS/DESIGN-SYSTEM.md
│   └── ARCHITECTURE.md              # File 03: Disalin dari TEMPLATES/AI-CODING-SPECS/DOCS/ARCHITECTURE.md
├── AGENTS.md                        # File 04: Disalin dari TEMPLATES/AI-CODING-SPECS/AGENTS.md (Root)
├── CLAUDE.md                        # Root Bridge: Disalin dari TEMPLATES/AI-CODING-SPECS/CLAUDE.md (@AGENTS.md)
└── README.md                        # Root Guide: Disalin dari TEMPLATES/AI-CODING-SPECS/README.md
```

### Aturan Letak Root vs Docs:
- `AGENTS.md` WAJIB diletakkan pada akar repositori (*root*), bukan di dalam `docs/`, karena perkakas AI secara otomatis mencari panduan agen di root.
- `CLAUDE.md` diletakkan di root berisi satu baris: `@AGENTS.md`. Baris ini menyatukan konfigurasi Claude Code, Cursor, dan Codex.
- Untuk Claude Code v2.1.277+, jika tidak ada `CLAUDE.md`, Claude membaca `AGENTS.md`. Namun begitu `CLAUDE.md` ada, Claude Code memprioritaskannya, sehingga baris `@AGENTS.md` adalah konfigurasi paling aman.
- **Gerbang Pra-Koding Mutlak**: Dilarang menulis kode implementasi sebelum seluruh berkas di atas selesai ditulis dan disetujui pengguna.

---

## 5. Rincian Format Keempat Berkas Inti

### 5.1 docs/PRD.md (Product Requirements Document)
- **01 Product Overview**: Nama produk, tagline satu kalimat, deskripsi esensial 2-3 kalimat.
- **02 Problem**: Masalah spesifik yang dialami pengguna nyata.
- **03 Goal**: Satu target terukur (misal: "Membantu pengguna menerbitkan portofolio dalam waktu kurang dari 10 menit").
- **04 Target Users**: Daftar segmen persona pengguna.
- **05 Core Features (Version 1)**: Fitur wajib MVP yang disepakati saat wawancara.
- **06 Out of Scope (for now)**: Modul yang secara sadar DITOLAK (rem absolut pencegah overengineering).
- **07 Success Metrics**: Indikator kuantitatif keberhasilan (misal: 1.000 pengguna aktif dalam 3 bulan, konversi 50%).

### 5.2 docs/DESIGN-SYSTEM.md (Visual Rules)
- **01 Brand Identity**: 3 hingga 5 kata sifat karakter visual.
- **02 Colour Palette**: Tabel heksadesimal pasti (Primary, Accent, Secondary, Background, Success, Error, Muted). Jangan pernah gunakan istilah warna subjektif seperti "biru"; gunakan kode hex pasti (`#2563EB`).
- **03 Typography**: Font (Inter), hierarki ukuran piksel pasti: H1 (48px Bold), H2 (36px Semibold), H3 (24px Semibold), Body (16px Regular), Caption (14px Regular).
- **04 Spacing**: Skala kelipatan 8px (4, 8, 16, 24, 32, 48, 64px).
- **05 Border Radius**: Elemen kecil/input/badge (8px), kartu (12px), tombol (8px).
- **06 Components**: Aturan visual tombol utama, tombol sekunder, dan input formulir.
- **07 Icons**: Lucide React, murni line icons, ketebalan seragam 1.5px stroke.
- **08 Breakpoints**: Mobile (< 640px), Tablet (640px - 1024px), Desktop (> 1024px).
- **Aturan Mutlak**: Selalu mobile-first, dan dilarang menggunakan warna di luar palet resmi.

### 5.3 docs/ARCHITECTURE.md (System Blueprint)
- **01 System Overview**: Alur koneksi makro: Klien -> Frontend -> Backend & API -> Layanan Eksternal.
- **02 Tech Stack**: Tabel alat resmi per fungsi (Frontend, Backend, Auth, Payments, Email, Analytics, Deployment). AI dilarang memasang alat baru di luar tabel ini.
- **03 Project Structure**: Denah hierarki direktori proyek (`app/`, `components/`, `lib/`, `hooks/`, `services/`, `types/`, `public/`, `docs/`).
- **04 Data Flow**: Alur pemrosesan 5 langkah dari interaksi pengguna hingga mutasi state UI.
- **05 Scalability**: Pemisahan modul terisolasi; dilarang menambah dependensi baru tanpa memperbarui dokumen arsitektur ini.

### 5.4 AGENTS.md (Agent Operational Rules)
- **01 Purpose**: Pernyataan tujuan berkas sebagai aturan baku kerja AI.
- **02 Before You Start**: Checklist sebelum menulis kode (baca PRD, baca Design System, baca Architecture, periksa komponen eksisting).
- **03 General Rules**: TypeScript ketat; ikuti design system persis; gunakan ulang komponen; satu komponen satu fungsi; tanpa berkas sampah; hanya bangun yang ada di PRD.
- **04 Code Guidelines**: Komponen fungsional; penamaan lugas; tangani status loading, error, dan kosong; responsif ponsel.
- **05 Security**: Jangan pernah membocorkan rahasia di kode; gunakan `.env`; validasi seluruh input pengguna di batas server.
- **06 Useful Commands**: Daftar perintah instalasi, server dev, build, dan test.
- **07 When Unsure**: Periksa folder `docs/` terlebih dahulu; amati pola kode eksisting; tanyakan kepada pengguna sebelum melakukan perubahan besar.

---

## 6. Ekstensi Spesifikasi Lanjutan (Next Level Components)

Untuk proyek tingkat produksi, tambahkan empat berkas pendukung:
- **docs/CODE-STYLE.md**: Standar penamaan, urutan impor, dan modularitas fungsi.
- **docs/SECURITY.md**: Standar penanganan rahasia (.env), validasi Zod, autentikasi, dan otorisasi.
- **docs/TESTING.md**: Strategi pengujian otomatis, ambang batas coverage, dan verifikasi CI/CD.
- **README.md**: Panduan orientasi untuk pengembang manusia.

---

## 7. Rekayasa Kebutuhan Formal Enterprise (BRD, FRD, RTM)

Untuk sistem informasi korporat atau pengadaan formal yang membutuhkan persetujuan manajemen, lengkapi perencanaan dengan dokumen formal:
- **Business Requirements Document (BRD)**: Kondisi as-is vs to-be, justifikasi bisnis, ROI, dan matriks wewenang RACI+.
- **Functional Requirements Document (FRD)**: Katalog kebutuhan `REQ-FUN-XXX`, skenario aksi-reaksi, dan kebutuhan non-fungsional (NFR).
- **Requirements Traceability Matrix (RTM)**: Matriks pelacakan kebutuhan bisnis -> kebutuhan fungsional -> spesifikasi AI -> kasus uji QA.

---

## 8. Penyelarasan Peran 10 Agen MUALNURDARZA

- **ANALIS (Direktorat I)**: Memimpin wawancara GRILL-ME, menyusun PRD, BRD, FRD, dan RTM.
- **KURATOR (Direktorat I)**: Menyusun `README.md` dan mengelola dokumentasi rujukan.
- **PERANCANG (Direktorat II)**: Menentukan token visual pada wawancara GRILL-ME dan menyusun `docs/DESIGN-SYSTEM.md`.
- **PEREKAYASA (Direktorat II)**: Menentukan tech stack pada wawancara GRILL-ME dan menyusun `docs/ARCHITECTURE.md` serta `docs/CODE-STYLE.md`.
- **PENGUJI (Direktorat III)**: Menyusun `docs/SECURITY.md` dan `docs/TESTING.md`.
- **AUDITOR (Direktorat III)**: Mengaudit kepatuhan gerbang mutu (*quality gate*) sebelum implementasi koding dimulai.
- **ORKESTRATOR**: Memfasilitasi antarmuka wawancara `AskUserQuestion`, mengelola `AGENTS.md` & `CLAUDE.md`, dan memastikan kepatuhan alur kerja.

---

## 9. Aturan Kepatuhan Vault

- **Zero Emoji**: Bersih total dari segala bentuk karakter emoji dan emoticon dalam seluruh berkas spesifikasi, diagram, maupun pesan chat.
- **Obsidian Zero-Quote Policy**: Tautan internal kurung siku ganda (wikilinks) dilarang dibungkus tanda petik atau backtick.
- **Penamaan Berkas**: Gunakan huruf kapital 1-4 kata dipisahkan tanda hubung tunggal.
