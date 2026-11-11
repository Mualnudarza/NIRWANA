---
name: "SUPABASE-OPS"
description: Manajemen database PostgreSQL lokal, skema migrasi DDL, Row Level Security (RLS) policies, siklus container Docker, dan integrasi klien Supabase untuk aplikasi web.
---

# SUPABASE-OPS — Local Database, Migration & Backend Management

Gunakan skill ini ketika pengguna meminta untuk mengelola database Supabase lokal, membuat tabel baru, merancang migrasi database (DDL), mengonfigurasi aturan keamanan baris data (Row Level Security / RLS), mengontrol container Supabase di Docker, atau mengintegrasikan klien Supabase SDK ke aplikasi web.

---

## 1. Lingkup Proyek & Kebijakan Penyimpanan

Seluruh kode aplikasi web dan konfigurasi runtime Supabase disimpan di direktori proyek eksternal di luar Vault (hanya diakses apabila jalur disebutkan secara eksplisit oleh pengguna dalam sesi aktif).

DILARANG menyimpan runtime database atau folder dependensi di dalam vault `MUALNURDARZA`.

---

## 2. Siklus Hidup Container Supabase (Docker)

Semua perintah dijalankan di dalam direktori proyek web eksternal yang disebutkan eksplisit oleh pengguna:

```powershell
# Menyalakan seluruh stack (PostgreSQL, Auth, Studio, Storage)
npx supabase start

# Melihat status endpoint, port, dan kunci akses lokal
npx supabase status

# Mematikan stack untuk menghemat RAM setelah selesai koding
npx supabase stop
```

Alamat Default Lokal:
- **Supabase Studio (Web UI)**: `http://127.0.0.1:54323`
- **REST API Endpoint**: `http://127.0.0.1:54321`
- **Database Direct Port**: `postgresql://postgres:postgres@127.0.0.1:54322/postgres`

---

## 3. Alur Kerja Migrasi Database Terstruktur (Database Migrations)

Jangan pernah mengubah tabel langsung di Studio jika ingin kode tersimpan di Git. Gunakan pola berkas migrasi:

### A. Membuat Berkas Migrasi Baru
```powershell
npx supabase migration new <nama_migrasi_deskriptif>
```
Perintah ini akan membuat berkas SQL di folder `supabase/migrations/<timestamp>_<nama>.sql`.

### B. Pola Penulisan SQL Baku (Dengan RLS Wajib)
Setiap tabel baru WAJIB menyertakan aturan Row Level Security (RLS):

```sql
-- 1. Buat Tabel
CREATE TABLE public.profiles (
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    full_name TEXT NOT NULL,
    avatar_url TEXT,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now()) NOT NULL
);

-- 2. Wajib Aktifkan RLS
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

-- 3. Kebijakan Akses: Pengguna hanya boleh melihat data miliknya atau data publik
CREATE POLICY "Public profiles are viewable by everyone" 
ON public.profiles FOR SELECT 
USING (true);

CREATE POLICY "Users can update their own profile" 
ON public.profiles FOR UPDATE 
USING (auth.uid() = id);
```

### C. Menerapkan Migrasi ke Database Lokal
```powershell
npx supabase db reset
```
*Perintah ini akan mengulang database dari nol secara bersih, menerapkan seluruh berkas migrasi urut waktu, dan menjalankan `supabase/seed.sql` jika ada.*

---

## 4. Integrasi ke Aplikasi Frontend (React / Next.js / HTML)

Pasang pustaka resmi di proyek web:
```bash
npm install @supabase/supabase-js
```

Inisialisasi klien koneksi (`src/lib/supabase.ts` atau `supabaseClient.js`):
```typescript
import { createClient } from '@supabase/supabase-js';

const supabaseUrl = process.env.NEXT_PUBLIC_SUPABASE_URL || 'http://127.0.0.1:54321';
const supabaseAnonKey = process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY || 'eyJhbGciOi...';

export const supabase = createClient(supabaseUrl, supabaseAnonKey);
```

---

## 5. Pemeriksaan Kesehatan & Kepatuhan
1. Pastikan setiap tabel publik memiliki RLS yang aktif (`ENABLE ROW LEVEL SECURITY`).
2. Jangan menggunakan `service_role` key di kode frontend browser (hanya gunakan `anon` key di klien publik).
3. Setelah fitur baru selesai, rekomendasikan pengujian keamanan menggunakan skill `STRIX-PENETRATION-TESTING`.
