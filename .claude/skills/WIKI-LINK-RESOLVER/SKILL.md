---
name: "WIKI-LINK-RESOLVER"
description: Memindai, mengklasifikasi, dan menyelesaikan broken/empty wikilinks di Vault. Membuatkan catatan konsep Second Brain secara bermakna tanpa dipaksakan, mengaitkan dokumen terkait, dan membersihkan link sampah.
---
# SKILL: WIKI-LINK RESOLVER & GRAPH WEAVER

## 1. Tujuan Skill
Skill ini digunakan oleh agen **KURATOR** untuk memproses seluruh tautan kurung siku ganda yang belum memiliki berkas catatan di dalam vault `MUALNURDARZA`. Tujuannya adalah menjadikan Graph View Obsidian hidup, saling terhubung nyata, berbobot intelektual tinggi, dan bebas dari simpul hantu (*unresolved broken links*).

---

## 2. Prinsip Kerja: Tidak Dipaksakan & Anti-Noise
Wikilink bukan sekadar glosarium kata, melainkan jembatan relasi pengetahuan. Saat menemukan tautan kosong, `KURATOR` melakukan klasifikasi 4 jalur:

1. **Jalur 1: Konsep / Metode / Teori**:
   - Jika tautan merujuk pada metodologi, rumus, prinsip, atau instrumen (misal: Kanban-System, Hukum-Little, SMED, DMAIC).
   - Tindakan: Buat catatan baru di `SECOND-BRAIN/WIKI/<NAMA-KONSEP>.md` mengikuti struktur kanonikal `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md`.
   - Format: Frontmatter YAML standar RAG (`id`, `title`, `type`, `tags`, `aliases`, `created`, `updated`, `status`, `summary`), definisi operasional membumi, konteks penggunaan, formula (bila ada, pakai raw LaTeX), serta rujukan silang valid.
2. **Jalur 2: Domain Sektor & Entitas Sistem**:
   - Jika merujuk pada industri/sektor bisnis atau produk/sistem/platform yang layak menjadi catatan permanen.
   - Tindakan: Simpan catatan di `SECOND-BRAIN/WIKI/<NAMA-SIMPUL>.md` menggunakan `type: domain` atau `type: entity` sesuai `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md`.
3. **Jalur 3: Keterhubungan Antar-Dokumen (Cross-Document Links)**:
   - Jika merujuk pada dokumen hasil kerja atau pedoman sistem.
   - Tindakan: Periksa apakah dokumen tersebut sudah ada di `WORKFLOWS/`, `ARCHITECTURE/`, `TEMPLATES/`, `SECOND-BRAIN/`, atau `DELIVERABLES/`.
     - Jika sudah ada: Pastikan tautan menunjuk nama berkas yang tepat (format `UPPERCASE-KEBAB`).
     - Jika belum ada tetapi relevan dengan rencana inisiatif di folder proyek resmi: Siapkan catatan rujukan yang sesuai atau konfirmasi ke pengguna sebelum membuat berkas baru.
4. **Jalur 4: Noise / Kata Umum / Salah Bungkus (Anti-Pemaksaan)**:
   - Jika tautan membungkus kata benda biasa (misal: Pemasok, Konsumen), kata kerja, placeholder template, atau istilah sehari-hari yang tidak memiliki kedalaman teori independen.
   - Tindakan: **JANGAN buatkan file catatan**. Hapus tanda kurung siku ganda pada dokumen sumber sehingga kembali menjadi teks biasa atau cetak miring agar tidak membebani vault dengan catatan sampah satu baris (*seed stub*).

---

## 3. Format Baku Catatan Second Brain Baru

Setiap simpul catatan permanen di `SECOND-BRAIN/WIKI/` wajib mengikuti `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md`:

```markdown
---
id: NAMA-KONSEP-KAPITAL
title: "NAMA KONSEP LENGKAP"
type: concept
tags:
  - domain-utama
  - sub-topik
aliases:
  - ALIAS-SATU
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: permanent
summary: Ringkasan 1-2 kalimat padat mengenai esensi konsep untuk retrieval semantik awal.
---

# NAMA KONSEP LENGKAP

## 1. Definisi Operasional
[Penjelasan formal yang membumi tanpa istilah berbelit-belit, menjelaskan apa dan mengapa konsep ini penting]

## 2. Konteks Penggunaan & Relevansi
[Cara kerja di lapangan, tahapan eksekusi, atau formula matematis jika ada]

## 3. Catatan Terkait / Rujukan Silang
- [DOKUMEN-TERKAIT-1]
- [DOKUMEN-TERKAIT-2]
```

---

## 4. Aturan Kebersihan Teknis & Larangan Tanda Petik (Zero-Quote Policy)
1. **Larangan Mutlak Tanda Petik**: DILARANG KERAS membungkus wikilink dengan tanda petik tunggal (`'`), tanda petik ganda (`"`), atau backtick baik di luar maupun di dalam kurung siku ganda. Tautan wajib polos tanpa pembungkus kutipan. Tanda petik menyebabkan Obsidian Properties dan parser Markdown memperlakukan tautan sebagai teks string mati sehingga memutus graf relasi.
2. **Prioritas Tautan di Batang Tubuh (Body Links Priority)**: Seluruh relasi pengetahuan dan keterkaitan dokumen wajib ditempatkan pada isi dokumen (body markdown), bukan semata-mata di dalam frontmatter YAML, agar selalu terbaca oleh Graph View tanpa ketergantungan konfigurasi plugin.
3. DILARANG menggunakan emoticon atau emoji dalam catatan apa pun.
4. DILARANG membuat kurung siku ganda di dalam label diagram Mermaid atau di dalam blok kode contoh mentah yang memicu false-positive broken link.
5. Seluruh rumus matematika wajib menggunakan raw string escape (`\frac`, `\approx`, `\alpha`, `\bar`, `\times`, `\rho`).
6. Rujukan tata kelola tautan: [[ATURAN-WIKILINKS]] dan [[PEMROSESAN-SECOND-BRAIN]].
