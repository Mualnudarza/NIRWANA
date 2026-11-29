---
name: daily_activity_pipeline
description: Prosedur manual sinkronisasi vault berbasis report-only dengan log SYNC-YYYYMMDD.md; scheduler daily-vault-sync saat ini tidak aktif.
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
2. **Prosedur Sinkronisasi Manual**:
   - Scheduler engine tetap tersedia, tetapi `daily-vault-sync` tidak aktif per 2026-11-16 (daftar scheduler kosong saat diaudit).
   - Skrip `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` mendukung `--dry-run`; eksekusi normal dapat memindahkan berkas Markdown liar dari root dan menulis log, jadi tinjau cakupan sebelum menjalankan.
   - Audit wikilink mengecualikan fenced code blocks, memfilter placeholder template, dan menerapkan triage 3 tingkat.
   - Tindak lanjuti log `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md` secara manual; jangan mengasumsikan task berjalan otomatis.

**Why:** Mencegah klaim jadwal yang usang dan mutasi berkas tanpa task aktif.
**How to apply:** Jalankan sinkronisasi manual hanya saat diminta; gunakan `--dry-run` untuk pemeriksaan non-mutatif.
