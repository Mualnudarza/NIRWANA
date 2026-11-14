---
name: reference_valkonen_ppt_routing
description: "Aturan pre-flight AskUserQuestion saat membuat presentasi dan opsi engine VISUALISATOR (pptx, academic-pptx, frontend-slides, Canva)"
metadata:
  node_type: memory
  type: reference
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:01:27.625Z
---

Setiap kali ada instruksi pembuatan presentasi (PPT, Slideshow, Slide Deck, PowerPoint), `ORKESTRATOR` dan `VISUALISATOR` WAJIB memicu `AskUserQuestion` terlebih dahulu sebelum eksekusi pembuatan berkas.

**Opsi Mesin Pembuatan yang Wajib Ditawarkan:**
1. `pptx` (Python Native Standar): Pembuatan slide objek PowerPoint murni via `python-pptx` untuk laporan bisnis dan operasional yang mudah diedit.
2. `academic-pptx` (Presentasi Akademik & Tesis): Slide minimal berstandar riset, konferensi, dan sidang magister.
3. `frontend-slides` (HTML Presentation 16:9 / Web Slides): Presentasi interaktif single-file HTML berbasis web, responsif, kontrol keyboard, dan dapat diekspor ke PDF.
4. `Canva` (Desain Grafis / Templat Brand): Pembuatan slide via ekosistem Canva MCP tools.

**Why:** Mencegah asumsi sepihak atas format presentasi yang dibutuhkan (PowerPoint teredit vs riset akademik vs HTML web interaktif vs desain Canva).
**How to apply:** Saat menerima permintaan pembuatan slide/presentasi yang belum spesifik formatnya, panggil `AskUserQuestion` dengan opsi di atas lalu delegasikan ke `VISUALISATOR` (Direktorat IV).
