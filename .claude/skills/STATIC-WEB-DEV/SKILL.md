---
name: "STATIC-WEB-DEV"
description: Panduan dan standar pembuatan situs web statis berbasis HTML5, Tailwind CSS, Alpine.js, atau Astro yang dioptimasi untuk deployment GitHub Pages (github.io) dengan adaptasi desain responsif mobile-first.
---

# STATIC WEB DEV — GitHub Pages & Static Web Standards

Gunakan skill ini ketika merancang, membangun, memperbaiki, atau mengoptimasi situs web statis yang akan di-deploy ke GitHub Pages (`username.github.io`), situs profil/portofolio, landing page, atau dokumentasi berbasis aset statis murni.

---

## 0. Prasyarat Mutlak Pra-Koding: The 4 Files Framework Gate

**DILARANG KERAS** menulis kode HTML, CSS, JavaScript, atau menginisiasi proyek statis sebelum memenuhi gerbang pra-koding berikut:
1. **Verifikasi Keberadaan Dokumen Spesifikasi**:
   Periksa apakah berkas-berkas berikut telah tersedia di repositori target dan disetujui pengguna:
   - `docs/PRD.md` (Visi, Fitur V1, dan batasan `Out of Scope`)
   - `docs/DESIGN-SYSTEM.md` (Token warna Hex pasti, tipografi, dan skala 8px)
   - `docs/ARCHITECTURE.md` (Topologi sistem, alur data, dan struktur folder)
   - `AGENTS.md` (Aturan operasional AI di root)
   - `CLAUDE.md` (Jembatan satu baris: `@AGENTS.md`)
2. **Sumber Template Master**:
   Seluruh berkas spesifikasi di atas WAJIB disalin dari template kanonikal:
   `E:\WORKSPACE\MUALNURDARZA\TEMPLATES\AI-CODING-SPECS/`
3. **Sanksi Pelanggaran**:
   Jika dokumen spesifikasi tersebut belum ada atau belum disetujui, agen **WAJIB BERHENTI** dan mengembalikan alur ke fase persiapan (*Phase 0: Wawancara GRILL-ME dan penyusunan AI-CODING-SPECS*). Dilarang menebak rancangan antarmuka atau arsitektur sendiri.

---

## 1. Aturan Penempatan Berkas & Arsitektur

- Seluruh kode proyek web disimpan di direktori proyek eksternal di luar Vault (hanya diakses apabila jalur disebutkan secara eksplisit oleh pengguna dalam sesi aktif).
- Di dalam Vault (`MUALNURDARZA`), dokumentasi konsep, skema, dan `README.md` ditempatkan di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/` bila folder belum ditentukan).

---

## 2. Batasan Lingkungan GitHub Pages

1. **Path URL Relatif (Anti-Broken Link 404)**:
   - Repositori GitHub Pages biasanya berada di sub-path (contoh: `https://username.github.io/my-project/`).
   - DILARANG menggunakan tautan root absolut seperti `<link href="/css/style.css">`.
   - WAJIB gunakan path relatif (`./css/style.css`, `./assets/...`) atau tag `<base href="./">`.
2. **Formulir Tanpa Server**:
   - Jika butuh formulir kontak, integrasikan ke Formspree, Web3Forms, atau WhatsApp Click-to-Chat (`https://wa.me/...`).

---

## 3. Adaptasi Desain & Kualitas Tampilan

1. **Mobile-First Responsif**:
   - Mulai susunan tata letak dari lebar 360px hingga layar desktop 1280px+.
   - Kontainer cairan responsif: `w-full max-w-7xl mx-auto px-4 sm:px-6 lg:px-8`.
   - Hindari overflow horizontal pada layar ponsel.
2. **Tipografi & Hierarki**:
   - Gunakan font bersih (Inter, Plus Jakarta Sans, Outfit).
   - Ukuran teks utama minimal 16px, line-height 1.5.
3. **Performa & Aksesibilitas**:
   - LCP di bawah 1.2 detik, CLS mendekati 0 (tentukan atribut width/height atau aspect ratio pada gambar).
   - Gambar format WebP/AVIF dengan `loading="lazy"`.
   - Kontras warna minimal 4.5:1 (WCAG AA). Target sentuh tombol minimal 44x44px.
4. **Metadata Sosial Lengkap**:
   - Sertakan viewport meta, meta title, meta description, dan OpenGraph tags (`og:title`, `og:image`, `og:description`).
