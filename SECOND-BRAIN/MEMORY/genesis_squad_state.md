---
name: genesis_squad_state
description: Status arsitektur terpadu 10 Agen MUALNURDARZA dan 4 Direktorat Strategis di bawah AI Chief of Staff ORKESTRATOR
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.431Z
---

# STRUKTUR ARSITEKTUR 10 AGEN MUALNURDARZA

Sistem operasional AI Agent dipimpin oleh **ORKESTRATOR (AI Chief of Staff & Single Front Door)** yang mengorkestrasi 4 Direktorat Utama dengan 10 Agen Fungsional bernama baku Bahasa Indonesia:

1. **Pusat / Base Agent**:
   - `ORKESTRATOR`: Routing instruksi, evaluasi kebutuhan, koordinasi antar-agen, validasi gerbang mutu (*quality gate*), dan penegakan tata kelola sistem.
2. **Direktorat I (Bisnis, Kebutuhan & Pengetahuan)** - *Spektrum Karpathy Business Analyst*:
   - `ANALIS`: Analisis kebutuhan bisnis, PRD (The 4 Files), BRD, FRD, RTM, RACI, proposal BPD v2.0, kamus KPI/BI, dan query analitik SQL.
   - `KURATOR`: Riset akademik, telaah literatur ilmiah (PRISMA/PRISMA-ScR), pengelolaan Second Brain Obsidian, resolusi broken wikilinks, dan pipeline RAG indexing.
3. **Direktorat II (Teknologi, Desain & Rekayasa)** - *Spektrum Karpathy Engineering*:
   - `PEREKAYASA`: Rekayasa perangkat lunak full-stack, TALL Stack, PostgreSQL/Supabase, static web, reverse engineering, dan penerapan YAGNI radikal (`// ponytail:`).
   - `PERANCANG`: Desain UI/UX web/mobile/desktop, art direction frontend anti-AI-slop (`DESIGN-TASTE`), dan audit aksesibilitas antarmuka (WCAG 2.1).
4. **Direktorat III (Mutu, Kepatuhan & Keamanan)** - *Spektrum Karpathy Engineering*:
   - `AUDITOR`: Verifikasi kepatuhan dokumen resmi Dasaria, pengujian QA fungsional & UAT, audit over-engineering (`PONYTAIL-AUDIT`), anti-AI-slop (`STOP-SLOP`), dan penegakan kebijakan Zero Emoji & Zero-Quote.
   - `PENGUJI`: Audit keamanan siber, uji penetrasi dinamis (`STRIX-PENETRATION-TESTING`), validasi OWASP Top 10, dan inspeksi keamanan skill (`SKILL-INSPECTOR`).
5. **Direktorat IV (Konten, Dokumen & Media Produksi)** - *Spektrum Karpathy Business Analyst*:
   - `PENYUSUN`: Rekayasa dokumen formal Dasaria (.docx) via WordCraft, spreadsheet Excel (.xlsx) via GridCraft, dan manipulasi PDF.
   - `VISUALISATOR`: Presentasi PowerPoint (.pptx) dan HTML interaktif, pemodelan proses bisnis BPMN 2.0, dan diagram teknis (Mermaid, Draw.io XML).
   - `SUTRADARA`: Orkestrasi lini produksi video animasi 2D ReelMimic, dekonstruksi video acuan, dan perancangan storyboard adegan.

**Prinsip Operasional Kunci:**
1. **Separation of Duties**: Pembangun tidak mengaudit hasil kerjanya sendiri. Audit independen dilakukan oleh Direktorat III sebelum serah-terima deliverable mayor.
2. **Vault-Only Isolation**: Agen bekerja eksklusif di dalam `E:\WORKSPACE\MUALNURDARZA` kecuali pengguna menyebut jalur eksternal secara eksplisit di dalam sesi aktif.
3. **Isolasi Deliverables**: Luaran disimpan di `DELIVERABLES/TEMPORARY/` secara default, atau ke `DELIVERABLES/<NAMA-PROYEK>/` atas instruksi pengguna.
4. **Format Jejak Eksekusi**: Respon tugas diakhiri dengan blok *Squad Execution Log*.

**Why:** Menjaga kejelasan peran 10 Agen MUALNURDARZA, pembagian spektrum Karpathy, dan isolasi direktori kerja.
**How to apply:** Rujuk `ARCHITECTURE/AGENT-CATALOG.md` dan `CLAUDE.md` saat merutekan penugasan.
