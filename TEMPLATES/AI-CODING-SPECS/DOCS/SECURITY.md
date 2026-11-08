# SECURITY POLICY AND THREAT MODEL

Dokumen Penanggung Jawab: PENGUJI (Direktorat III: Mutu & Keamanan)
Target Pembaca AI: Claude Code, Cursor, Codex, dan seluruh instans agen koding.

---

## 01 General Security Rules
1. **Larangan Keras Kredensial Hardcoded**: Kunci API (*API keys*), rahasia enkripsi, token JWT, dan kata sandi basis data dilarang keras ditulis langsung di dalam kode sumber.
2. **Penggunaan Variabel Lingkungan (.env)**: Seluruh rahasia wajib dimuat melalui berkas `.env.local` yang terdaftar dalam `.gitignore`. Sediakan `.env.example` yang hanya memuat kunci kosong sebagai dokumentasi.
3. **Prinsip Hak Akses Terendah (Least Privilege)**: Kredensial basis data dan layanan eksternal hanya boleh memiliki hak akses minimum yang diperlukan untuk menjalankan fungsinya.

## 02 Input Validation & Trust Boundaries
- **Validasi Semua Masukan Pengguna**: Jangan pernah mempercayai data yang dikirimkan oleh klien. Setiap muatan API, parameter URL, dan *query string* wajib divalidasi menggunakan skema Zod di lapisan server.
- **Pencegahan SQL Injection**: Seluruh interaksi basis data wajib menggunakan kueri terparameterisasi melalui ORM (Drizzle/Prisma) atau *prepared statements*. Penggabungan string mentah ke dalam kueri SQL dilarang mutlak.
- **Pencegahan Cross-Site Scripting (XSS)**: Jangan pernah menggunakan `dangerouslySetInnerHTML` kecuali telah melalui sanitasi ketat (contoh: DOMPurify) dan disetujui secara eksplisit oleh tim keamanan.
- **Pencegahan Cross-Site Request Forgery (CSRF)**: Gunakan cookie dengan atribut `SameSite=Lax` atau `SameSite=Strict`, `Secure=true`, dan `HttpOnly=true` untuk seluruh token sesi.

## 03 Authentication & Authorization
- **Penanganan Sesi**: Sesi otentikasi harus disimpan di sisi server atau dalam token cookie terenkripsi yang terlindungi.
- **Verifikasi Otorisasi di Sisi Server**: Jangan mengandalkan pengecekan antarmuka untuk memblokir akses pengguna. Setiap endpoint backend, Server Action, dan mutasi data wajib memvalidasi kepemilikan data (*resource ownership check*).
- **Pembatasan Laju Permintaan (Rate Limiting)**: Pasang mekanisme rate limiting pada endpoint publik sensitif (terutama rute login, registrasi, lupa password, dan pembayaran).

## 04 Error Handling & Information Leakage
- **Penyembunyian Jejak Stack (Stack Trace)**: Pesan kesalahan teknis mentah (*raw exception*, detail basis data, jejak eksekusi internal) dilarang dikembalikan ke peramban klien pada lingkungan produksi.
- **Format Pesan Kesalahan Aman**: Kembalikan pesan kesalahan generik dan ramah pengguna ke klien, lalu catat detail teknis secara aman ke log server internal.

## 05 Security Audit Checklist
Sebelum mengajukan kode ke cabang utama, agen AI wajib memverifikasi:
- Tidak ada token atau kunci rahasia yang tertinggal dalam berkas atau riwayat git.
- Seluruh endpoint API baru menerapkan middleware otentikasi.
- Skema Zod diterapkan pada seluruh muatan masukan baru.
- Berkas dependensi tidak memiliki celah kerentanan kritis yang terdeteksi via `npm audit`.
