---
title: Registri Otomasi dan Tata Kelola Tugas Terjadwal — MUALNURDARZA
version: 1.1.0
date: 2026-11-11
status: verified
type: canonical-registry
owner: PEREKAYASA
tags:
  - automation-registry
  - scheduled-tasks
  - cron
  - vault-maintenance
---

# REGISTRI OTOMASI DAN TATA KELOLA TUGAS TERJADWAL

Dokumen ini mendata seluruh skrip otomasi deterministik, tugas terjadwal (*scheduled tasks*), serta protokol pengamanan operasi pemeliharaan vault `MUALNURDARZA`.

---

## 1. Katalog Tugas Terjadwal Aktif

```mermaid
flowchart TD
    Scheduler[Claude Scheduled Task Engine] -- "Cron: 0 0 * * * (00:00 WIB)" --> Trigger[Trigger Eksekusi Harian]
    Trigger --> Script[SCRIPTS/SINKRONISASI-VAULT-HARIAN.py]
    
    Script --> Q[1. Auto-Quarantine Berkas Liar Root]
    Script --> W[2. Pemindaian Broken Wikilinks & Zero-Quote]
    Script --> S[3. Triase Tautan Rusak 3-Tingkat Report-Only]
    Script --> G[4. Pemeriksaan Status Repositori Git]
    Script --> L[5. Penulisan Log ke SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md]
```

### 1.1 Spesifikasi Tugas: `daily-vault-sync` (Target: `daily-vault-maintenance`)
- **Task ID**: `daily-vault-sync`
- **Tujuan**: Pemeliharaan berkala kebersihan root vault, audit broken wikilinks & Zero-Quote Policy mode report-only 3-tingkat, sweep INBOX, dan penulisan status kesehatan sistem.
- **Pemicu (Trigger)**: Terjadwal setiap hari pukul 00:00 WIB (`cronExpression: 0 0 * * *`).
- **Skrip Entrypoint**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` (mendukung flag `--dry-run`)
- **Pelaksana Teknis**: Agen `KURATOR` didukung `PEREKAYASA`.
- **Cakupan Pembacaan (Read Scope)**: `CLAUDE.md`, `SECOND-BRAIN/`, `WORKFLOWS/`, `TEMPLATES/`, `DELIVERABLES/`, `ARCHITECTURE/`.
- **Cakupan Pengubahan (Write Scope)**:
  - Pemindahan berkas `.md` liar di root ke `SECOND-BRAIN/INBOX/`.
  - Penulisan berkas log harian di `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md` (mode report-only; dilarang membuat berkas stub otomatis di `SECOND-BRAIN/WIKI/`).
- **Karakteristik Idempoten**: Dijalankan berulang kali pada hari yang sama tidak menimbulkan duplikasi stub, duplikasi file, ataupun kerusakan berkas.

---

## 2. Kontrol Pengamanan Operasi Mutasi Data (Guardrails)

Setiap otomasi yang memodifikasi sistem berkas wajib menerapkan lapisan pengamanan berikut:

1. **Preflight Dynamic Path Check**:
   Skrip wajib mendeteksi jalur akar vault secara dinamis berdasar posisi berkas skrip (`Path(__file__).resolve().parent.parent`), baik di Windows Host (`E:\WORKSPACE\MUALNURDARZA`) maupun Linux VM (`/sessions/*/mnt/MUALNURDARZA`), tanpa bergantung pada ID sesi statis.
2. **Strict Allowlist**:
   Berkas root yang dikecualikan dari karantina didefinisikan secara eksplisit (`ROOT_ALLOWED`):
   `CLAUDE.md`, `.gitignore`, `.gitmodules`, `.mcp.json`, `skills-lock.json`, serta folder bertanda titik dan direktori kanonikal.
3. **Template Placeholders & Fenced Code Exclusion**:
   Blok kode berpagar Markdown (`` ```...``` `` dan `~~~...~~~`) disaring sebelum ekstraksi tautan. Tautan atau placeholder ilustratif di dalam template (misal: `DOKUMEN-TERKAIT-1`, `NAMA-CATATAN-WIKI`, atau sintaks kurung siku di dalam pagar kode Markdown) dikecualikan dari pelaporan tautan rusak dan dilarang dibuatkan berkas stub otomatis.
4. **Report-Only 3-Tier Triage & Dry-Run Mode**:
   Skrip beroperasi dalam mode report-only (0 auto-stub di `SECOND-BRAIN/WIKI/`). Setiap tautan rusak diklasifikasikan ke dalam Tingkat 1 (Remap ke berkas eksis termasuk `DELIVERABLES/`), Tingkat 2 (Delink modul skill/agen/frasa kasual), atau Tingkat 3 (Kandidat kurasi manual oleh `KURATOR`), serta mendukung `--dry-run` untuk simulasi non-destruktif.
5. **Zero Emoji Assertion**:
   Skrip otomasi dilarang keras mencetak atau menuliskan karakter emoji ke stdout maupun berkas log.
6. **No Secrets Logging**:
   Log hanya mencatat ringkasan jumlah berkas dan nama tautan dalam teks berformat backtick tanpa menyimpan kredensial, isi dokumen sensitif, atau tautan hantu berformat kurung siku ganda.
7. **Context Anti-Regression Guardrails**:
   Skrip memeriksa ukuran `CLAUDE.md` (`<= 10.240 B`), kebersihan `.mcp.json` (bebas UTF-8 BOM dan bebas `rea`), status `ENABLE_TOOL_SEARCH=true`, anggaran frontmatter skill aktif (`<= 12.000` char), serta isolasi direktori skill induk (`0` modul liar) pada setiap siklus harian.

---

## 3. Protokol Resolusi Broken Wikilinks (Report-Only)

```mermaid
flowchart TD
    Scan[Pemindaian Seluruh Berkas .md incl DELIVERABLES] --> Strip[Strip Fenced Code Blocks]
    Strip --> Found{Ditemukan Tautan Rusak?}
    Found -- Tidak --> Clean[Status Bersih / Logged]
    Found -- Ya --> Classify{Triase 3-Tingkat Report-Only}
    
    Classify -- Tingkat 1: Typo / Sinonim --> T1[Rekomendasikan Remap di SYNC-YYYYMMDD.md]
    Classify -- Tingkat 2: Skill / Agen / Frasa Kasual --> T2[Rekomendasikan Delink di SYNC-YYYYMMDD.md]
    Classify -- Tingkat 3: Konsep Akademik/Bisnis Baru --> T3[Antrekan Kurasi Manual KURATOR ke WIKI/]
```

---

## 4. Rujukan Dokumen Terkait

- Arsitektur Sistem Utama: [[ARSITEKTUR-SISTEM]]
- Aturan Tautan Internal: [[ATURAN-WIKILINKS]]
- Tata Kelola Vault: [[VAULT-GOVERNANCE]]
