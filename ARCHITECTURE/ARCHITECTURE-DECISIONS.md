---
title: Catatan Keputusan Arsitektur (ADR) — MUALNURDARZA
version: 1.0.0
date: 2026-11-01
status: verified
type: canonical-registry
owner: ORKESTRATOR
tags:
  - architecture-decisions
  - adr
  - governance
  - change-control
---

# CATATAN KEPUTUSAN ARSITEKTUR (ADR)

Dokumen ini merekam keputusan penting arsitektur sistem, konteks perumusan, alternatif yang dipertimbangkan, serta dampak operasional dan keamanannya bagi vault `MUALNURDARZA`.

---

## Indeks Keputusan Arsitektur

| Nomor ADR | Judul Keputusan | Status | Tanggal Pengesahan | Komponen Terkait |
|---|---|---|---|---|
| `ADR-001` | Adopsi Arsitektur Sistem V2 dan Pembentukan Direktori ARCHITECTURE/ | `Accepted` | 2026-11-01 | Inti Sistem, CLAUDE.md, Workflows |
| `ADR-002` | Pemisahan Tanggung Jawab WORKFLOWS & ARCHITECTURE serta Standardisasi RAG SECOND-BRAIN/WIKI | `Accepted` | 2026-11-01 | WORKFLOWS, WIKI, RAG, Skrip Sinkronisasi |
| `ADR-003` | Isolasi Repositori Lingkungan AI NIRWANA dan Pengecualian Artefak Deliverables/Biner | `Accepted` | 2026-11-08 | .gitignore, Git Remote, DELIVERABLES, TEMPLATES, SCRIPTS |
| `ADR-004` | Penegakan Isolasi Akses Vault-Only dan Pemisahan Runtime Junction CLI | `Accepted` | 2026-11-11 | .claude/settings.json, SCRIPTS/VAULT-ISOLATION-HOOK.py, PASANG-JUNCTION-CLAUDE.bat |
| `ADR-005` | Migrasi SINKRONISASI-VAULT-HARIAN ke Mode Report-Only 3-Tingkat dan Standardisasi Log SYNC-YYYYMMDD | `Accepted` | 2026-11-11 | SCRIPTS/SINKRONISASI-VAULT-HARIAN.py, SECOND-BRAIN/LOGS/, AUTOMATION-REGISTRY.md |
| `ADR-006` | Remediasi Kebocoran Konteks dan Optimasi Auto-Compact Claude Code CLI | `Accepted` | 2026-11-11 | .mcp.json, .claude/settings.json, CLAUDE.md, .claude/skills/, CLI/ Junction, SINKRONISASI-VAULT-HARIAN.py |

---

## ADR-002: Pemisahan Tanggung Jawab WORKFLOWS & ARCHITECTURE serta Standardisasi RAG SECOND-BRAIN/WIKI

- **Status**: `Accepted`
- **Tanggal**: 2026-11-01
- **Pemilik Keputusan**: ORKESTRATOR & KURATOR
- **Komponen Terdampak**: `WORKFLOWS/`, `SECOND-BRAIN/WIKI/`, `TEMPLATES/`, `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py`, `CLAUDE.md`

### 1. Konteks Masalah
1. Terdapat ketidakjelasan batas tanggung jawab antara folder `ARCHITECTURE/` (blueprint sistem kanonikal) dan folder `WORKFLOWS/` (aturan tata kelola operasional).
2. Direktori `SECOND-BRAIN/WIKI/` tercemar oleh 15 berkas stub otomatis dan 5 berkas dokumentasi sistem yang redundan dengan dokumen di `ARCHITECTURE/`.
3. Catatan rintisan di `WIKI/` tidak memiliki struktur semantik terstandar yang siap diindeks oleh sistem RAG (*Retrieval-Augmented Generation*).

### 2. Keputusan yang Diambil (Hasil Wawancara GRILL-ME)
1. **Mempertahankan Pemisahan Direktori WORKFLOWS/**:
   - `ARCHITECTURE/` berfungsi murni sebagai cetak biru sistem, spesifikasi arsitektur, inventaris runtime, dan registri wewenang (What/Structure).
   - `WORKFLOWS/` berfungsi sebagai repositori Standard Operating Procedure (SOP) dan pedoman operasional baku bagi 10 agen dan pengguna (How/Process).
   - Dokumen metodologi operasional sistem (`KERANGKA-JELAS.md` dan `KERANGKA-SPESIFIKASI-AI-CODING.md`) dipindahkan dari `SECOND-BRAIN/WIKI/` ke `WORKFLOWS/`.
2. **Pembersihan Total SECOND-BRAIN/WIKI/**:
   - Seluruh catatan usang, stub kosong, dan duplikasi sistem di `SECOND-BRAIN/WIKI/` dikosongkan total 100% sehingga direktori bersih (hanya menyisakan `.gitkeep`).
   - Riwayat catatan lama tetap aman dan dapat ditelusuri melalui komit Git.
3. **Penegakan Format RAG Semantik Baku**:
   - Menerbitkan `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md` sebagai acuan pembuatan catatan baru.
   - Mewajibkan metadata YAML frontmatter lengkap (`id`, `title`, `type`, `tags`, `aliases`, `created`, `updated`, `status`, `summary`).
   - Mewajibkan pemisahan heading hierarkis semantik (`## 1. Definisi Operasional`, `## 2. Konteks Penggunaan & Relevansi`, `## 3. Catatan Terkait / Rujukan Silang`).
4. **Penyelarasan Skrip Pemeliharaan Harian**:
   - Membatasi cakupan auto-stub `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` agar tidak menjadikan penyebutan konsep pada `DELIVERABLES/` sebagai pemicu stub liar di `WIKI/`.
   - Mengintegrasikan template RAG baku ke dalam pembuat stub otomatis.

### 3. Alternatif yang Dipertimbangkan
- *Menggabungkan WORKFLOWS ke ARCHITECTURE/SOP/*: Ditolak untuk mempertahankan kedalaman hierarki direktori root yang seimbang dan keterbacaan instruksi operasional harian.
- *Mempertahankan catatan lama di WIKI/*: Ditolak oleh pengguna demi memastikan WIKI bersih murni sebelum diisi kembali oleh catatan baru berstandar RAG.

### 4. Konsekuensi dan Dampak
- **Positif**: `SECOND-BRAIN/WIKI/` menjadi bersih total dan siap menampung catatan berstruktur RAG. Zero broken wikilinks tercapai secara deterministik.
- **Negatif / Mitigasi**: Catatan riset masa lalu perlu dipanggil kembali dari riwayat Git jika hendak diaktifkan ulang sebagai catatan berstandar RAG.

---

## ADR-001: Adopsi Arsitektur Sistem V2 dan Pembentukan Direktori ARCHITECTURE/

- **Status**: `Accepted`
- **Tanggal**: 2026-11-01
- **Pemilik Keputusan**: ORKESTRATOR
- **Komponen Terdampak**: `CLAUDE.md`, `ARCHITECTURE/`, `WORKFLOWS/`, `SCRIPTS/`, `SECOND-BRAIN/`

### 1. Konteks Masalah
Pada iterasi awal arsitektur MUALNURDARZA, terjadi beberapa kelemahan struktural:
1. Dokumen arsitektur utama tersimpan di dalam folder `DELIVERABLES/`, mencampurkan dokumen hasil kerja proyek dengan spesifikasi arsitektur kanonikal vault.
2. Tidak adanya pemisahan tegas antara arsitektur logis (*logical planes*) dengan arsitektur penerapan (*deployment/runtime*).
3. ORKESTRATOR merangkap sebagai pelaksana intake sekaligus penilai akhir (*quality gate*) tanpa ulasan independen.
4. Terjadi diskrepansi antara jumlah skill yang terpasang di disk lokal dengan yang terdaftar pada prompt runtime global.
5. Skrip otomasi pemeliharaan memiliki hardcoded path sesi VM lama yang rentan gagal jika dieksekusi di sesi berbeda.

### 2. Keputusan yang Diambil
1. Mengadopsi model **Lima Logical Planes** (Interaction, Agent Control, Capability, Execution, Persistence) sesuai cetak biru MUALNURDARZA V2.
2. Membentuk direktori khusus **`ARCHITECTURE/`** di tingkat teratas vault sebagai rumah kanonikal dokumen arsitektur dan berkas registri modular:
   - `ARSITEKTUR-SISTEM.md` (Spesifikasi arsitektur target)
   - `RUNTIME-INVENTORY.md` (Inventaris lingkungan eksekusi aktual)
   - `AGENT-CATALOG.md` (Spesifikasi peran 10 agen spesialis)
   - `SKILL-REGISTRY.md` (Rekonsiliasi registri skill global dan skill lokal)
   - `MCP-REGISTRY.md` (Katalog server MCP dan matriks izin operasi)
   - `SECURITY-GOVERNANCE.md` (Zona kepercayaan Z0-Z4 dan klasifikasi data)
   - `VAULT-GOVERNANCE.md` (Tata kelola folder, penamaan, dan Obsidian rules)
   - `AUTOMATION-REGISTRY.md` (Katalog tugas terjadwal dan guardrails)
   - `ARCHITECTURE-DECISIONS.md` (Dokumen ini)
3. Memperbaiki skrip pemeliharaan harian `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` dengan deteksi jalur mount dinamis.
4. Menyelaraskan pedoman inti `CLAUDE.md` untuk merujuk pada direktori `ARCHITECTURE/`.

### 3. Alternatif yang Dipertimbangkan
- *Mempertahankan dokumen arsitektur di DELIVERABLES/*: Ditolak karena melanggar prinsip pemisahan antara artefak terbitan proyek dengan tata kelola inti vault.
- *Menggabungkan seluruh spesifikasi ke dalam satu berkas raksasa CLAUDE.md*: Ditolak karena membebani context window sistem dan melanggar prinsip modularitas least-privilege.

### 4. Konsekuensi dan Dampak
- **Positif**: Seluruh komponen, agen, skill, dan MCP memiliki batas wewenang yang eksplisit dan berbasis bukti (*evidence-based*). Tata kelola dokumen menjadi rapi dan mudah diaudit.
- **Negatif / Risiko**: Memerlukan pemeliharaan teratur pada berkas registri setiap kali ada penambahan skill atau server MCP baru.

### 5. Validasi
- Seluruh berkas registry modular telah dibuat di `ARCHITECTURE/` dan diverifikasi integritas sintaks serta kepatuhan *zero-emoji*.
- Pengujian eksekusi skrip pemeliharaan mandiri mengonfirmasi direktori `ARCHITECTURE/` terlindungi dari karantina liar.

---

## ADR-003: Isolasi Repositori Lingkungan AI NIRWANA dan Pengecualian Artefak Deliverables/Biner

- **Status**: `Accepted`
- **Tanggal**: 2026-11-08
- **Pemilik Keputusan**: ORKESTRATOR & PEREKAYASA
- **Komponen Terdampak**: `.gitignore`, Git Remote `origin`, `DELIVERABLES/`, `RESOURCE/`, `TEMPLATES/`, `SCRIPTS/`

### 1. Konteks Masalah
1. Pengguna memerlukan cadangan (*backup*) lingkungan kerja sistem AI (definisi 10 Agen, seluruh modul Skill di `.claude/skills/`, SOP Workflows, blueprint Architecture, Second Brain, template kode, dan skrip utilitas) ke repositori GitHub `https://github.com/Mualnudarza/NIRWANA.git`.
2. Repositori kerja lokal sebelumnya memuat artefak proyek di folder `DELIVERABLES/` (termasuk puluhan berkas PDF tesis) dan folder `RESOURCE/` serta `TEMPLATES/DOKUMEN-TRAINING/` yang berukuran besar (>1 GB) dalam format dokumen biner (.docx, .pdf, .xlsx).
3. Mendorong seluruh direktori vault secara membabi-buta ke GitHub akan membebani bandwidth, melanggar batas ukuran wajar repositori, serta mencampurkan lingkungan AI (*Environment*) dengan berkas hasil kerja klien/pribadi (*Deliverables*).
4. Terdapat 16 berkas skrip Python pengujian sementara di root direktori yang mengotori struktur repositori.

### 2. Keputusan yang Diambil (Hasil Wawancara GRILL-ME)
1. **Penetapan Repositori NIRWANA sebagai Origin Utama**:
   - URL `https://github.com/Mualnudarza/NIRWANA.git` dijadikan remote `origin` utama.
   - Cabang default diselaraskan menjadi `main` (`git branch -M main`).
2. **Isolasi Mutlak DELIVERABLES/**:
   - Seluruh riwayat pelacakan berkas di `DELIVERABLES/` dilepas dari indeks Git (`git rm -r --cached DELIVERABLES/`) tanpa menghapus berkas fisik lokal.
   - Folder `DELIVERABLES/` dimasukkan ke dalam `.gitignore` secara permanen sehingga seluruh hasil kerja proyek tetap aman di mesin lokal dan tidak bocor ke repositori remote.
3. **Penyaringan Berkas Biner (Markdown-Only Policy for Docs)**:
   - Folder biner `RESOURCE/` (657 MB), `TEMPLATES/DOKUMEN-TRAINING/` (399 MB), `TEMPLATES/DOKUMEN-DWP/`, dan `TEMPLATES/DOKUMEN-FORMAL/` dikecualikan total dari Git.
   - Format biner `*.docx`, `*.xlsx`, `*.pptx`, dan `*.pdf` diabaikan secara global via `.gitignore`.
   - Repositori NIRWANA murni melacak template berbasis teks/Markdown (seperti `AI-CODING-SPECS/`, `MOM/`, slide HTML, dan template Markdown individual).
4. **Penyertaan SECOND-BRAIN/**:
   - Direktori `SECOND-BRAIN/` (`WIKI/`, `LOGS/`, `INBOX/`) tetap disertakan dalam Git sebagai basis pengetahuan berjejaring dan memori kerja AI.
5. **Restrukturisasi Skrip Root ke SCRIPTS/BPMN-TOOLS/**:
   - Sebanyak 16 berkas skrip Python pengujian/generator di root dipindahkan ke direktori `SCRIPTS/BPMN-TOOLS/`.
   - Aturan `/*.py` ditambahkan ke `.gitignore` untuk mencegah skrip sementara mencemari root repositori di masa mendatang.

### 3. Alternatif yang Dipertimbangkan
- *Membuat repositori Git terpisah di folder baru*: Ditolak karena menambah overhead sinkronisasi manual antar-folder lokal.
- *Membuat cabang orphan tanpa riwayat*: Ditolak karena pengguna menyetujui pembersihan tracking cache langsung pada cabang utama.
- *Menyertakan seluruh materi biner di RESOURCE/*: Ditolak karena ukuran repositori akan membengkak >1 GB dan melanggar prinsip repositori lingkungan yang ramping.

### 4. Konsekuensi dan Dampak
- **Positif**: Repositori GitHub NIRWANA berukuran sangat ramping (~16 MB), bersih dari artefak biner dan deliverable, cepat di-clone, serta berfungsi murni sebagai cadangan lingkungan sistem AI.
- **Negatif / Mitigasi**: Pengguna harus mengelola cadangan berkas deliverable dan materi biner (RESOURCE) secara terpisah di luar repositori Git NIRWANA.

---

## ADR-004: Penegakan Isolasi Akses Vault-Only dan Pemisahan Runtime Junction CLI

- **Status**: `Accepted`
- **Tanggal**: 2026-11-11
- **Pemilik Keputusan**: ORKESTRATOR & PEREKAYASA
- **Komponen Terdampak**: `E:\WORKSPACE\CLAUDE.md`, `.claude/settings.json`, `SCRIPTS/VAULT-ISOLATION-HOOK.py`, `SCRIPTS/PASANG-ISOLASI-VAULT.ps1`, `SCRIPTS/PASANG-JUNCTION-CLAUDE.bat`, `SCRIPTS/ARSIP-SESI-CLI.ps1`, `.gitignore`

### 1. Konteks Masalah
1. Induk direktori `E:\WORKSPACE\CLAUDE.md` dan `E:\WORKSPACE\.claude\settings.local.json` ikut terbaca ke konteks sesi dan mengizinkan baca/tulis lintas direktori di luar vault.
2. Junction menyeluruh `C:\Users\DARWANZA\.claude -> E:\WORKSPACE\MUALNURDARZA\.claude` mencampurkan state runtime CLI (`projects/`, `history.jsonl`, `session-env/`, cache plugin) ke dalam folder `.claude/` vault.
3. Tidak ada penegak deterministik di level hook yang memblokir akses ke folder di luar `E:\WORKSPACE\MUALNURDARZA` kecuali saat jalur eksternal disebutkan eksplisit oleh pengguna.

### 2. Keputusan yang Diambil
1. **Penegakan Hook Deterministik (`UserPromptSubmit` + `PreToolUse`)**:
   - `SCRIPTS/VAULT-ISOLATION-HOOK.py` mencatat jalur eksternal eksplisit yang disebut pengguna dalam sesi aktif ke `.claude/hooks/.state/<session-id>.json` (diabaikan di `.gitignore`).
   - Seluruh operasi `Read`, `Grep`, `Glob`, `Edit`, `Write`, `NotebookEdit`, `Bash`, dan `mcp__workspace__bash` di luar `E:\WORKSPACE\MUALNURDARZA` ditolak otomatis kecuali jalur tersebut cocok dengan jalur yang diizinkan pada sesi berjalan.
   - `SCRIPTS/PASANG-ISOLASI-VAULT.ps1` memasang `.claude/settings.json` (termasuk `claudeMdExcludes` atas `E:/WORKSPACE/CLAUDE.md`) dan membersihkan izin liar pada `E:\WORKSPACE\.claude\settings.local.json`.
2. **Netralisasi Instruksi Induk**:
   - `E:\WORKSPACE\CLAUDE.md` dinetralkan menjadi pemberitahuan isolasi yang menunjuk tunggal ke `E:\WORKSPACE\MUALNURDARZA\CLAUDE.md`.
3. **Pemisahan Junction CLI (`E:\WORKSPACE\.system-claude\CLI`)**:
   - `SCRIPTS/PASANG-JUNCTION-CLAUDE.bat` memindahkan target utama `C:\Users\DARWANZA\.claude` ke direktori netral `E:\WORKSPACE\.system-claude\CLI` serta menautkan `.claude\agents` dan tiap folder di `.claude\skills\*` secara selektif ke vault.
   - `SCRIPTS/ARSIP-SESI-CLI.ps1` menyediakan arsip sesi historis dengan mode `-DryRun` sambil mempertahankan sesi `MUALNURDARZA` dan 4 proyek aktif `WEB-APPS` (`DANARA`, `TERNAKSI`, `TAKARA Laravel Version`, `WABA`).

### 3. Konsekuensi dan Dampak
- **Positif**: Isolasi baca/tulis berbasis `E:\WORKSPACE\MUALNURDARZA` terjaga secara deterministik di Claude Code CLI maupun Cowork, sekaligus menghilangkan pencemaran state runtime CLI di dalam repositori vault.
- **Negatif / Mitigasi**: Pemasangan `settings.json`, junction NTFS, dan arsip sesi CLI memerlukan eksekusi satu kali skrip `.bat`/`.ps1` di host Windows.

---

## ADR-005: Migrasi SINKRONISASI-VAULT-HARIAN ke Mode Report-Only 3-Tingkat dan Standardisasi Log SYNC-YYYYMMDD

- **Status**: `Accepted`
- **Tanggal**: 2026-11-11
- **Pemilik Keputusan**: KURATOR & PEREKAYASA
- **Komponen Terdampak**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py`, `SECOND-BRAIN/LOGS/`, `ARCHITECTURE/AUTOMATION-REGISTRY.md`, `WORKFLOWS/TATA-KELOLA-SISTEM.md`

### 1. Konteks Masalah
1. Skrip lama menghasilkan berkas rintisan (`status: seed`) secara otomatis sehingga memicu *false positive* di `SECOND-BRAIN/WIKI/` dari contoh di dalam blok kode atau placeholder template.
2. Pemindaian sebelumnya belum menyaring blok kode berpagar Markdown (` ``` ` / `~~~`) dan melewatkan folder `DELIVERABLES/`.
3. Nama log harian `DAILY-SYNC-YYYY-MM-DD.md` melanggar konvensi penamaan 1-4 kata berbatas tanda hubung tunggal (`SYNC-YYYYMMDD.md`), dan beberapa log historis memuat tautan kurung siku ganda yang menciptakan simpul hantu di Obsidian.

### 2. Keputusan yang Diambil
1. Mengubah `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` ke mode *report-only* dengan klasifikasi triase 3-tingkat (Tingkat 1 Remap, Tingkat 2 Delink, Tingkat 3 Kandidat Wiki), menyaring blok kode berpagar, mengaudit Zero-Quote Policy, serta menambahkan opsi `--dry-run`.
2. Mengganti format berkas log harian menjadi `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md` dengan nama target terformat backtick agar log tidak pernah melahirkan tautan rusak baru.
3. Memigrasikan seluruh 9 log historis dan menyelaraskan jadwal task `daily-vault-sync` agar memakai jalur dinamis tanpa ketergantungan path hardcoded.

---

## ADR-006: Remediasi Kebocoran Konteks dan Optimasi Auto-Compact Claude Code CLI

- **Status**: `Accepted`
- **Tanggal**: 2026-11-11
- **Pemilik Keputusan**: ORKESTRATOR & PEREKAYASA
- **Komponen Terdampak**: `.mcp.json`, `.claude/settings.json`, `CLAUDE.md`, `.claude/skills/*/SKILL.md`, `skills-lock.json`, `E:\WORKSPACE\.claude\skills\`, `E:\WORKSPACE\.system-claude\`, `SCRIPTS/REMEDIASI-COMPACT-HOST.ps1`, `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py`

### 1. Konteks Masalah
1. Sesi Claude Code CLI mengalami *auto-compact* dini akibat penyuntikan konteks startup berlebih dari 5 sumber sekaligus:
   - Server MCP global `rea` (`rea-agents`) menyuntikkan sekitar 127 skema tool ke setiap sesi.
   - Berkas `.mcp.json` vault mengandung UTF-8 BOM (`EF BB BF`) yang rawan mengganggu pembacaan parser dan tidak mengaktifkan *deferred tool loading* (`ENABLE_TOOL_SEARCH=true`).
   - Direktori induk `E:\WORKSPACE\.claude\skills\` menyimpan 19 modul liar (`47.493` karakter frontmatter, `47` commands, plus hook `SessionStart`/`PostCompact` dari `obsidian-second-brain`).
   - Junction global `C:\Users\DARWANZA\.claude -> E:\WORKSPACE\.system-claude\CLI` menautkan `CLI\agents` dan `CLI\skills\*` sehingga 52 skill + 10 agen vault bocor ke proyek web non-vault serta berisiko terbaca ganda di dalam vault.
   - `CLAUDE.md` vault berukuran `21.874 B` dan 51 skill aktif memakai `14.805` (`16.231` mentah) karakter frontmatter mendekati/menabrak batas `16.000` karakter.

### 2. Keputusan yang Diambil
1. **Pencabutan Total MCP `rea` & Deferred Tool Loading**: Menghapus `rea` dari global CLI, Desktop, `.mcp.json`, `.claude/settings.local.json`, Dashboard, serta `MCP-REGISTRY.md`; menulis ulang `.mcp.json` sebagai UTF-8 tanpa BOM; mengaktifkan `ENABLE_TOOL_SEARCH=true` untuk 4 MCP resmi (`exa`, `gridcraft`, `gridcraft-live`, `wordcraft`, `wordcraft-live`).
2. **Karantina Skill Induk**: Memindahkan seluruh 19 direktori dari `E:\WORKSPACE\.claude\skills\` ke `E:\WORKSPACE\.system-claude\ARCHIVE-PARENT-SKILLS-20261111\`.
3. **Isolasi Total Junction Global CLI (Opsi A)**: Melepas junction global `CLI\agents` dan `CLI\skills\*` agar skill dan agen `MUALNURDARZA` hanya aktif saat CLI berjalan di dalam vault; eksekusi host dikemas dalam `SCRIPTS/REMEDIASI-COMPACT-HOST.ps1`.
4. **Perampingan `CLAUDE.md` & Anggaran Frontmatter Skill**: Memadatkan `CLAUDE.md` menjadi `7.335 B` (`-66,5%`) tanpa menghapus aturan wajib; menandai 22 skill utilitas/manual dengan `disable-model-invocation: true` dan merampingkan deskripsi 16 skill aktif sehingga beban frontmatter menyusut menjadi `5.405` karakter across 30 skill aktif; menghapus staging usang dan memperbarui hash `skills-lock.json`.
5. **Guardrail Anti-Regresi**: Menambahkan pemeriksaan otomatis ukuran `CLAUDE.md`, kebersihan `.mcp.json`, `ENABLE_TOOL_SEARCH`, anggaran frontmatter skill, dan isolasi induk di `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` serta `MONITOR-SISTEM.ps1`.

### 3. Konsekuensi dan Dampak
- **Positif**: Beban startup konteks statis berkurang drastis, proyek web non-vault bebas kebocoran konteks Obsidian/Dasaria, dan seluruh perubahan dapat dipulihkan lewat tag Git `checkpoint-20261111-pre-compact-fix` serta `E:\WORKSPACE\.system-claude\BACKUP-20261111\`.
- **Negatif / Mitigasi**: 22 skill bertanda `disable-model-invocation: true` tidak dipicu otomatis oleh model melainkan dipanggil eksplisit lewat `/<NAMA-SKILL>`; pembersihan berkas terproteksi sandbox (`.mcp.json`, `.claude/settings.local.json`, `CLI/`) memerlukan satu kali eksekusi `SCRIPTS/REMEDIASI-COMPACT-HOST.ps1` di PowerShell host.

---

## Rujukan Dokumen Terkait
- Arsitektur Sistem V2: [[ARSITEKTUR-SISTEM]]
- Pedoman Operasional Sistem: [[CLAUDE.md]]
