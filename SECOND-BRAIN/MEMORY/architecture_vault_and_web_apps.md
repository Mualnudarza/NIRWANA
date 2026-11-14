---
name: architecture_vault_and_web_apps
description: Pemisahan arsitektur antara vault pengetahuan MUALNURDARZA dan repositori kode proyek eksternal serta aturan isolasi akses
metadata:
  node_type: memory
  type: reference
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.529Z
---

Arsitektur Pemisahan Vault dan Repositori Kode Eksternal:
1. **Vault MUALNURDARZA (`E:\WORKSPACE\MUALNURDARZA`)**:
   - Pusat pengetahuan Second Brain (`SECOND-BRAIN/`), SOP (`WORKFLOWS/`), blueprint sistem (`ARCHITECTURE/`), template (`TEMPLATES/`), dan dokumen spesifikasi (`DELIVERABLES/`).
   - DILARANG menyimpan `node_modules`, build artifact (`dist/`), atau runtime aplikasi web di dalam Vault.
   - Dokumentasi proyek ditempatkan di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/` saat staging).
2. **Proyek Kode Web Eksternal**:
   - Seluruh kode sumber aplikasi web, `package.json`, dan runtime berada di direktori proyek terpisah di luar Vault.
   - **Aturan Isolasi Vault-Only**: Agen yang bekerja di `MUALNURDARZA` DILARANG membaca atau menulis folder proyek eksternal di luar Vault, KECUALI pengguna menyebutkan jalur proyek eksternal tersebut secara eksplisit di sesi aktif.
3. **Kebijakan Anti-Ghost Link**:
   - Wikilink `[[...]]` hanya untuk simpul/dokumen yang benar-benar ada di Vault (atau kandidat yang sengaja dicatat untuk kurasi). Dilarang membungkus kata benda umum dengan kurung siku ganda.

**Why:** Mencegah pembengkakan Vault oleh dependensi kode sekaligus menutup kebocoran baca/tulis lintas proyek tanpa izin eksplisit pengguna.
**How to apply:** Gunakan `E:\WORKSPACE\MUALNURDARZA` sebagai batas baca/tulis default; hanya sentuh direktori eksternal bila pengguna menyebutnya secara eksplisit dalam sesi berjalan.
