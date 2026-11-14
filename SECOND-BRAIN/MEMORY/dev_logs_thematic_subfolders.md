---
name: dev_logs_thematic_subfolders
description: Aturan pengorganisasian subfolder tematik di SECOND-BRAIN/LOGS/ dan DELIVERABLES/ agar bebas penumpukan datar
metadata:
  node_type: memory
  type: feedback
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:01:26.729Z
---

DILARANG mencampuradukkan log tematik atau artefak deliverable dalam satu folder datar tanpa pengelompokan jelas:
- `SECOND-BRAIN/LOGS/`: Gunakan untuk laporan sync harian (`SYNC-YYYYMMDD.md`) serta subdirektori tematik keputusan atau log pengembangan (`KEAMANAN-SISTEM/`, `TATA-KELOLA-DWP/`, `SOP-DASARIA/`, `INTEGRASI-SCRIPT/`).
- `DELIVERABLES/`: Gunakan `DELIVERABLES/TEMPORARY/` saat pengguna belum menyebutkan folder tujuan spesifik; pindahkan ke `DELIVERABLES/<NAMA-PROYEK>/` hanya atas perintah promosi eksplisit.

**Why:** Mencegah penumpukan datar yang membingungkan dan menjaga pemisahan antara antrean staging dengan arsip tematik permanen.
**How to apply:** Saat menyimpan log pengembangan tematik, tempatkan di subfolder yang sesuai dalam `SECOND-BRAIN/LOGS/`; untuk hasil kerja baru tanpa target eksplisit, gunakan `DELIVERABLES/TEMPORARY/`.
