---
name: daily_activity_pipeline
description: Pipeline pemeliharaan harian vault daily-vault-sync pukul 00:00 WIB berbasis report-only dengan log SYNC-YYYYMMDD.md
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.621Z
---

Alur staging dan pemeliharaan harian di vault `MUALNURDARZA`:
1. **Staging Harian & Deliverable**:
   - Draf catatan mentah dan ide cepat masuk ke `SECOND-BRAIN/INBOX/`.
   - Artefak deliverable tanpa folder tujuan spesifik disimpan ke `DELIVERABLES/TEMPORARY/`.
2. **Task Terjadwal `daily-vault-sync` (Setiap Hari pukul 00:00 WIB, `0 0 * * *`)**:
   - Menjalankan `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` dalam mode **report-only** (tanpa mutasi destruktif, tanpa auto-stub ke `SECOND-BRAIN/WIKI/`, dan tanpa pemindahan paksa file root).
   - Mendukung mode `--dry-run` untuk verifikasi tanpa penulisan disk.
   - Mengabaikan fenced code blocks saat memindai wikilink, memfilter placeholder template, dan menerapkan klasifikasi triage 3 tingkat (*broken links*, *empty nodes*, *zero-quote violations*).
   - Memeriksa antrean `SECOND-BRAIN/INBOX/`, file liar di root, kepatuhan Zero-Emoji, dan status Git.
   - Menyimpan laporan ringkas berformat `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md`.

**Why:** Mencegah pencemaran `SECOND-BRAIN/WIKI/` oleh auto-stub liar dan mencegah pemindahan file secara diam-diam saat cron berjalan otomatis.
**How to apply:** Tindak lanjuti temuan pada `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md` melalui kurasi `KURATOR` atau promosi eksplisit oleh pengguna.
