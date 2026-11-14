---
name: neural_second_brain
description: Arsitektur Second Brain Obsidian di E:\WORKSPACE\MUALNURDARZA\SECOND-BRAIN\ dan kebijakan Dual-Layer Link Hygiene
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.712Z
---

Arsitektur Second Brain Vault `MUALNURDARZA`:
- `SECOND-BRAIN/INBOX/`: Antrean tangkapan ide kasar dan catatan yang belum dikurasi.
- `SECOND-BRAIN/WIKI/`: Catatan konsep permanen berstruktur RAG menggunakan `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md` (metadata YAML wajib dan heading 3 babak).
- `SECOND-BRAIN/LOGS/`: Laporan pemeliharaan harian (`SYNC-YYYYMMDD.md`) dan log keputusan/pengembangan per subfolder tematik.

Kebijakan Kebersihan Tautan Obsidian:
1. **Obsidian Zero-Quote Policy**: Dilarang membungkus `[[wikilinks]]` dengan tanda petik tunggal (`'`), ganda (`"`), atau backtick (`` ` ``).
2. **Anti-Ghost Link Policy**: Hanya tautkan simpul/dokumen yang nyata ada di vault (atau dicatat eksplisit sebagai rencana kurasi `KURATOR`). Jangan membungkus kata benda biasa dengan `[[...]]`.
3. **Mermaid Bersih**: Dilarang menyematkan `[[...]]` di dalam node atau label diagram Mermaid.
4. **Lapisan Luaran Bersih (Clean Deliverable Layer)**: Dokumen biner ekspor (.docx, .xlsx, .pptx, .pdf) harus bebas dari sintaks `[[...]]`.

**Why:** Menjaga Graph View Obsidian bersih dari simpul hantu dan siap untuk pengindeksan RAG tanpa error parser.
**How to apply:** Gunakan `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md` saat `KURATOR` membuat catatan baru di `SECOND-BRAIN/WIKI/`, dan rujuk `WORKFLOWS/ATURAN-WIKILINKS.md`.
