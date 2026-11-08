# SYSTEM ARCHITECTURE

Dokumen Penanggung Jawab: PEREKAYASA (Direktorat II: Teknologi & Rekayasa)
Target Pembaca AI: Claude Code, Cursor, Codex, dan seluruh instans agen koding.

---

## 01 System Overview
Topologi hubungan sistem tingkat tinggi:

```text
[Klien / Peramban Web]
        │
        ▼ (HTTPS / JSON API)
[Lapisan Antarmuka Frontend (Next.js / Vite React)]
        │
        ▼ (Server Actions / REST / tRPC)
[Lapisan Logika Backend & Middleware]
        ├── Otentikasi & Sesi
        ├── Validasi Skema Data (Zod)
        └── Layanan Eksternal (Pembayaran, Email, Penyimpanan Objek)
        │
        ▼ (Kueri SQL Terisolasi)
[Basis Data Utama (PostgreSQL / Supabase / SQLite)]
```

## 02 Tech Stack
Agen AI dilarang memasang atau mengimpor pustaka di luar tabel terotorisasi ini:

| Ranah Sistem      | Teknologi Terpilih       | Versi / Keterangan |
|---|---|---|
| Frontend          | Next.js / React          | TypeScript, App Router |
| Styling           | Tailwind CSS             | Skala utility terpadu |
| State Management  | React Hook Form, Zustand | Ringan, modular, terisolasi |
| Validasi Skema    | Zod                      | Validasi batas batas input |
| Basis Data        | PostgreSQL / Supabase    | Relasional, skema terkontrol |
| ORM / Kueri       | Drizzle ORM / Prisma     | Type-safe database client |
| Otentikasi        | Auth.js / Supabase Auth  | Sesi aman berbasis cookie |
| Pengujian         | Vitest, Playwright       | Unit & End-to-End |
| Deployment        | Vercel / Docker          | CI/CD pipeline |

## 03 Project Structure
Struktur direktori baku yang harus ditaati:

```text
my-app/
├── app/                  # Routing halaman dan API endpoints (App Router)
│   ├── (auth)/           # Rute terkait otentikasi (login, register)
│   ├── (dashboard)/      # Rute area terproteksi
│   ├── api/              # Endpoint handler backend
│   ├── layout.tsx        # Shell layout induk
│   └── page.tsx          # Laman beranda
├── components/           # Komponen antarmuka modular
│   ├── ui/               # Komponen atomik (button, input, badge, modal)
│   ├── forms/            # Komponen formulir terisolasi
│   └── layout/           # Header, sidebar, footer
├── lib/                  # Konfigurasi utilitas, helper, dan instance klien
│   ├── db/               # Inisialisasi koneksi basis data & skema
│   ├── auth/             # Konfigurasi helper otentikasi
│   └── utils.ts          # Fungsi pembantu murni (pure functions)
├── hooks/                # Kumpulan React Custom Hooks
├── services/             # Abstraksi komunikasi API pihak ketiga
├── types/                # Definisi antarmuka dan tipe TypeScript global
├── public/               # Aset statis murni (gambar, font, ikon)
└── docs/                 # Berkas spesifikasi teknis dan produk
    ├── PRD.md
    ├── DESIGN-SYSTEM.md
    ├── ARCHITECTURE.md
    ├── CODE-STYLE.md
    ├── SECURITY.md
    └── TESTING.md
```

## 04 Data Flow
Alur pemrosesan data ujung-ke-ujung (*end-to-end*):
1. **Interaksi Pengguna**: Pengguna memicu aksi pada komponen antarmuka.
2. **Validasi Klien**: Data formulir divalidasi secara lokal menggunakan skema Zod sebelum transmisi.
3. **Pengiriman Permintaan**: Klien mengirimkan muatan data ke endpoint server melalui koneksi aman.
4. **Validasi Batas Server**: Middleware backend memverifikasi token sesi otentikasi dan memvalidasi ulang muatan input.
5. **Eksekusi Logika Bisnis**: Layanan backend memproses logika dan mengeksekusi kueri basis data.
6. **Respons & Mutasi State**: Server mengembalikan payload terstruktur; antarmuka memperbarui status UI secara deterministik (menangani kondisi loading, sukses, atau error).

## 05 Scalability & Modular Rules
1. **Prinsip Satu Tanggung Jawab**: Setiap berkas komponen hanya boleh menjalankan satu fungsi spesifik (maksimal 150-200 baris kode).
2. **Pencegahan Ketergantungan Liar**: Jangan memasang pustaka baru tanpa memperbarui tabel Tech Stack pada dokumen ini.
3. **Isolasi Logika Bisnis**: Jangan mencampur kueri basis data langsung di dalam komponen presentasi antarmuka.
