# PANDUAN IMPLEMENTASI KERANGKA SPESIFIKASI AI CODING

Dokumen Penanggung Jawab: ORKESTRATOR (Chief of Staff / Routing & Koordinasi)
Lokasi Berkas: `TEMPLATES/AI-CODING-SPECS/PANDUAN-IMPLEMENTASI.md`

---

## 1. Pendahuluan
Panduan ini merangkum metodologi operasional penerapan kerangka kerja spesifikasi AI Coding (diadaptasi dari panduan Max Johnson, Edisi Oktober 2026) yang diselaraskan dengan tata kelola sistem 10 Agen dalam vault MUALNURDARZA.

Dokumentasi konsep mendalam dapat diakses pada catatan kanonikal:
[[KERANGKA-SPESIFIKASI-AI-CODING]]

---

## 2. Struktur Direktori Lengkap Paket Template

```text
AI-CODING-SPECS/
├── PANDUAN-IMPLEMENTASI.md               # Dokumen SOP ini
├── SHORTCUT-PROMPT.md                    # Generator draf otomatis untuk LLM
├── CLAUDE.md                             # Jembatan satu baris: @AGENTS.md
├── AGENTS.md                             # Manual onboarding dan aturan root AI
├── README.md                             # Panduan onboarding pengembang manusia
└── DOCS/
    ├── PRD.md                            # Spesifikasi produk & batasan MVP (ANALIS)
    ├── DESIGN-SYSTEM.md                  # Token visual, hex, & aturan UI (PERANCANG)
    ├── ARCHITECTURE.md                   # Topologi sistem & stack resmi (PEREKAYASA)
    ├── CODE-STYLE.md                     # Konvensi TypeScript & linter (PEREKAYASA)
    ├── SECURITY.md                       # Model ancaman & sanitasi data (PENGUJI)
    └── TESTING.md                        # Strategi uji bertingkat & QA (PENGUJI & AUDITOR)
```

---

## 3. Langkah Adopsi pada Proyek Baru

```mermaid
flowchart TD
    Step1["1. Buat Repositori Proyek Baru"] --> Step2["2. Salin Folder DOCS/ dan Berkas Root"]
    Step2 --> Step3["3. Wawancara Pra-Spesifikasi GRILL-ME (AskUserQuestion)"]
    Step3 --> Step4["4. Isi Berkas Spesifikasi Berurutan (PRD -> AGENTS)"]
    Step4 --> Step5["5. Tinjau & Kunci Nilai Heksadesimal serta Out of Scope"]
    Step5 --> Step6["6. Mulai Sesi Koding Bersama Claude Code / Cursor"]
```

### Langkah 1: Penyiapan Ruang Kerja
Buat direktori proyek baru dan salin seluruh berkas dari paket template ini ke repositori target:
- Berkas `AGENTS.md`, `CLAUDE.md`, dan `README.md` ditempatkan di akar repositori (*root*).
- Berkas spesifikasi lainnya ditempatkan di dalam direktori `docs/`.

### Langkah 2: Wawancara Keputusan Terstruktur (GRILL-ME)
Sebelum menulis dokumen spesifikasi, jalankan wawancara interaktif menggunakan `AskUserQuestion` untuk mengunci:
- Lingkup MVP dan batas `Out of Scope`
- Palet warna Hex pasti dan tipografi
- Arsitektur teknologi dan metode otentikasi
- Aturan operasional agen AI dan penanganan rahasia

### Langkah 3: Urutan Penulisan Dokumen
Wajib menulis dan mengisi berkas dengan urutan berikut:
1. `docs/PRD.md` (Menentukan apa yang dibuat dan apa yang dilarang).
2. `docs/DESIGN-SYSTEM.md` (Mengunci warna hex, tipografi, dan skala 8px).
3. `docs/ARCHITECTURE.md` (Menentukan framework, database, dan alur data).
4. `docs/CODE-STYLE.md`, `docs/SECURITY.md`, dan `docs/TESTING.md` (Menetapkan aturan rekayasa dan pengujian).
5. `AGENTS.md` (Memverifikasi daftar tautan sebelum agen mulai bekerja).

### Langkah 4: Eksekusi Bersama AI Coding Agent
- **Claude Code**: Otomatis membaca `CLAUDE.md` yang memuat `@AGENTS.md`. Pada awal prompt tugas spesifik, sematkan referensi konteks jika diperlukan, contoh: `@docs/PRD.md buatkan skema database untuk fitur 1`.
- **Cursor / Codex / Windsurf**: Pasang `AGENTS.md` sebagai rule konteks sistem.

---

## 4. Matriks Pemantauan 10 Agen MUALNURDARZA

Saat proyek dikerjakan di bawah orkestrasi vault MUALNURDARZA:
- `ORKESTRATOR`: Meninjau gerbang mutu (*quality gate*) pada setiap akhir sesi kerja.
- `ANALIS`: Memastikan fitur yang dibangun tidak melanggar bagian `Out of Scope` di `PRD.md`.
- `PERANCANG`: Memastikan komponen antarmuka tidak menggunakan warna di luar palet `DESIGN-SYSTEM.md`.
- `PEREKAYASA`: Memastikan penempatan berkas sesuai dengan denah `ARCHITECTURE.md` dan konvensi `CODE-STYLE.md`.
- `PENGUJI`: Memastikan tidak ada token rahasia yang bocor dan seluruh endpoint divalidasi skema Zod sesuai `SECURITY.md`.
- `AUDITOR`: Menjalankan verifikasi rangkaian pengujian otomatis sesuai ambang batas `TESTING.md`.

---

## 5. Pemeliharaan Berkas (Living Documents)
Dokumen spesifikasi adalah dokumen hidup. Jika terjadi perubahan dependensi, modifikasi warna merek, atau penambahan endpoint:
- Perbarui berkas spesifikasi di `docs/` terlebih dahulu.
- Lakukan komit perubahan dokumen ke Git.
- Lanjutkan perubahan pada kode sumber.
