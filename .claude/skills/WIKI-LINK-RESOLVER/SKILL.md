---
name: "WIKI-LINK-RESOLVER"
description: Memindai, mengklasifikasi, dan menyelesaikan broken/empty wikilinks di Vault. Membuatkan catatan konsep Second Brain secara bermakna tanpa dipaksakan, mengaitkan dokumen terkait, dan membersihkan link sampah.
---
# SKILL: WIKI-LINK RESOLVER & GRAPH WEAVER

## 1. Tujuan Skill
Skill ini digunakan oleh **WIKIDELIA** untuk memproses seluruh tautan kurung siku ganda ([[...]]) yang belum memiliki berkas catatan di dalam Vault. Tujuannya adalah menjadikan Graph View Obsidian hidup, saling terhubung nyata, berbobot intelektual tinggi, dan bebas dari simpul hantu (*unresolved broken links*).

---

## 2. Prinsip Kerja: Tidak Dipaksakan & Anti-Noise
Wikilink bukan sekadar glosarium kata, melainkan jembatan relasi pengetahuan. Saat menemukan tautan kosong, WIKIDELIA melakukan klasifikasi 4 jalur:

1. **Jalur 1: Konsep / Metode / Teori**:
   - Jika tautan merujuk pada metodologi, rumus, prinsip, atau instrumen (contoh: [[Kanban-System]], [[Hukum-Little]], [[SMED]], [[DMAIC]]).
   - Tindakan: Buat catatan baru di `_SYSTEM/CLAUDE-BRAIN/SECOND-BRAIN/CONCEPTS/<NAMA-KONSEP>.md`.
   - Format: Frontmatter standar, definisi formal membumi, mekanisme kerja, rumus (bila ada, pakai raw LaTeX), keterkaitan sistem, dan daftarkan ke `INDEX-MOC.md`.
2. **Jalur 2: Domain Sektor & Entitas Sistem**:
   - Jika merujuk pada industri/sektor bisnis (contoh: [[LOGISTIK-DAN-RANTAI-PASOK]]) simpan di `SECOND-BRAIN/DOMAINS/`.
   - Jika merujuk pada produk/sistem/platform (contoh: [[SLIDEV]], [[OPEN-SLIDE-DECK]]) simpan di `SECOND-BRAIN/ENTITIES/`.
3. **Jalur 3: Keterhubungan Antar-Dokumen (Cross-Document Links)**:
   - Jika tautan merujuk pada dokumen hasil kerja (contoh: [[ANALISA-RESIKO-SISTEM-DASARIA]], [[BPD-PROPOSAL-ERP]], [[TESIS-MAGISTER-PERCEIVED-VALUE]]).
   - Tindakan: Periksa apakah dokumen tersebut sudah ada di folder lain di Vault (`PROJECTS/`, `RESEARCH-ACADEMIC/`, `BUSINESS-OPS/`).
     - Jika sudah ada: Pastikan tautan menunjuk nama berkas yang tepat.
     - Jika belum ada tetapi relevan dengan rencana inisiatif: Siapkan kerangka dokumen awal (*baseline note*) di folder yang sesuai.
4. **Jalur 4: Noise / Kata Umum / Salah Bungkus (Anti-Pemaksaan)**:
   - Jika tautan membungkus kata benda biasa (contoh: [[Pemasok]], [[Konsumen]]), kata kerja, atau istilah sehari-hari yang tidak memiliki kedalaman teori untuk dijadikan catatan independen.
   - Tindakan: **JANGAN buatkan file catatan**. Kembalikan sintaks [[Kata]] menjadi teks biasa `Kata` atau cetak miring `*Kata*` pada dokumen sumber agar tidak membebani Vault dengan catatan sampah satu baris.

---

## 3. Format Baku Catatan Second Brain Baru

Setiap simpul konsep baru wajib menggunakan format bersih berikut:

```markdown
---
node_type: concept
category: <Kategori Konsep>
aliases: [<Nama Lain>]
created: YYYY-MM-DD
updated: YYYY-MM-DD
status: active
---

# <NAMA KONSEP / METODE>

## 1. Definisi & Esensi Inti
[Penjelasan formal yang membumi tanpa istilah berbelit-belit, menjelaskan apa dan mengapa konsep ini penting]

## 2. Mekanisme & Kaidah Operasional
[Cara kerja di lapangan, tahapan eksekusi, atau formula matematis jika ada]

## 3. Keterkaitan Sistem & Penerapan Nyata
- Domain Relevan: [[DOMAINS/...]]
- Dokumen Terkait: [[...]]
```

---

## 4. Aturan Kebersihan Teknis & Larangan Tanda Petik (Zero-Quote Policy)
1. **Larangan Mutlak Tanda Petik**: DILARANG KERAS membungkus wikilink dengan tanda petik tunggal (`'`), tanda petik ganda (`"`), atau backtick (`` ` ``) baik di luar maupun di dalam kurung siku ganda. Tautan wajib polos: [[NAMA-SIMPUL]] atau [[NAMA-SIMPUL|Label Tampilan]]. Tanda petik menyebabkan Obsidian Properties dan parser Markdown memperlakukan tautan sebagai teks string mati sehingga memutus graf relasi.
2. **Prioritas Tautan di Batang Tubuh (Body Links Priority)**: Seluruh relasi pengetahuan dan keterkaitan dokumen wajib ditempatkan pada isi dokumen (body markdown), bukan semata-mata di dalam frontmatter YAML, agar selalu terbaca oleh Graph View tanpa ketergantungan konfigurasi plugin.
3. DILARANG menggunakan emoticon atau emoji dalam catatan apa pun.
4. DILARANG membuat kurung siku ganda di dalam label diagram Mermaid.
5. Seluruh rumus matematika wajib menggunakan raw string escape (`\frac`, `\approx`, `\alpha`, `\bar`, `\times`, `\rho`).
6. Setelah menambah simpul baru, perbarui `_SYSTEM/CLAUDE-BRAIN/SECOND-BRAIN/INDEX-MOC.md`.
