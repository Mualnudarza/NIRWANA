---
title: Inventaris Runtime dan Lingkungan Eksekusi — MUALNURDARZA
version: 1.0.0
date: 2026-11-01
status: verified
type: canonical-registry
owner: ORKESTRATOR
tags:
  - runtime-inventory
  - environment
  - infrastructure
  - observability
---

# INVENTARIS RUNTIME DAN LINGKUNGAN EKSEKUSI

Dokumen ini mencatat konfigurasi fisik, lingkungan eksekusi, titik mount, sistem operasi, dan status verifikasi runtime yang mendasari operasional Claude Desktop Cowork pada vault `MUALNURDARZA`.

---

## 1. Identifikasi Host dan Mesin Virtual

```mermaid
flowchart LR
    Host[Host Fisik Windows 11] -- "9p Mount Protocol" --> VM[Execution Sandbox Linux VM]
    Host -- "NTFS Directory Junction" --> Vault[Vault E:/WORKSPACE/MUALNURDARZA]
    VM -- "Mount Path: /mnt/MUALNURDARZA" --> Vault
```

### 1.1 Spesifikasi Host Fisik (Windows)
- Sistem Operasi: Windows 11 Home Single Language (Build 10.0.26200)
- Arsitektur: x86_64
- Direktori Kerja Pengguna: `C:\Users\DARWANZA`
- Lokasi Vault Kanonikal: `E:\WORKSPACE\MUALNURDARZA`
- Konfigurasi Junction Utama:
  `C:\Users\DARWANZA\.claude` diarahkan via NTFS Junction (`mklink /J`) ke direktori runtime netral `E:\WORKSPACE\.system-claude\CLI`. Sesuai keputusan isolasi Opsi A, junction lintas-proyek `CLI\agents` dan `CLI\skills\*` dilepas agar 10 agen dan 52 skill vault hanya termuat ketika CLI berjalan di dalam `E:\WORKSPACE\MUALNURDARZA`.

### 1.2 Spesifikasi Execution Sandbox (Linux VM)
- Distribusi: Ubuntu 22.04 LTS (Jammy Jellyfish)
- Model Sandbox: Lightweight MicroVM dengan isolasi proses
- Shell Default: GNU bash versi 5.1+
- Runtime Bahasa: Python 3.10.12 (Standard Library, venv support)
- VCS: Git versi 2.34+
- ID Sesi Aktif: Dinamis per sesi (`<session-id>` pada runtime Cowork)

---

## 2. Pemetaan Sistem Berkas dan Mount Points

Tabel berikut memetakan representasi jalur antara lingkungan Host Windows dengan jalur akses di dalam Linux Execution VM:

| Lingkungan Host Windows | Jalur Linux Sandbox VM | Mode Akses | Keterangan |
|---|---|---|---|
| `E:\WORKSPACE\MUALNURDARZA` | `/sessions/<session-id>/mnt/MUALNURDARZA` | Read-Write | Repositori utama vault dan pengetahuan |
| `AppData\Local\...\outputs` | `/sessions/<session-id>/mnt/outputs` | Read-Write | Scratchpad sementara internal Claude |
| `AppData\Local\...\uploads` | `/sessions/<session-id>/mnt/uploads` | Read-Only | Berkas lampiran masukan dari pengguna |
| `C:\Users\DARWANZA\AppData\...\skills` | `/sessions/<session-id>/mnt/.claude/skills` | Read-Only | Cache modul kemampuan global terpasang |
| Lingkungan internal VM | `/sessions/<session-id>/` | Ephemeral | Ruang kerja sementara internal sandbox |

---

## 3. Inventaris Model dan Runtime Interaksi

- Model Penalaran: `claude-fable`
- Zona Waktu Sistem: `Asia/Jakarta` (WIB, UTC+7)
- Antarmuka Utama: Claude Desktop App (Riset Pratinjau Cowork)
- Engine Integrasi: Claude Agent SDK & Anthropic Messages Runtime
- Batas Konteks & Memori: Persistent file-based auto-memory di `AppData\Local\...\memory`

---

## 4. Status Kesehatan Komponen Inti

| Komponen | Status Runtime | Bukti Verifikasi |
|---|---|---|
| Repositori Git Vault | `FUNCTIONAL` | Git log dan status terverifikasi pada commit lokal |
| Directory Junction Drive C-E (Opsi A) | `CONFIGURED` | Diatur via `SCRIPTS/PASANG-JUNCTION-CLAUDE.bat` & `SCRIPTS/REMEDIASI-COMPACT-HOST.ps1` (verifikasi akhir di host via `MONITOR-SISTEM.ps1`) |
| Bash Tool (`mcp__workspace__bash`) | `FUNCTIONAL` | Uji eksekusi perintah shell Linux berhasil |
| Python VM Runtime | `FUNCTIONAL` | Python 3.10 merespon eksekusi skrip stdlib |
| Scheduled Task Engine | `AVAILABLE` | Tidak ada task terjadwal aktif pada pemeriksaan 2026-11-16 |
| File Deletion Protocol | `VERIFIED` | Izin hapus berkas connected folder disetujui |
| GridCraft Spreadsheet Engine | `VERIFIED` | Evaluasi 500+ formula native, round-trip fidelity ok, remote GUI TCP 7979 |
| WordCraft Document Engine | `VERIFIED` | Reimplementasi Word Rust native, ekspor DOCX/PDF, tracked changes, remote GUI TCP 7981 |

---

## 5. Rujukan Dokumen Terkait

- Dokumen Arsitektur: [[ARSITEKTUR-SISTEM]]
- Katalog Agen: [[AGENT-CATALOG]]
- Tata Kelola Keamanan: [[SECURITY-GOVERNANCE]]
