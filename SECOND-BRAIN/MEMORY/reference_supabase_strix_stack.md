---
name: reference_supabase_strix_stack
description: Panduan eksekusi lokal Supabase dan Strix untuk PEREKAYASA dan PENGUJI di atas Docker
metadata:
  node_type: memory
  type: reference
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:01:26.324Z
---

Panduan manajemen PostgreSQL lokal (Supabase) dan security penetration testing (Strix) di atas Docker:
1. **Supabase Local Stack** (skill `SUPABASE-OPS`):
   - Dikontrol via `npx supabase start`, `npx supabase stop`, `npx supabase status` di dalam direktori proyek eksternal yang disebutkan eksplisit oleh pengguna.
   - Endpoint default lokal: Studio `http://127.0.0.1:54323`, REST `http://127.0.0.1:54321`, Postgres `54322`.
   - Setiap tabel publik wajib menyertakan Row Level Security (`ENABLE ROW LEVEL SECURITY`).
2. **Strix Penetration Testing** (skill `STRIX-PENETRATION-TESTING`):
   - Menggunakan opsi non-interaktif `-n --target <PATH-TARGET> -m <quick|standard|deep> --max-budget <USD>` dari direktori kerja Strix yang disebutkan eksplisit oleh pengguna.
   - Laporan tersimpan di `strix_runs/<NAMA-RUN>/`.

**Why:** Menjaga standar migrasi database aman (RLS) dan uji penetrasi non-interaktif tetap patuh terhadap isolasi akses vault-only.
**How to apply:** Panggil `SUPABASE-OPS` atau `STRIX-PENETRATION-TESTING`, dan hanya akses direktori eksternal di luar `E:\WORKSPACE\MUALNURDARZA` apabila jalur disebutkan eksplisit oleh pengguna.
