---
title: Registri Otomasi dan Tata Kelola Tugas Terjadwal — MUALNURDARZA
version: 1.0.0
date: 2026-11-01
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
    Script --> W[2. Pemindaian Broken Wikilinks]
    Script --> S[3. Pembuatan Stub Kandidat]
    Script --> G[4. Pemeriksaan Status Repositori Git]
    Script --> L[5. Penulisan Log ke SECOND-BRAIN/LOGS/]
```

### 1.1 Spesifikasi Tugas: `daily-vault-sync` (Target: `daily-vault-maintenance`)
- **Task ID**: `daily-vault-sync`
- **Tujuan**: Pemeliharaan berkala kebersihan root vault, audit broken wikilinks, dan penulisan status kesehatan sistem.
- **Pemicu (Trigger)**: Terjadwal setiap hari pukul 00:00 WIB (`cronExpression: 0 0 * * *`).
- **Skrip Entrypoint**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py`
- **Pelaksana Teknis**: Agen `KURATOR` didukung `PEREKAYASA`.
- **Cakupan Pembacaan (Read Scope)**: `SECOND-BRAIN/`, `WORKFLOWS/`, `TEMPLATES/`, `DELIVERABLES/`, `ARCHITECTURE/`.
- **Cakupan Pengubahan (Write Scope)**:
  - Pemindahan berkas liar root ke `SECOND-BRAIN/INBOX/`.
  - Pembuatan berkas stub kandidat di `SECOND-BRAIN/WIKI/`.
  - Penulisan berkas log di `SECOND-BRAIN/LOGS/DAILY-SYNC-YYYY-MM-DD.md`.
- **Karakteristik Idempoten**: Dijalankan berulang kali tidak menimbulkan duplikasi stub atau kerusakan berkas.

---

## 2. Kontrol Pengamanan Operasi Mutasi Data (Guardrails)

Setiap otomasi yang memodifikasi sistem berkas wajib menerapkan 8 lapis pengamanan:

1. **Preflight Dynamic Path Check**:
   Skrip wajib mendeteksi jalur kerja secara dinamis, baik saat berjalan langsung di Windows Host (`E:\WORKSPACE\MUALNURDARZA`) maupun saat dieksekusi di dalam Linux VM (`/sessions/*/mnt/MUALNURDARZA`), tanpa bergantung pada ID sesi statis yang kedaluwarsa.
2. **Strict Allowlist**:
   Berkas root yang dikecualikan dari karantina didefinisikan secara eksplisit (`ROOT_ALLOWED`):
   `CLAUDE.md`, `.gitignore`, `.gitmodules`, `.mcp.json`, `skills-lock.json`, serta folder bertanda titik dan direktori kanonikal.
3. **Template Placeholders Exclusion**:
   Tautan yang bersifat placeholder ilustratif dalam template (misal: `[[DOKUMEN-TERKAIT-1]]`) dikecualikan dari pembuatan stub otomatis.
4. **Candidate Stub Frontmatter**:
   Setiap berkas stub yang dibuat otomatis wajib memiliki metadata penanda status draf:
   ```yaml
   ---
   status: stub
   type: canonical-stub
   created_at: YYYY-MM-DD HH:MM:SS WIB
   ---
   ```
5. **Zero Emoji Assertion**:
   Skrip otomasi dilarang keras mencetak atau menuliskan karakter emoji ke stdout maupun berkas log.
6. **No Secrets Logging**:
   Log hanya mencatat ringkasan jumlah berkas dan nama tautan, tanpa menyimpan kredensial atau isi dokumen sensitif.

---

## 3. Protokol Resolusi Broken Wikilinks

```mermaid
flowchart TD
    Scan[Pemindaian Seluruh Berkas .md] --> Found{Ditemukan Tautan Rusak?}
    Found -- Tidak --> Clean[Status Bersih / Logged]
    Found -- Ya --> Classify{Penyebab Link Rusak?}
    
    Classify -- Salah Ketik / Alias --> Fix[Koreksi Nama atau Tambah Alias]
    Classify -- Pengetahuan Baru Belum Ada --> Stub[Buat Berkas Stub di WIKI/]
    Classify -- Template Placeholder --> Skip[Abaikan / Daftarkan Pengecualian]
```

---

## 4. Rujukan Dokumen Terkait

- Arsitektur Sistem Utama: [[ARSITEKTUR-SISTEM]]
- Aturan Tautan Internal: [[ATURAN-WIKILINKS]]
- Tata Kelola Vault: [[VAULT-GOVERNANCE]]
