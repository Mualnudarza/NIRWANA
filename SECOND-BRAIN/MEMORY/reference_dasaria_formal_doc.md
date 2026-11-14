---
name: dasaria_formal_doc
description: Template and formatting rules for Dasaria formal documents (.docx)
metadata:
  node_type: memory
  type: reference
  originSessionId: 92e057ee-56b0-4d0f-86ef-52c2feb3a379
  modified: 2026-10-01T03:23:21.995Z
---

Aturan format dokumen formal Dasaria:
1. Background Otentik (Watermark Penuh):
   - Background otentik Dasaria (kop logo atas + PT Griva Telko Nusantara bawah) diterapkan sebagai Full Page Background (Watermark) di belakang teks (`behindDoc="1"`, `wrapNone`, `posOffset="0"`, `relativeFrom="page"`, dimensi penuh A4 `7560000 x 10692000` EMUs, tanpa crop `<a:srcRect>`).
2. Heading 1 (H1): 14pt Bold, format nomor (X) (misal: 1. Pendahuluan)
3. Heading 2 (H2): 12pt Bold, format nomor (X.X) (misal: 1.1 Latar Belakang)
4. Heading 3 (H3): 12pt Bold/Italic, format nomor (X.X.X) (misal: 1.1.1 Rincian)
5. Body text / Paragraph: Times New Roman 12pt, Justify (Rata Kiri-Kanan), Spacing 1.15, after 6pt.
6. Margin halaman: Atas: 2.54 cm, Bawah: 2.54 cm, Kiri: 2.54 cm, Kanan: 2.06 cm (0.81 in).
7. Cover / Header tabel metadata (halaman 1):
   - Judul Dokumen (22-24pt Bold Times New Roman, Center, warna #1B365D)
   - Tabel metadata identitas (Versi, Tanggal, Dibuat: Muhammad Alif Nur Darwanza, Jenis, Project Director, Audiens)
   - Isi dokumen mulai langsung di halaman 2 (PageBreak tunggal).
8. Struktur: Mengikuti struktur outline Markdown yang dikirimkan user di sesi chat.
9. Skill tersimpan: `anthropic-skills:dokumen-formal-dasaria` siap dipakai di semua sesi berikutnya.
