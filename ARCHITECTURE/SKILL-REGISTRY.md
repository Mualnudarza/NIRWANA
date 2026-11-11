---
title: Registri Kemampuan dan Modul Skill — MUALNURDARZA
version: 1.0.0
date: 2026-11-01
status: verified
type: canonical-registry
owner: ORKESTRATOR
tags:
  - skill-registry
  - capabilities
  - governance
---

# REGISTRI KEMAMPUAN DAN MODUL SKILL

Dokumen ini merekonsiliasi seluruh modul kemampuan (*skills*) di dalam ekosistem `MUALNURDARZA`, membedakan status antara kapabilitas global bawaan, modul lokal terpasang, serta modul lokal yang belum aktif di lingkungan runtime.

---

## 1. Ringkasan Rekonsiliasi Modul

- **Total Global Skills (Tersedia di Runtime)**: 48 Modul
  - Modul Bawaan Sistem Saja (tanpa direktori lokal): 11 Modul
  - Modul Terdaftar Global & Tersedia di Disk Lokal (`36 Active` + `BRAND-GUIDELINES`): 37 Modul
- **Total Direktori Lokal di `.claude/skills/`**: 52 Direktori (`46 eksis` + `6 terstaging` di `DELIVERABLES/TEMPORARY/STAGING-CLAUDE/skills/`)
  - Terdaftar dan Aktif di Global: 37 Modul
  - Modul Khusus Lokal Vault: 15 Modul (`9 Local Active` + `6 Unverified`)

```mermaid
flowchart TD
    Total[Seluruh Modul Kemampuan]
    
    subgraph Global[Global Runtime: 48 Modul]
        Builtin[Bawaan Sistem Saja: 11 Modul]
        VaultActive[Tersedia di Vault & Global: 37 Modul]
    end

    subgraph LocalOnly[Hanya di Disk Lokal Vault: 15 Modul]
        LocalActive[Local Active: 9 Modul]
        Unverified[Unverified / Belum Aktif di Global: 6 Modul]
    end

    Total --> Global
    Total --> LocalOnly
```

---

## 2. Katalog Global Skills Terverifikasi (48 Modul)

| No | Nama Skill | Kategori | Penanggung Jawab | Status | Fungsi Utama |
|---|---|---|---|---|---|
| 1 | `academic-pptx` | Production | VISUALISATOR | `Active` | Desain slide akademik dan sidang tesis |
| 2 | `academic-synthesis` | Knowledge | KURATOR | `Active` | Sintesis literatur riset bebas halusinasi |
| 3 | `accessibility-compliance` | Validation | PERANCANG | `Active` | Audit aksesibilitas web standar WCAG |
| 4 | `bi-kpi-dashboard` | Knowledge | ANALIS | `Active` | Pemodelan data mart, DW, dan kamus KPI |
| 5 | `bpd-proposal-writer` | Workflow | ANALIS | `Active` | Penyusunan Brainstorming Proposal Doc v2.0 |
| 6 | `bpmn-modeling` | Production | VISUALISATOR | `Active` | Pemodelan proses bisnis BPMN 2.0 siap simulasi token |
| 7 | `brand-guidelines` | Knowledge | PERANCANG | `Built-in` | Standar tipografi dan warna Anthropic |
| 8 | `changelog-generator` | Workflow | PEREKAYASA | `Active` | Pembuatan release notes dari riwayat git |
| 9 | `consolidate-memory` | Workflow | KURATOR | `Built-in` | Pemeliharaan dan kurasi berkas memori |
| 10 | `data-analytics` | Knowledge | ANALIS | `Active` | Analisis statistik deskriptif dan inferensial |
| 11 | `design-taste` | Knowledge | PERANCANG | `Active` | Standar art direction frontend kurasi galeri |
| 12 | `diagram-design` | Production | VISUALISATOR | `Active` | Perancangan arsitektur dan 42 jenis diagram |
| 13 | `document-audit` | Validation | AUDITOR | `Active` | Ceklis kepatuhan format dokumen Dasaria |
| 14 | `docx` | Production | PENYUSUN | `Built-in` | Manipulasi dokumen Microsoft Word (.docx) |
| 15 | `dokumen-formal-dasaria`| Production | PENYUSUN | `Active` | Dokumen formal Dasaria berwatermark otentik |
| 16 | `drawio-skill` | Production | VISUALISATOR | `Active` | Diagram Draw.io XML berbasis mxGraph |
| 17 | `explain-to-me` | Knowledge | ORKESTRATOR | `Active` | Kerangka pedagogis JELAS 5 babak |
| 18 | `explain-usage` | Workflow | ORKESTRATOR | `Built-in` | Penjelasan penggunaan token sesi |
| 19 | `file-organizer` | Workflow | KURATOR | `Active` | Tata kelola organisasi berkas dan root vault |
| 20 | `frontend-design` | Knowledge | PERANCANG | `Built-in` | Panduan estetika antarmuka mandiri |
| 21 | `frontend-slides` | Production | VISUALISATOR | `Active` | Presentasi slide web HTML responsif |
| 22 | `grill-me` | Workflow | ANALIS | `Active` | Wawancara terstruktur membedah keputusan |
| 23 | `idea-roast-council` | Validation | ANALIS | `Active` | Uji kritis inisiatif 4 dewan penilai |
| 24 | `obsidian-paper-vault` | Knowledge | KURATOR | `Active` | Ekstraksi PDF paper ke catatan berjejaring |
| 25 | `pdf` | Production | PENYUSUN | `Built-in` | Manipulasi, merge, split, form PDF |
| 26 | `pdf-reading` | Knowledge | KURATOR | `Built-in` | Ekstraksi teks dan tabel dari berkas PDF |
| 27 | `ponytail-audit` | Validation | AUDITOR | `Active` | Deteksi dan pemangkasan over-engineering |
| 28 | `pptx` | Production | VISUALISATOR | `Built-in` | Pembuatan slide dek presentasi PowerPoint |
| 29 | `presentation-analyzer`| Knowledge | ANALIS | `Active` | Telaah mendalam slide dan simulasi Q&A |
| 30 | `rag-indexer` | Engineering | KURATOR | `Active` | Chunking dokumen dan sinkronisasi vektor |
| 31 | `reelmimic-director` | Workflow | SUTRADARA | `Active` | Orkestrasi produksi video animasi 2D |
| 32 | `requirements-engineering`| Workflow| ANALIS | `Active` | Penyusunan BRD, FRD, RTM, dan RACI+ |
| 33 | `reverse-engineering` | Engineering | PEREKAYASA | `Active` | Rekayasa balik biner, ELF, PE, package JS |
| 34 | `review-paper` | Workflow | KURATOR | `Active` | Penyusunan telaah literatur PRISMA |
| 35 | `schedule-manager` | Workflow | PEREKAYASA | `Active` | Manajemen tugas terjadwal otomatis |
| 36 | `search-literature` | Knowledge | KURATOR | `Active` | Pencarian literatur ilmiah multi-database |
| 37 | `setup-claude` | Workflow | ORKESTRATOR | `Built-in` | Panduan instalasi plugin dan skill |
| 38 | `skill-inspector` | Security | PENGUJI | `Active` | Pindai keamanan skill AI via SkillSpector |
| 39 | `static-web-dev` | Engineering | PEREKAYASA | `Active` | Rekayasa situs statis HTML, Tailwind, Astro |
| 40 | `strix-penetration-testing`| Security | PENGUJI | `Active` | Audit uji penetrasi dinamis via Docker |
| 41 | `supabase-ops` | Engineering | PEREKAYASA | `Active` | Manajemen PostgreSQL lokal, DDL, dan RLS |
| 42 | `tallstack-dev` | Engineering | PEREKAYASA | `Active` | Rekayasa web dinamis TALL Stack |
| 43 | `task-router` | Workflow | ORKESTRATOR | `Active` | Perutean tugas ke 4 direktorat agen |
| 44 | `ui-ux-pro-max` | Knowledge | PERANCANG | `Active` | Panduan desain multi-platform 79 gaya |
| 45 | `wiki-link-resolver` | Workflow | KURATOR | `Active` | Pemindaian dan resolusi broken wikilinks |
| 46 | `xlsx` | Production | PENYUSUN | `Built-in` | Olah data lembar sebar Excel |
| 47 | `init` | Workflow | ORKESTRATOR | `Built-in` | Inisialisasi lingkungan kerja |
| 48 | `security-review` | Security | AUDITOR | `Built-in` | Tinjauan keamanan sistem |

---

## 3. Modul Skill Lokal Khusus / Tambahan (15 Modul)

Modul-modul ini secara fisik berada di `.claude/skills/` atau terstaging di `DELIVERABLES/TEMPORARY/STAGING-CLAUDE/skills/` sebagai kapabilitas lokal vault:

| Nama Direktori | Kategori Sasaran | Jalur Fisik | Status | Rekomendasi Tindak Lanjut |
|---|---|---|---|---|
| `AI-CODING-SPECS` | Engineering / Workflow | `.claude/skills/AI-CODING-SPECS` | `Local Active` | Protokol gerbang pra-koding The 4 Files Framework dan adopsi template `TEMPLATES/AI-CODING-SPECS/`. |
| `TYPESAFE-AI` | Workflow / Decision | `.claude/skills/TYPESAFE-AI` | `Local Active` | Model keputusan truth table, System One typed questions, dan perutean agen ORKESTRATOR. |
| `SKILL-CREATOR` | Workflow / Engineering | `.claude/skills/SKILL-CREATOR` | `Local Active` | Standar rekayasa, audit Zero-Emoji/Zero-Quote, gerbang SKILL-INSPECTOR, dan sinkronisasi registri modul skill. |
| `STOP-SLOP` | Production / Editing | `.claude/skills/STOP-SLOP` | `Local Active` (Staged) | Menghilangkan pola prosa AI generik dan filler pada dokumen teks berbahasa Inggris/umum (diimpor dari induk workspace). |
| `PONYTAIL` | Engineering | `.claude/skills/PONYTAIL` | `Local Active` (Staged) | Panduan inti prinsip YAGNI dan pengurangan kompleksitas desain kode. |
| `PONYTAIL-DEBT` | Engineering / Validation | `.claude/skills/PONYTAIL-DEBT` | `Local Active` (Staged) | Penandaan utang penyederhanaan (*ponytail comments*) dan evaluasi kapan upgrade abstraksi diperlukan. |
| `PONYTAIL-GAIN` | Engineering | `.claude/skills/PONYTAIL-GAIN` | `Local Active` (Staged) | Estimasi dampak pengurangan kompleksitas dan baris kode sebelum/sesudah penyederhanaan. |
| `PONYTAIL-HELP` | Workflow | `.claude/skills/PONYTAIL-HELP` | `Local Active` (Staged) | Ringkasan perintah dan panduan penggunaan seluruh keluarga skill `PONYTAIL*`. |
| `PONYTAIL-REVIEW` | Validation | `.claude/skills/PONYTAIL-REVIEW` | `Local Active` (Staged) | Tinjauan perubahan kode (*diff review*) berbasis ketahanan YAGNI dan standar stdlib-first. |
| `CONTENT-RESEARCH-WRITER` | Workflow | `.claude/skills/CONTENT-RESEARCH-WRITER` | `Unverified` | Registrasi jika diperlukan riset konten publik. |
| `D3JS-VISUALIZATION` | Production | `.claude/skills/D3JS-VISUALIZATION` | `Unverified` | Aktifkan untuk visualisasi grafik data tingkat lanjut. |
| `INVOICE-ORGANIZER` | Workflow | `.claude/skills/INVOICE-ORGANIZER` | `Unverified` | Evaluasi untuk integrasi modul keuangan Danara. |
| `MCP-BUILDER` | Engineering | `.claude/skills/MCP-BUILDER` | `Unverified` | Berguna saat merancang server MCP lokal kustom. |
| `SHADCN-UI` | Engineering | `.claude/skills/SHADCN-UI` | `Unverified` | Integrasikan dengan PERANCANG & PEREKAYASA. |
| `WEB-ARTIFACTS-BUILDER` | Production | `.claude/skills/WEB-ARTIFACTS-BUILDER` | `Unverified` | Gunakan bersama `mcp__cowork__create_artifact`. |

---

## 4. Aturan Pemeliharaan Skill

1. **Prinsip Least-Privilege**: Modul skill hanya berisi panduan kerja; eksekusi alat tetap terikat izin runtime.
2. **Uji Keamanan Wajib**: Modul skill eksternal baru wajib dipindai menggunakan `SKILL-INSPECTOR` (NVIDIA SkillSpector) atau tinjauan semantik menyeluruh jika biner venv belum tersedia, serta mematuhi alur `SKILL-CREATOR` sebelum diizinkan masuk ke `.claude/skills/`.
3. **Penyelarasan Lockfile & Staging Cowork**: Setiap dependensi eksternal wajib dicatatkan pada `skills-lock.json`. Saat `.claude/skills/` berstatus baca-saja di Cowork, pembaruan disimpan ke `DELIVERABLES/TEMPORARY/STAGING-CLAUDE/skills/` lalu diterapkan via `SCRIPTS/PASANG-ISOLASI-VAULT.ps1`.

---

## 5. Rujukan Dokumen Terkait

- Arsitektur Sistem Utama: [[ARSITEKTUR-SISTEM]]
- Katalog Agen: [[AGENT-CATALOG]]
- Tata Kelola Keamanan: [[SECURITY-GOVERNANCE]]
