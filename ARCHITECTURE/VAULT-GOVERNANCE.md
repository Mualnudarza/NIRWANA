---
title: Tata Kelola Vault dan Manajemen Pengetahuan — MUALNURDARZA
version: 1.0.0
date: 2026-11-01
status: verified
type: canonical-registry
owner: KURATOR
tags:
  - vault-governance
  - knowledge-lifecycle
  - naming-conventions
  - obsidian-rules
---

# TATA KELOLA VAULT DAN MANAJEMEN PENGETAHUAN

Dokumen ini menetapkan aturan tata kelola sistem berkas, konvensi penamaan, hierarki penyimpanan pengetahuan, kebijakan tautan Obsidian, serta standar representasi visual pada vault `MUALNURDARZA`.

---

## 1. Batasan dan Fungsi Direktori Vault

```mermaid
flowchart TD
    Root[MUALNURDARZA/]
    
    Root --> Arch[ARCHITECTURE/: Tata kelola sistem, arsitektur, dan registry]
    Root --> Wf[WORKFLOWS/: SOP, prosedur kerja, dan standar operasional]
    Root --> Tpl[TEMPLATES/: Template resmi dokumen, slide, dan kode]
    Root --> Scr[SCRIPTS/: Skrip otomasi pemeliharaan deterministik]
    Root --> Sb[SECOND-BRAIN/: Manajemen pengetahuan berjejaring Obsidian]
    Root --> Del[DELIVERABLES/: Artefak hasil kerja resmi terbitan per proyek]
    Root --> Exc[EXCALIDRAW/: Berkas diagram kanvas visual]
    Root --> Res[RESOURCE/: Aset materi pendukung dan referensi eksternal]
    Root --> Tls[TOOLS/: Perkakas analisis pihak ketiga]

    Sb --> SbInbox[INBOX/: Antrean kurasi catatan baru]
    Sb --> SbWiki[WIKI/: Pengetahuan konsep kanonikal permanen]
    Sb --> SbLogs[LOGS/: Catatan rekam jejak eksekusi harian]

    Del --> DelTemp[TEMPORARY/: Staging buffer luaran belum teralokasi]
```

| Direktori | Fungsi Utama | Batasan Penggunaan |
|---|---|---|
| `ARCHITECTURE/` | Dokumen arsitektur kanonikal dan berkas registry sistem. | Bukan tempat draf dokumen kerja harian. |
| `WORKFLOWS/` | Prosedur operasional baku (SOP) dan pedoman agen. | Hanya untuk naskah prosedur kerja teruji. |
| `TEMPLATES/` | Cetak biru dokumen, presentasi, dan spesifikasi kode. | Template bukan dokumen hasil kerja akhir. |
| `SCRIPTS/` | Utilitas deterministik (Python, shell, batch). | Seluruh skrip wajib mendukung preflight & rollback. |
| `SECOND-BRAIN/INBOX/` | Tempat penampungan sementara sebelum dikurasi. | Bukan tempat karantina berkas mencurigakan. |
| `SECOND-BRAIN/WIKI/` | Catatan konsep permanen kanonikal Obsidian. | Wajib terverifikasi dan mematuhi Zero-Quote. |
| `SECOND-BRAIN/LOGS/` | Jejak audit eksekusi otomatis bertanggal. | Dilarang mencatat nilai kunci rahasia (*secret*). |
| `DELIVERABLES/` | Hasil kerja resmi yang diserahkan ke pengguna. | Terkotak rapi per subfolder proyek spesifik. |
| `DELIVERABLES/TEMPORARY/` | Staging buffer penampungan sementara luaran saat pengguna belum menentukan folder tujuan spesifik. | Berkas transit; dilarang membuat README proyek baru sebelum dipromosikan. |

---

## 2. Aturan Baku Sistem (Root, Naming, dan Sintaks)

### 2.1 Kebijakan Nol Berkas Liar di Root (Zero Root File Policy)
Akar direktori vault hanya boleh menampung berkas konfigurasi resmi sistem:
`CLAUDE.md`, `.gitignore`, `.gitmodules`, `.mcp.json`, `skills-lock.json`, serta direktori resmi bertanda titik (`.claude`, `.claudian`, `.git`, `.obsidian`).
Seluruh berkas dokumen kerja yang tercipta secara tidak sengaja di root wajib dipindahkan ke `SECOND-BRAIN/INBOX/` oleh skrip pemeliharaan berkala.

### 2.2 Konvensi Penamaan Berkas dan Folder
- **Berkas dan Folder Buatan Pengguna di Vault**:
  Wajib menggunakan huruf kapital penuh (`UPPERCASE`), terdiri atas 1 hingga 4 kata, dipisahkan dengan tanda hubung tunggal (`-`).
  *Contoh valid*: `KAMUS-METRIK-KPI.md`, `STANDAR-SOP.md`, `DELIVERABLES/CLOSING-CUSTOMER/`.
  *Contoh terlarang*: `data_kpi.md`, `Draft Revisi Terakhir SOP.docx`.
- **Berkas Konfigurasi Sistem**:
  Mempertahankan format bawaan aplikasi (`.claude`, `.gitignore`, `skills-lock.json`).

### 2.3 Kebijakan Tautan Internal Obsidian (Obsidian Zero-Quote Policy)
Seluruh tautan internal Obsidian berformat kurung siku ganda dilarang dibungkus oleh tanda petik tunggal (`'...'`), tanda petik ganda (`"..."`), maupun tanda backtick.
*Contoh valid*: Rujuk pada [[ARSITEKTUR-SISTEM]] untuk informasi lanjutan.
*Contoh terlarang*: mengapit tautan [[ARSITEKTUR-SISTEM]] dengan tanda kutip ganda (`"`), tanda kutip tunggal (`'`), atau tanda backtick.

### 2.4 Larangan Mutlak Karakter Emoji (Zero Emoji Rule)
Dilarang keras menyematkan karakter emoji atau emoticon apa pun dalam seluruh respon obrolan, berkas Markdown, dokumen deliverable, log harian, maupun diagram sistem.

---

## 3. Standar Representasi Visual

1. **Respon Obrolan Claude Desktop Cowork**:
   Gunakan Mermaid Chart MCP untuk visualisasi proses/alur; jangan gunakan diagram ASCII. ASCII hanya untuk pohon direktori. Jika MCP tidak tersedia, jelaskan dengan teks atau tabel.
2. **Dokumen Resmi Vault (WIKI, WORKFLOWS, ARCHITECTURE, DELIVERABLES)**:
   Menggunakan blok sintaks **Mermaid murni** agar otomatis dirender grafis oleh Obsidian dan penampil dokumen Markdown.
3. **Pohon Direktori**:
   Disajikan dalam bentuk pohon teks ASCII standar (`├──`, `│`, `└──`).

---

## 4. Siklus Hidup Pengetahuan (Knowledge Lifecycle)

```mermaid
flowchart LR
    Intake[Masukan Mentah Pengguna / Riset] --> Inbox[SECOND-BRAIN/INBOX/]
    Inbox --> Review[Kurasi & Ekstraksi KURATOR]
    Review --> Wiki[SECOND-BRAIN/WIKI/]
    Wiki --> Commit[Pelacakan Versi Git]
```

1. **Capture**: Draf atau ide mentah masuk ke antrean `SECOND-BRAIN/INBOX/`.
2. **Distill**: Agen `KURATOR` menyaring intisari konsep dan menghilangkan redundansi.
3. **Crystallize**: Disimpan ke `SECOND-BRAIN/WIKI/` sebagai atomic concept note berjejaring.
4. **Link**: Dihubungkan ke catatan konsep lain menggunakan tautan kurung siku ganda (*wikilink*) tanpa tanda petik maupun backtick.
5. **Preserve**: Perubahan direkam secara atomik ke dalam riwayat repositori Git vault.

---

## 5. Rujukan Dokumen Terkait

- Arsitektur Sistem Utama: [[ARSITEKTUR-SISTEM]]
- Aturan Tautan: [[ATURAN-WIKILINKS]]
- Alur Pemrosesan Catatan: [[PEMROSESAN-SECOND-BRAIN]]
