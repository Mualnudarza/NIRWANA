# SHORTCUT PROMPT GENERATOR SPESIFIKASI AI CODING

Dokumen Penanggung Jawab: ORKESTRATOR & ANALIS
Fungsi Berkas: Template prompt pintas untuk menginstruksikan Claude atau LLM agar menyusun draf seluruh berkas spesifikasi secara otomatis sebelum koding dimulai.

---

## 1. Cara Penggunaan
1. Buka sesi baru pada Claude (Claude.ai, Claude Code, atau desktop).
2. Salin seluruh teks di dalam blok prompt di bawah ini.
3. Ganti teks di dalam tanda kurung siku `[...]` dengan ide aplikasi dan target pengguna Anda.
4. Tempelkan dan jalankan prompt tersebut.
5. Claude akan mengajukan maksimal 5 pertanyaan klarifikasi sebelum menghasilkan draf lengkap berkas-berkas spesifikasi.

---

## 2. Teks Shortcut Prompt (Siap Salin)

```markdown
Saya sedang membangun [deskripsikan aplikasi Anda dalam 2 hingga 3 kalimat konkret]. Aplikasi ini ditujukan untuk [sebutkan siapa target pengguna utama Anda dan masalah terbesarnya].

Tugas Anda adalah bertindak sebagai Kepala Rekayasa dan Analis Produk. Susunlah draf lengkap untuk berkas-berkas spesifikasi proyek saya dengan struktur direktori dan tata kelola baku berikut:

1. docs/PRD.md (Product Overview, Problem, Goal, Target Users, Core Features V1, Out of Scope, Success Metrics)
2. docs/DESIGN-SYSTEM.md (Brand Identity, Colour Palette dengan kode Hex pasti, Typography, Spacing skala 8px, Border Radius, Components, Icons Lucide, Breakpoints)
3. docs/ARCHITECTURE.md (System Overview, Tech Stack terotorisasi, Project Structure pohon direktori, Data Flow berurutan, Scalability Rules)
4. docs/CODE-STYLE.md (Konvensi penamaan berkas/fungsi, aturan TypeScript strict, penanganan status loading/empty/error)
5. docs/SECURITY.md (Aturan rahasia .env, validasi Zod batas server, pencegahan XSS/SQLi)
6. docs/TESTING.md (Piramida uji Vitest/Playwright, kriteria Quality Gate, perintah uji)
7. AGENTS.md (Root file: Pre-flight checklist, aturan umum koding, perintah utilitas, mitigasi keraguan)
8. CLAUDE.md (Satu baris: @AGENTS.md)
9. README.md (Panduan onboarding manusia, prasyarat, instalasi, dan env setup)

ATURAN WAJIB EKSEKUSI:
- Pertahankan struktur judul dan penomoran persis seperti yang diminta.
- Gunakan nilai pasti, bukan instruksi subjektif (gunakan nilai Hex pasti untuk warna, satuan px pasti untuk jarak dan font).
- Jangan gunakan karakter emoji apa pun dalam seluruh dokumen yang Anda hasilkan.
- Sebelum Anda mulai menulis berkas-berkas tersebut, ajukan maksimal 5 pertanyaan klarifikasi terpenting jika terdapat detail kunci yang belum jelas. Setelah saya menjawab pertanyaan tersebut, tuliskan seluruh draf berkas secara terstruktur.
```

---

## 3. Evaluasi Pasca-Generasi
Setelah AI menghasilkan draf dokumen:
1. Periksa bagian `Out of Scope` pada `docs/PRD.md` dan pastikan fitur yang belum perlu sudah dikeluarkan dari V1.
2. Pastikan tabel `Tech Stack` pada `docs/ARCHITECTURE.md` hanya memuat pustaka yang benar-benar akan digunakan.
3. Kunci kode warna Hex pada `docs/DESIGN-SYSTEM.md` agar konsisten dengan identitas visual yang diinginkan.
