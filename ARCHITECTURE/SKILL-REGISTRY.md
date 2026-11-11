---
title: Registri Kemampuan dan Modul Skill — MUALNURDARZA
version: 2.0.0
date: 2026-11-11
status: verified
type: canonical-registry
owner: ORKESTRATOR
tags:
  - skill-registry
  - capabilities
  - governance
  - context-optimization
---

# REGISTRI KEMAMPUAN DAN MODUL SKILL

Dokumen ini merekonsiliasi seluruh modul kemampuan (*skills*) di dalam ekosistem `MUALNURDARZA`, membedakan kapabilitas bawaan platform, modul lokal aktif berindeks otomatis (`Auto-Invocable`), dan modul lokal berpemanggilan manual (`Manual-Only` via `disable-model-invocation: true`) untuk menjaga efisiensi *context window*.

---

## 1. Ringkasan Rekonsiliasi Modul

- **Total Direktori Lokal di `.claude/skills/`**: 52 Modul (seluruh berkas telah terkonsolidasi penuh di `.claude/skills/`; direktori staging lama telah dihapus).
  - **Auto-Invocable (`Active`)**: 30 Modul — total **5.405 karakter** frontmatter aktif (~1.351 token, jauh di bawah plafon `16.000` karakter `SLASH_COMMAND_TOOL_CHAR_BUDGET`).
  - **Manual-Only (`disable-model-invocation: true`)**: 22 Modul — **0 token** konteks otomatis; dipanggil eksplisit lewat `/<NAMA-SKILL>`.
- **Isolasi Lintas-Proyek (Opsi A)**: Sesuai ADR-006, junction global `CLI/agents` dan `CLI/skills/*` dilepas sehingga seluruh 52 modul hanya termuat saat CLI berada di dalam `E:\WORKSPACE\MUALNURDARZA`.
- **Modul Bawaan Platform/Plugin (tanpa direktori lokal)**: 11 Modul (`consolidate-memory`, `docx`, `explain-usage`, `frontend-design`, `init`, `pdf`, `pdf-reading`, `pptx`, `security-review`, `setup-claude`, `xlsx`).

```mermaid
flowchart TD
    Total[52 Direktori Skill Lokal MUALNURDARZA]

    subgraph AutoGroup[Auto-Invocable: 30 Modul - 5405 Char FM]
        CoreAuto[26 Modul Inti Terdaftar & Domain]
        LocalImported[4 Modul Lokal/Impor: AI-CODING-SPECS, TYPESAFE-AI, PONYTAIL, STOP-SLOP]
    end

    subgraph ManualGroup[Manual-Only via Slash: 22 Modul - 0 Token Upfront]
        SpecManual[10 Modul Spesifik/Audit/Build]
        PontyTailSub[6 Modul Khusus/Sub-Ponytail]
        UnverifiedManual[6 Modul Eksperimental/Unverified]
    end

    Total --> AutoGroup
    Total --> ManualGroup
```

---

## 2. Katalog Skill Terpetakan & Bawaan Platform (48 Entri)

| No | Nama Skill | Kategori | Pemilik | Mode Pemanggilan | Status | Fungsi Utama |
|---|---|---|---|---|---|---|
| 1 | `ACADEMIC-PPTX` | Production | VISUALISATOR | `Auto` | `Active` | Desain slide akademik dan sidang tesis |
| 2 | `ACADEMIC-SYNTHESIS` | Knowledge | KURATOR | `Auto` | `Active` | Sintesis literatur riset bebas halusinasi |
| 3 | `ACCESSIBILITY-COMPLIANCE` | Validation | PERANCANG | `Auto` | `Active` | Audit aksesibilitas web standar WCAG |
| 4 | `BI-KPI-DASHBOARD` | Knowledge | ANALIS | `Auto` | `Active` | Pemodelan data mart, DW, dan kamus KPI |
| 5 | `BPD-PROPOSAL-WRITER` | Workflow | ANALIS | `Auto` | `Active` | Penyusunan Brainstorming Proposal Doc v2.0 |
| 6 | `BPMN-MODELING` | Production | VISUALISATOR | `Auto` | `Active` | Pemodelan proses bisnis BPMN 2.0 siap simulasi |
| 7 | `BRAND-GUIDELINES` | Knowledge | PERANCANG | `Manual-Only` | `Active` | Standar tipografi dan warna Anthropic |
| 8 | `CHANGELOG-GENERATOR` | Workflow | PEREKAYASA | `Manual-Only` | `Active` | Pembuatan release notes dari riwayat git |
| 9 | `consolidate-memory` | Workflow | KURATOR | `Platform` | `Built-in` | Pemeliharaan dan kurasi berkas memori |
| 10 | `DATA-ANALYTICS` | Knowledge | ANALIS | `Auto` | `Active` | Analisis statistik deskriptif dan inferensial |
| 11 | `DESIGN-TASTE` | Knowledge | PERANCANG | `Auto` | `Active` | Standar art direction frontend kurasi galeri |
| 12 | `DIAGRAM-DESIGN` | Production | VISUALISATOR | `Auto` | `Active` | Perancangan arsitektur dan 42 jenis diagram |
| 13 | `DOCUMENT-AUDIT` | Validation | AUDITOR | `Auto` | `Active` | Ceklis kepatuhan format dokumen Dasaria |
| 14 | `docx` | Production | PENYUSUN | `Platform` | `Built-in` | Manipulasi dokumen Microsoft Word (.docx) |
| 15 | `DOKUMEN-FORMAL-DASARIA` | Production | PENYUSUN | `Auto` | `Active` | Dokumen formal Dasaria berwatermark otentik |
| 16 | `DRAWIO-SKILL` | Production | VISUALISATOR | `Manual-Only` | `Active` | Diagram Draw.io XML berbasis mxGraph |
| 17 | `EXPLAIN-TO-ME` | Knowledge | ORKESTRATOR | `Auto` | `Active` | Kerangka pedagogis JELAS 5 babak |
| 18 | `explain-usage` | Workflow | ORKESTRATOR | `Platform` | `Built-in` | Penjelasan penggunaan token sesi |
| 19 | `FILE-ORGANIZER` | Workflow | KURATOR | `Auto` | `Active` | Tata kelola organisasi berkas dan root vault |
| 20 | `frontend-design` | Knowledge | PERANCANG | `Platform` | `Built-in` | Panduan estetika antarmuka mandiri |
| 21 | `FRONTEND-SLIDES` | Production | VISUALISATOR | `Auto` | `Active` | Presentasi slide web HTML responsif |
| 22 | `GRILL-ME` | Workflow | ANALIS | `Auto` | `Active` | Wawancara terstruktur membedah keputusan |
| 23 | `IDEA-ROAST-COUNCIL` | Validation | ANALIS | `Auto` | `Active` | Uji kritis inisiatif 4 dewan penilai |
| 24 | `OBSIDIAN-PAPER-VAULT` | Knowledge | KURATOR | `Manual-Only` | `Active` | Ekstraksi PDF paper ke catatan berjejaring |
| 25 | `pdf` | Production | PENYUSUN | `Platform` | `Built-in` | Manipulasi, merge, split, form PDF |
| 26 | `pdf-reading` | Knowledge | KURATOR | `Platform` | `Built-in` | Ekstraksi teks dan tabel dari berkas PDF |
| 27 | `PONYTAIL-AUDIT` | Validation | AUDITOR | `Manual-Only` | `Active` | Audit over-engineering seluruh repositori |
| 28 | `pptx` | Production | VISUALISATOR | `Platform` | `Built-in` | Pembuatan slide dek presentasi PowerPoint |
| 29 | `PRESENTATION-ANALYZER` | Knowledge | ANALIS | `Manual-Only` | `Active` | Telaah mendalam slide dan simulasi Q&A |
| 30 | `RAG-INDEXER` | Engineering | KURATOR | `Auto` | `Active` | Chunking dokumen dan sinkronisasi vektor |
| 31 | `REELMIMIC-DIRECTOR` | Workflow | SUTRADARA | `Manual-Only` | `Active` | Orkestrasi produksi video animasi 2D |
| 32 | `REQUIREMENTS-ENGINEERING` | Workflow | ANALIS | `Auto` | `Active` | Penyusunan BRD, FRD, RTM, dan RACI+ |
| 33 | `REVERSE-ENGINEERING` | Engineering | PEREKAYASA | `Manual-Only` | `Active` | Rekayasa balik biner, ELF, PE, package JS |
| 34 | `REVIEW-PAPER` | Workflow | KURATOR | `Auto` | `Active` | Penyusunan telaah literatur PRISMA |
| 35 | `SCHEDULE-MANAGER` | Workflow | PEREKAYASA | `Manual-Only` | `Active` | Manajemen tugas terjadwal otomatis |
| 36 | `SEARCH-LITERATURE` | Knowledge | KURATOR | `Auto` | `Active` | Pencarian literatur ilmiah multi-database |
| 37 | `setup-claude` | Workflow | ORKESTRATOR | `Platform` | `Built-in` | Panduan instalasi plugin dan skill |
| 38 | `SKILL-INSPECTOR` | Security | PENGUJI | `Manual-Only` | `Active` | Pindai keamanan skill AI via SkillSpector |
| 39 | `STATIC-WEB-DEV` | Engineering | PEREKAYASA | `Auto` | `Active` | Rekayasa situs statis HTML, Tailwind, Astro |
| 40 | `STRIX-PENETRATION-TESTING` | Security | PENGUJI | `Manual-Only` | `Active` | Audit uji penetrasi dinamis via Docker |
| 41 | `SUPABASE-OPS` | Engineering | PEREKAYASA | `Auto` | `Active` | Manajemen PostgreSQL lokal, DDL, dan RLS |
| 42 | `TALLSTACK-DEV` | Engineering | PEREKAYASA | `Auto` | `Active` | Rekayasa web dinamis TALL Stack |
| 43 | `TASK-ROUTER` | Workflow | ORKESTRATOR | `Auto` | `Active` | Perutean tugas ke 4 direktorat agen |
| 44 | `UI-UX-PRO-MAX` | Knowledge | PERANCANG | `Auto` | `Active` | Panduan desain multi-platform 79 gaya |
| 45 | `WIKI-LINK-RESOLVER` | Workflow | KURATOR | `Auto` | `Active` | Pemindaian dan resolusi broken wikilinks |
| 46 | `xlsx` | Production | PENYUSUN | `Platform` | `Built-in` | Olah data lembar sebar Excel |
| 47 | `init` | Workflow | ORKESTRATOR | `Platform` | `Built-in` | Inisialisasi lingkungan kerja |
| 48 | `security-review` | Security | AUDITOR | `Platform` | `Built-in` | Tinjauan keamanan sistem |

---

## 3. Modul Skill Lokal Khusus / Tambahan (15 Modul)

Seluruh modul ini berada di `.claude/skills/<NAMA-SKILL>/`:

| Nama Direktori | Kategori | Mode Pemanggilan | Status | Fungsi & Tindak Lanjut |
|---|---|---|---|---|
| `AI-CODING-SPECS` | Engineering / Workflow | `Auto` | `Local Active` | Gerbang pra-koding The 4 Files Framework dan template `TEMPLATES/AI-CODING-SPECS/` |
| `TYPESAFE-AI` | Workflow / Decision | `Auto` | `Local Active` | Model keputusan truth table dan perutean agen ORKESTRATOR |
| `SKILL-CREATOR` | Workflow / Engineering | `Manual-Only` | `Local Active` | Standar rekayasa, audit Zero-Emoji/Zero-Quote, dan anggaran frontmatter skill |
| `STOP-SLOP` | Production / Editing | `Auto` | `Local Active` | Menghilangkan pola prosa AI generik pada dokumen teks |
| `PONYTAIL` | Engineering | `Auto` | `Local Active` | Panduan inti prinsip YAGNI dan penyederhanaan desain kode |
| `PONYTAIL-DEBT` | Engineering / Validation | `Manual-Only` | `Local Active` | Penandaan utang penyederhanaan (`// ponytail:`) dan evaluasi upgrade |
| `PONYTAIL-GAIN` | Engineering / Validation | `Manual-Only` | `Local Active` | Estimasi dampak pengurangan kompleksitas dan baris kode |
| `PONYTAIL-HELP` | Workflow | `Manual-Only` | `Local Active` | Ringkasan perintah dan panduan keluarga skill PONYTAIL |
| `PONYTAIL-REVIEW` | Validation | `Manual-Only` | `Local Active` | Tinjauan perubahan kode (*diff review*) berbasis YAGNI |
| `CONTENT-RESEARCH-WRITER` | Workflow | `Manual-Only` | `Unverified` | Dipakai manual via slash bila perlu riset konten publik |
| `D3JS-VISUALIZATION` | Production | `Manual-Only` | `Unverified` | Dipakai manual via slash untuk grafik data kustom |
| `INVOICE-ORGANIZER` | Workflow | `Manual-Only` | `Unverified` | Dipakai manual via slash untuk pemilahan berkas faktur |
| `MCP-BUILDER` | Engineering | `Manual-Only` | `Unverified` | Dipakai manual via slash saat merancang server MCP kustom |
| `SHADCN-UI` | Engineering | `Manual-Only` | `Unverified` | Dipakai manual via slash untuk komponen shadcn/ui |
| `WEB-ARTIFACTS-BUILDER` | Production | `Manual-Only` | `Unverified` | Dipakai manual via slash untuk artefak web interaktif |

---

## 4. Aturan Pemeliharaan Skill & Anggaran Konteks

1. **Prinsip Least-Privilege**: Modul skill hanya berisi panduan kerja; eksekusi alat tetap terikat izin runtime (`SCRIPTS/VAULT-ISOLATION-HOOK.py`).
2. **Uji Keamanan Wajib**: Modul skill eksternal baru wajib dipindai menggunakan `SKILL-INSPECTOR` (NVIDIA SkillSpector) atau tinjauan semantik menyeluruh, serta lolos audit `SKILL-CREATOR` sebelum masuk ke `.claude/skills/`.
3. **Anggaran Frontmatter Anti-Bloat**: Total karakter frontmatter seluruh skill `Auto-Invocable` dijaga di bawah **12.000 karakter** (baseline `5.405` karakter). Skill utilitas jarang pakai atau berisiko membajak pemicu wajib diset `disable-model-invocation: true` agar bernilai 0 token saat startup.
4. **Penyelarasan Lockfile**: Setiap perubahan berkas `SKILL.md` pada modul yang dilacak `skills-lock.json` wajib memperbarui nilai `computedHash` SHA-256-nya agar tetap selaras.

---

## 5. Rujukan Dokumen Terkait

- Arsitektur Sistem Utama: [[ARSITEKTUR-SISTEM]]
- Catatan Keputusan Arsitektur: [[ARCHITECTURE-DECISIONS]]
- Katalog Agen: [[AGENT-CATALOG]]
- Tata Kelola Keamanan: [[SECURITY-GOVERNANCE]]
