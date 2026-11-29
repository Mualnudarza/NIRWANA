# TATA KELOLA WIKILINKS DAN PEMELIHARAAN CATATAN SECOND BRAIN

Dokumen ini memuat aturan resmi tata kelola tautan internal Obsidian (*wikilinks* berformat kurung siku ganda), penamaan entitas, serta protokol resolusi tautan rusak (broken links) atau catatan rintisan kosong (empty stubs) dalam ekosistem Obsidian Second Brain pada vault `MUALNURDARZA`.

---

## 1. Prinsip Utama & Kebijakan Format

### 1.1 Zero-Quote Policy
Tautan internal berformat kurung siku ganda dilarang keras dibungkus dengan tanda petik tunggal (`'...'`), tanda petik ganda (`"..."`), maupun tanda backtick.
- Contoh Benar: [[PROTOKOL-ROLLBACK]], [[VAULT-GOVERNANCE]]
- Contoh Salah: mengapit kurung siku ganda dengan tanda petik ganda (`"`), tanda petik tunggal (`'`), atau backtick di sekitar tautan.

### 1.2 Konvensi Penamaan Berkas Catatan
- Huruf kapital penuh (UPPERCASE).
- Panjang nama berkas antara 1 hingga 4 kata.
- Pemisah antarkata menggunakan tanda hubung tunggal (`-`).
- Format berkas murni Markdown (`.md`).
- Contoh: `KONSEP-SECOND-BRAIN.md`, `KERANGKA-RAG-HYBRID.md`.

### 1.3 Larangan Halaman Wiki untuk Skill Agen
Modul skill lokal (`.claude/skills/`) dan skill global berstatus murni sebagai fungsi eksekusi sistem. Dilarang membuat halaman wiki di `SECOND-BRAIN/WIKI/` untuk merepresentasikan nama skill guna mencegah polusi graf relasi pengetahuan Obsidian.

### 1.4 Wikilink pada Deliverable Internal
Pada deliverable internal berformat Markdown, tautkan catatan atau dokumen vault relevan yang sudah ada. Untuk konsep permanen penting tanpa halaman, ajukan usulan halaman wiki dan tunggu persetujuan pengguna sebelum membuatnya. Jangan menambahkan wikilink mentah ke dokumen biner/resmi yang melarang sintaks tersebut; gunakan rujukan judul/path biasa.

### 1.5 Larangan Karakter Emoticon
Dilarang menyematkan karakter emoji atau emoticon apa pun dalam nama berkas, metadata YAML frontmatter, maupun teks isi catatan.

---

## 2. Protokol Resolusi Tautan Rusak & Catatan Kosong (3-Tier Triage)

Pemeliharaan kesehatan graf pengetahuan dikelola secara otomatis oleh agen `KURATOR` menggunakan kerangka kerja 3 tingkat (3-tier triage):

```mermaid
flowchart TD
    A["Pindai Tautan Internal Wikilinks"] --> B{"Apakah Berkas Target Eksis?"}
    B -- "Ya" --> C{"Apakah Berkas Kosong?"}
    B -- "Tidak" --> D["Evaluasi Pola Nama Tautan"]
    
    C -- "Tidak" --> E["Status Valid (Taut Sehat)"]
    C -- "Ya" --> F["Tingkat 3: Meaningful Seed Creation"]
    
    D --> G{"Apakah Typo / Variasi Sinonim?"}
    G -- "Ya" --> H["Tingkat 1: Remap ke Berkas Kanonikal"]
    G -- "Tidak" --> I{"Apakah Konsep Fundamental Baru?"}
    
    I -- "Tidak (Kata Kasual/Deskriptif)" --> J["Tingkat 2: Delink (Hapus Tanda Kurung Siku)"]
    I -- "Ya (Entitas/Konsep Valid)" --> F
    
    H --> K["Perbarui Dokumen Sumber"]
    J --> K
    F --> L["Tulis Berkas Rintisan di SECOND-BRAIN/WIKI/"]
```

### Tingkat 1: Remap (Pemetaan Ulang)
Kondisi: Tautan merujuk pada nama berkas yang salah ketik (typo), variasi penulisan non-kapital, atau sinonim dari konsep yang telah memiliki berkas kanonikal di `SECOND-BRAIN/WIKI/`.
Tindakan: `KURATOR` langsung memperbarui teks pada berkas sumber agar menunjuk tepat ke nama kanonikal.
Contoh: variasi huruf kecil seperti `protokol-rollback` di dalam kurung siku ganda dinormalisasi menjadi [[PROTOKOL-ROLLBACK]].

### Tingkat 2: Delink (Penghapusan Kurung Tautan)
Kondisi: Tautan disematkan pada kata-kata percakapan kasual, frasa kerja umum, atau istilah umum yang tidak merepresentasikan entitas atau konsep pengetahuan mandiri.
Tindakan: `KURATOR` menghapus karakter kurung siku ganda tanpa menghapus kata aslinya.
Contoh: frasa bertanda kurung siku liar pada kata kerja kasual diubah menjadi teks biasa tanpa kurung siku ganda.

### Tingkat 3: Meaningful Seed Creation (Pembuatan Catatan Rintisan Berstruktur)
Kondisi: Tautan merujuk pada konsep bisnis, teknis, atau akademik penting yang belum dibuatkan berkasnya, atau berkas target ditemukan dalam keadaan kosong (0 byte).
Tindakan: `KURATOR` membuat berkas rintisan bermakna di `SECOND-BRAIN/WIKI/` dengan struktur wajib berikut:

```markdown
---
id: NAMA-KONSEP
title: "NAMA KONSEP LENGKAP"
type: concept
tags: [domain, topik, rintisan]
aliases: [ALIAS-SATU, ALIAS-DUA]
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: seed
---

# NAMA KONSEP LENGKAP

## 1. Definisi Operasional
[Uraian singkat 1-2 kalimat lugas mengenai esensi konsep tanpa teks pembuka bertele-tele]

## 2. Konteks Penggunaan & Relevansi
[Uraian mengapa konsep ini penting dalam ekosistem sistem atau proyek aktif]

## 3. Catatan Terkait / Rujukan Silang
- [DOKUMEN-TERKAIT-1]
- [DOKUMEN-TERKAIT-2]
```

---

## 3. Jadwal & Verifikasi Audit
Audit wikilinks dijalankan pada:
1. Setiap sesi sebelum checkpoint atau rilis deliverable resmi.
2. Setiap kali ada penambahan kumpulan catatan baru di `SECOND-BRAIN/INBOX/`.
3. Sebelum proses re-indeksasi RAG dijalankan.
