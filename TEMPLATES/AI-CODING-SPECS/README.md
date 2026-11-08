# [NAMA REPOSITORI PROYEK]

Dokumen Penanggung Jawab: KURATOR & ANALIS (Direktorat I: Bisnis & Pengetahuan)
Fungsi Berkas: Panduan Orientasi Pengembang Manusia (Human Onboarding Guide)

---

## 1. Deskripsi Proyek
[Tuliskan 2 hingga 3 kalimat penjelasan ringkas tentang apa yang dibangun repositori ini, masalah yang diselesaikan, dan arsitektur utamanya.]

Untuk membaca spesifikasi lengkap produk dan batasan ruang lingkup, lihat berkas:
- Spesifikasi Produk: `docs/PRD.md`
- Aturan Visual: `docs/DESIGN-SYSTEM.md`
- Arsitektur Sistem: `docs/ARCHITECTURE.md`

## 2. Prasyarat Sistem
Pastikan lingkungan lokal telah terpasang:
- Node.js versi 20.x LTS atau lebih baru
- Manajer paket npm (atau pnpm / bun)
- Git untuk kontrol versi
- Instance basis data (PostgreSQL lokal atau akun Supabase terhubung)

## 3. Konfigurasi Lingkungan (.env)
Salin berkas contoh variabel lingkungan dan sesuaikan nilainya:

```bash
cp .env.example .env.local
```

Variabel minimum yang diperlukan:
```text
DATABASE_URL="postgresql://user:password@localhost:5432/dbname"
NEXTAUTH_SECRET="kunci-rahasia-acak-minimal-32-karakter"
NEXTAUTH_URL="http://localhost:3000"
```

## 4. Instalasi dan Eksekusi Lokal
Jalankan langkah berikut secara berurutan:

```bash
# 1. Pasang dependensi
npm install

# 2. Sinkronkan skema basis data
npm run db:push

# 3. Jalankan server pengembangan
npm run dev
```

Buka peramban pada alamat `http://localhost:3000`.

## 5. Menjalankan Pengujian
```bash
# Jalankan seluruh rangkaian pengujian otomatis
npm run test

# Jalankan pengujian end-to-end
npm run test:e2e
```

## 6. Protokol Agen Koding AI
Jika mengembangkan proyek ini menggunakan Claude Code, Cursor, atau Codex:
- Agen wajib membaca aturan di `AGENTS.md` sebelum memulai pekerjaan.
- Claude Code secara otomatis memuat `AGENTS.md` melalui jembatan `CLAUDE.md`.
- Dilarang menambahkan dependensi atau mengubah palet warna tanpa memperbarui dokumen di folder `docs/`.
