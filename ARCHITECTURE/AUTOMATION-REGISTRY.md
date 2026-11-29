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

## 1. Status Scheduler dan Skrip Pemeliharaan

Scheduler engine tetap tersedia. Pemeriksaan pada 2026-11-16 menemukan **tidak ada task terjadwal aktif**; `daily-vault-sync` di bawah ini adalah prosedur skrip manual, bukan jadwal yang sedang berjalan.

### 1.1 Prosedur Skrip: `SINKRONISASI-VAULT-HARIAN.py`
- **Entrypoint**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` (mendukung `--dry-run`).
- **Tujuan**: Audit broken wikilinks/Zero-Quote, sweep INBOX, status Git, dan laporan.
- **Cakupan pembacaan**: `CLAUDE.md`, `SECOND-BRAIN/`, `WORKFLOWS/`, `TEMPLATES/`, `DELIVERABLES/`, `ARCHITECTURE/`.
- **Cakupan perubahan saat mode normal**: dapat memindahkan berkas `.md` liar dari root ke `SECOND-BRAIN/INBOX/` dan menulis log `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md`.
- **Pengamanan**: gunakan `--dry-run` untuk simulasi; jangan anggap skrip berjalan otomatis atau report-only tanpa memeriksa implementasi dan argumen aktual.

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
   Saat dijalankan, skrip memeriksa ukuran `CLAUDE.md` (`<= 10.240 B`), kebersihan `.mcp.json` (bebas UTF-8 BOM dan bebas `rea`), status `ENABLE_TOOL_SEARCH=true`, anggaran frontmatter skill aktif (`<= 12.000` char), serta isolasi direktori skill induk (`0` modul liar). Pemeriksaan ini bukan task terjadwal.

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
