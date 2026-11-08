# STANDAR OPERASIONAL PROSEDUR PERENCANAAN DAN SPESIFIKASI SISTEM

Dokumen ini memuat aturan baku tata kelola, format, dan prosedur perancangan spesifikasi teknis untuk setiap inisiasi pembuatan perangkat lunak, prototipe, MVP, maupun sistem produksi penuh dalam ekosistem vault `MUALNURDARZA`.

---

## 1. Prinsip Utama & Kebijakan Dasar

1. **Kewajiban Pra-Koding (Zero-Guessing Directives)**:
   Setiap agen AI dilarang menulis kode implementasi sebelum seluruh dokumen spesifikasi teknis selesai dirancang, divalidasi, dan disetujui. Agen AI wajib beroperasi berdasarkan dokumen tertulis (*written brief*) deterministik.

2. **Gerbang Wawancara Wajib Pra-Spesifikasi (GRILL-ME Integration)**:
   Sebelum menyusun berkas spesifikasi awal (`PRD.md`, `DESIGN-SYSTEM.md`, `ARCHITECTURE.md`, `AGENTS.md`), agen `ANALIS` bersama `ORKESTRATOR` WAJIB menjalankan wawancara klarifikasi interaktif menggunakan tool `AskUserQuestion`. Dilarang langsung membuat dokumen spesifikasi berdasarkan asumsi sepihak.

3. **Dua Tingkat Spesifikasi**:
   - **Tingkat Prototipe / MVP**: Wajib memuat Paket Inti (4 Berkas: `PRD.md`, `DESIGN-SYSTEM.md`, `ARCHITECTURE.md`, `AGENTS.md` / `CLAUDE.md`).
   - **Tingkat Produksi Penuh**: Wajib memuat Paket Inti ditambah Paket Lanjutan (`CODE-STYLE.md`, `SECURITY.md`, `TESTING.md`, `README.md`).

4. **Kepatuhan Nilai Terukur**:
   Spesifikasi dilarang menggunakan deskripsi subjektif atau ambigu. Seluruh token visual wajib memuat kode heksadesimal pasti, ukuran piksel terstandarisasi skala 8px, dan daftar dependensi terotorisasi.

5. **Ketiadaan Karakter Emoticon**:
   Dilarang menyematkan karakter emoji atau emoticon apa pun dalam berkas spesifikasi, diagram alur, maupun log eksekusi.

6. **Kewajiban Penggunaan Template Master**:
   Seluruh berkas spesifikasi wajib disalin dari direktori kanonikal `TEMPLATES/AI-CODING-SPECS/` dan dipandu secara operasional oleh modul skill `.claude/skills/AI-CODING-SPECS/SKILL.md`. Agen AI dilarang menyusun struktur berkas atau format spesifikasi acak di luar template resmi.

---

## 2. Diagram Alur Prosedur Perencanaan Sistem

```mermaid
flowchart TD
    Req["Permintaan Pembuatan / Perencanaan Sistem"] --> Orch["ORKESTRATOR & ANALIS: Intake & Pemetaan Frontier"]
    
    Orch --> Grill["Gerbang Wawancara GRILL-ME (Tool AskUserQuestion)"]
    Grill --> Check{"Tingkat Sistem yang Disepakati?"}
    
    Check -->|"Prototipe / MVP"| CoreFlow["Eksekusi Paket Inti (4 Berkas)"]
    Check -->|"Sistem Lengkap / Produksi"| FullFlow["Eksekusi Paket Inti + Paket Lanjutan (8 Berkas)"]
    
    subgraph INTI["Penyusunan Paket Inti"]
        CoreFlow --> A1["ANALIS: docs/PRD.md (Kebutuhan & Out of Scope)"]
        A1 --> A2["PERANCANG: docs/DESIGN-SYSTEM.md (Visual & Tokens)"]
        A2 --> A3["PEREKAYASA: docs/ARCHITECTURE.md (Topologi & Stack)"]
        A3 --> A4["ORKESTRATOR: AGENTS.md & CLAUDE.md (Root Rules)"]
    end
    
    subgraph LANJUTAN["Penyusunan Paket Lanjutan"]
        FullFlow --> CoreFlow
        A4 --> B1["PEREKAYASA: docs/CODE-STYLE.md (Sintaks & Linter)"]
        B1 --> B2["PENGUJI: docs/SECURITY.md (Model Ancaman & Zod)"]
        B2 --> B3["PENGUJI & AUDITOR: docs/TESTING.md (QA & Ambang Batas)"]
        B3 --> B4["KURATOR & ANALIS: README.md (Orientasi Manusia)"]
    end
    
    A4 --> QG["Gerbang Mutu (Quality Gate) ORKESTRATOR & AUDITOR"]
    B4 --> QG
    
    QG -->|"Validasi Lolos"| Freeze["Spesifikasi Siap: Mulai Eksekusi Koding"]
```

---

## 3. Protokol Wawancara Keputusan Pra-Spesifikasi (GRILL-ME)

Wawancara klarifikasi pra-spesifikasi dijalankan melalui widget interaktif `AskUserQuestion` dengan memetakan keputusan ke dalam 4 domain frontier:
1. **Domain Lingkup & Out of Scope**: Mengunci apa yang secara sadar ditolak untuk versi satu (anti-overengineering) dan memverifikasi masalah nyata pengguna.
2. **Domain Desain & Token Visual**: Mengunci karakter visual, palet warna kode Hex pasti, dan tipografi (mobile-first).
3. **Domain Arsitektur & Tech Stack**: Mengunci kerangka kerja frontend, backend, basis data, dan metode autentikasi agar AI tidak memasang pustaka luar sembarangan.
4. **Domain Aturan Agen & Mutu**: Mengunci protokol rahasia (.env), validasi server (Zod), dan perintah utilitas.

Setelah pengguna menjawab putaran frontier pada `AskUserQuestion`, agen menyajikan ringkasan konsolidasi sebelum mulai membuat berkas fisik spesifikasi.

---

## 4. Matriks Pembagian Peran dan Tanggung Jawab

| Berkas Spesifikasi | Lokasi Berkas | Agen Penanggung Jawab | Direktorat Terkait | Mandat Kerja |
|---|---|---|---|---|
| `PRD.md` | `docs/` | `ANALIS` | Direktorat I (Bisnis) | Menetapkan masalah, batasan MVP, metrik, dan `Out of Scope` |
| `DESIGN-SYSTEM.md` | `docs/` | `PERANCANG` | Direktorat II (Rekayasa) | Menetapkan palet hex, tipografi, radius, skala 8px, dan komponen |
| `ARCHITECTURE.md` | `docs/` | `PEREKAYASA` | Direktorat II (Rekayasa) | Menetapkan topologi, tech stack resmi, pohon folder, dan alur data |
| `CODE-STYLE.md` | `docs/` | `PEREKAYASA` | Direktorat II (Rekayasa) | Menetapkan konvensi penamaan, aturan TypeScript strict, dan import order |
| `SECURITY.md` | `docs/` | `PENGUJI` | Direktorat III (Mutu) | Menetapkan model ancaman, perlindungan `.env`, sanitasi Zod, dan otorisasi |
| `TESTING.md` | `docs/` | `PENGUJI` & `AUDITOR` | Direktorat III (Mutu) | Menetapkan piramida uji, target coverage, dan verifikasi CI/CD |
| `README.md` | Root | `KURATOR` & `ANALIS` | Direktorat I (Bisnis) | Menetapkan instruksi instalasi lokal, prasyarat, dan onboarding manusia |
| `AGENTS.md` | Root | `ORKESTRATOR` | Lintas Direktorat | Menetapkan checklist awal agen AI, batasan operasional, dan tools |
| `CLAUDE.md` | Root | `ORKESTRATOR` | Lintas Direktorat | Berkas jembatan satu baris: `@AGENTS.md` |

---

## 5. Lokasi Template Sumber dan Rujukan Kanonikal

1. **Paket Template Baku**:
   Seluruh template master tersimpan pada direktori:
   `TEMPLATES/AI-CODING-SPECS/`
   - Berkas Master Root: `AGENTS.md`, `CLAUDE.md`, `README.md`, `PANDUAN-IMPLEMENTASI.md`, `SHORTCUT-PROMPT.md`
   - Berkas Master Docs: `TEMPLATES/AI-CODING-SPECS/DOCS/` (`PRD.md`, `DESIGN-SYSTEM.md`, `ARCHITECTURE.md`, `CODE-STYLE.md`, `SECURITY.md`, `TESTING.md`)

2. **Isolasi Deliverable Perencanaan Proyek**:
   Jika perencanaan dilakukan untuk suatu proyek spesifik di dalam vault, draf dan hasil akhir wajib diisolasi di:
   `DELIVERABLES/<NAMA-PROYEK>/`

3. **Dokumen Terkait**:
   - [[KERANGKA-SPESIFIKASI-AI-CODING]]
   - [[VAULT-GOVERNANCE]]
   - [[PROTOKOL-ROLLBACK]]

---

## 6. Protokol Pemeliharaan Berkas Hidup (Living Document)

Jika selama proses koding berlangsung terdapat kebutuhan modifikasi dependensi, penambahan rute API, atau perubahan palet warna:
1. Agen dilarang langsung memodifikasi kode sumber.
2. Agen penanggung jawab wajib memperbarui berkas spesifikasi di `docs/` terlebih dahulu.
3. Lakukan audit kepatuhan oleh `AUDITOR` atau `ORKESTRATOR`.
4. Setelah spesifikasi diperbarui, barulah kode sumber diimplementasikan.
