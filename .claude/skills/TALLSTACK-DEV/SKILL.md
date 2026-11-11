---
name: "TALLSTACK-DEV"
description: Panduan dan standar pembuatan aplikasi web dinamis berskala penuh (server-client) berbasis TALL Stack (Tailwind CSS, Alpine.js, Laravel 11/12, Livewire v3, dan Vite).
---

# TALL STACK DEV — Server-Client Web Development Standards

Gunakan skill ini ketika merancang, membangun, memperbaiki, atau mengoptimasi aplikasi web dinamis berskala penuh (*fullstack server-client*) menggunakan TALL Stack: Tailwind CSS, Alpine.js, Laravel 11/12, dan Livewire v3.

---

## 0. Prasyarat Mutlak Pra-Koding: The 4 Files Framework Gate

**DILARANG KERAS** menjalankan migrasi, menulis komponen Livewire, atau menginisiasi proyek Laravel/TALL Stack sebelum memenuhi gerbang pra-koding berikut:
1. **Verifikasi Keberadaan Dokumen Spesifikasi**:
   Periksa apakah berkas-berkas berikut telah tersedia di repositori target dan disetujui pengguna:
   - `docs/PRD.md` (Visi, Fitur V1, dan batasan `Out of Scope`)
   - `docs/DESIGN-SYSTEM.md` (Token warna Hex pasti, tipografi, dan skala 8px)
   - `docs/ARCHITECTURE.md` (Topologi sistem, skema basis data, dan alur data)
   - `AGENTS.md` (Aturan operasional AI di root)
   - `CLAUDE.md` (Jembatan satu baris: `@AGENTS.md`)
   - `docs/CODE-STYLE.md`, `docs/SECURITY.md`, `docs/TESTING.md` (Paket Lanjutan)
2. **Sumber Template Master**:
   Seluruh berkas spesifikasi di atas WAJIB disalin dari template kanonikal:
   `E:\WORKSPACE\MUALNURDARZA\TEMPLATES\AI-CODING-SPECS/`
3. **Sanksi Pelanggaran**:
   Jika dokumen spesifikasi tersebut belum ada atau belum disetujui, agen **WAJIB BERHENTI** dan mengembalikan alur ke fase persiapan (*Phase 0: Wawancara GRILL-ME dan penyusunan AI-CODING-SPECS*). Dilarang menebak skema database atau arsitektur sendiri.

---

## 1. Aturan Penempatan Berkas & Arsitektur

- Seluruh kode proyek web disimpan di direktori proyek eksternal di luar Vault (hanya diakses apabila jalur disebutkan secara eksplisit oleh pengguna dalam sesi aktif).
- Di dalam Vault (`MUALNURDARZA`), dokumentasi konsep, skema database, dan `README.md` ditempatkan di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/` bila folder belum ditentukan).

---

## 2. Fondasi Kode & Standar Inti

1. **PHP 8.2+ & Strict Typing**:
   - Wajib deklarasi `declare(strict_types=1);` di baris pertama setiap file PHP.
   - Disiplin standar PSR-12, OOP, dan prinsip SOLID.
2. **Kompilasi Aset Modern (Vite)**:
   - Wajib gunakan Vite (`vite.config.js`), bukan Laravel Mix usang.
   - Tailwind CSS dengan mode JIT dan HMR.
3. **Database & Eloquent**:
   - Model singular PascalCase, tabel plural snake_case.
   - Wajib *eager loading* (`Model::with('relasi')->get()`) untuk mencegah N+1 query.
   - Seluruh mutasi skema database wajib lewat file migrasi resmi.

---

## 3. Livewire v3 & Form Objects

1. **Modularitas Komponen**:
   - Komponen Livewire fokus pada satu tujuan fungsional (`app/Livewire/` dan `resources/views/livewire/`).
2. **Form Objects**:
   - Gunakan Livewire Form Objects (`app/Livewire/Forms/`) untuk formulir dengan banyak input agar komponen utama tetap ramping.
3. **Optimasi Jaringan**:
   - Gunakan `wire:model.blur` atau `wire:model.live.debounce.300ms` pada input.
   - Navigasi instan tanpa kedipan dengan `wire:navigate` pada tag link.
   - Wajib indikator loading (`wire:loading`) untuk kenyamanan jaringan seluler.

---

## 4. Pembagian Peran: Alpine.js (Nol Jeda Jaringan)

Alpine.js HANYA untuk interaksi visual sisi browser tanpa request server:
- Toggle sidebar/menu seluler.
- Modal pop-up / dialog konfirmasi.
- Tab switching.
- Dropdown profil.
- Wajib sertakan `x-cloak` untuk cegah kedipan rendering awal.

---

## 5. Adaptasi Desain Responsif & Lintas Perangkat

- Mobile-first responsif via utility Tailwind.
- Ukuran target sentuh minimal 44x44px di layar ponsel.
- Tabel data lebar wajib memiliki horizontal scroll atau beralih ke layout kartu di layar kecil (`grid grid-cols-1 md:hidden`).
- Proteksi CSRF (`@csrf`), otorisasi Gate/Policy, dan rate limiting (`throttle`).
