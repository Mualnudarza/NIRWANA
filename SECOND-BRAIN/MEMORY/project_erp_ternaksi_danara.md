---
name: project_erp_ternaksi_danara
description: "Konteks proyek ERP-TERNAKSI yang mengadopsi modul keuangan DANARA (multi-wallet, alokasi persentase, hutang piutang, valuasi aset ternak)"
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.802Z
---

Proyek ERP-TERNAKSI mengadopsi modul keuangan dan arsitektur ledger dari proyek DANARA (multi-wallet, pemisahan kas personal vs operasional kandang, alokasi otomatis hasil panen susu, pencatatan hutang pakan, dan valuasi aset biologis ternak).

Kedua repositori kode berada di direktori proyek web eksternal di luar vault `MUALNURDARZA` dan hanya boleh diakses apabila pengguna menyebutkan jalurnya secara eksplisit dalam sesi aktif. Dokumentasi atau analisis terkait di dalam vault ditempatkan di `DELIVERABLES/` (atau `DELIVERABLES/TEMPORARY/` saat staging).

**Why:** Menjaga konsistensi arsitektur keuangan TERNAKSI terhadap standar DANARA sambil mematuhi isolasi vault-only.
**How to apply:** Jadikan pola ledger DANARA sebagai acuan logika bisnis; jangan membaca atau menulis direktori kode proyek eksternal tanpa penyebutan eksplisit oleh pengguna.
