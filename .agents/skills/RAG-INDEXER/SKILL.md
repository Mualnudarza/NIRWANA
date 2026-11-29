---
name: RAG-INDEXER
description: Spesifikasi pemotongan dokumen, metadata commit git, dan protokol sinkronisasi basis data vektor.
---

# PANDUAN OPERASIONAL SKILL RAG-INDEXER

Modul ini memandu agen KURATOR dalam mengelola pipeline Retrieval-Augmented Generation (RAG) pada berkas catatan Second Brain di Obsidian, menjaga integritas embedding, serta memastikan sinkronisasi saat terjadi rollback versi.

---

## 1. Spesifikasi Pemotongan Teks (Chunking Strategy)

- **Ukuran Potongan**: 500 hingga 1000 token per fragmen teks.
- **Overlap Jendela**: 10% hingga 15% (sekitar 50-100 token) di antara potongan yang berdekatan untuk menjaga kesinambungan konteks kalimat.
- **Batas Semantik**: Prioritaskan pemotongan pada batas heading Markdown (`#`, `##`, `###`) atau pemisah tematik horizontal (`---`), bukan memotong di tengah kalimat.

---

## 2. Atribut Metadata per Potongan Vektor

Setiap potongan teks yang dimasukkan ke basis data vektor wajib memuat metadata berikut:

```json
{
  "source_file": "SECOND-BRAIN/WIKI/NAMA-ENTITAS.md",
  "heading_context": "Definisi & Konsep Inti",
  "created_at": "YYYY-MM-DD",
  "commit_hash": "<git_commit_sha>",
  "wikilinks": ["KONSEP-A", "KONSEP-B"],
  "tags": ["arsitektur", "bisnis"]
}
```

---

## 3. Protokol Sinkronisasi & Pembersihan (Rollback Purge)

1. **Deteksi Perubahan Versi**: Ketika perintah rollback Git dijalankan di vault (`git reset --hard`), identifikasi daftar berkas yang berubah atau dihapus melalui perbandingan hash commit.
2. **Pembersihan Vektor (Purge Phantom Chunks)**:
   - Hapus seluruh embedding dari vektor database yang memiliki `commit_hash` dari commit yang dibatalkan.
   - Buat ulang embedding hanya untuk berkas yang kembali ke versi stabil.
3. **Pemberitahuan Status**: Laporkan kepada ORKESTRATOR bahwa indeks RAG telah sinkron 100% dengan kondisi berkas fisik terkini.
