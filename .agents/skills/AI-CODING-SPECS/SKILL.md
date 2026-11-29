---
name: AI-CODING-SPECS
description: Panduan operasional wajib perumusan spesifikasi AI coding berbasis The 4 Files Framework dan paket template TEMPLATES/AI-CODING-SPECS sebelum kode sumber ditulis.
---

# PANDUAN OPERASIONAL SKILL AI-CODING-SPECS

Skill ini merupakan protokol penegakan wajib (*ironclad operational standard*) untuk setiap inisiasi, perancangan, dan pengembangan sistem perangkat lunak (web app, SPA, backend API, maupun sistem fullstack) di dalam ekosistem vault `MUALNURDARZA`.

Skill ini menetapkan **Gerbang Pra-Koding Mutlak (Pre-Coding Quality Gate)**:
Agen AI dilarang keras menulis kode sumber, menjalankan scaffolding proyek, menginisiasi repositori, atau memasang dependensi sebelum seluruh berkas **The 4 Files Framework** selesai dirumuskan dari paket template resmi di `TEMPLATES/AI-CODING-SPECS/`, divalidasi, dan disetujui secara eksplisit oleh pengguna.

---

## 1. Hakikat Masalah: Fenomena Zero-Context Guessing

Ketika agen AI diminta membangun aplikasi tanpa spesifikasi tertulis yang lengkap, AI memulai sesi kerja dari asumsi sepihak (*zero-context guessing*):
1. **Asumsi Liar (*Random Guessing*)**: AI menebak bentuk akhir aplikasi berdasarkan bias dataset, sehingga sistem yang seharusnya berupa portal modular dibangun sebagai kanvas tunggal yang terkunci.
2. **Inkonsistensi Visual**: AI memilih warna acak atau mode gelap/terang tanpa persetujuan, mengabaikan hierarki kontras dan skala 8px.
3. **Overengineering & Scope Creep**: Ketiadaan batasan `Out of Scope` memicu AI memasang modul kompleks (seperti otentikasi rumit atau analitik berat) padahal pengguna hanya menginginkan fungsionalitas lokal yang ramping.
4. **Degradasi Pemeliharaan**: Kode cepat rusak karena tidak ada denah arsitektur dan tabel dependensi terotorisasi.

Solusi mutlak: **Written Brief Pra-Koding** yang disusun secara bertahap dan mengikat seluruh agen AI sebelum baris kode pertama ditulis.

---

## 2. Inventaris Paket Template Resmi (`TEMPLATES/AI-CODING-SPECS/`)

Seluruh pembuatan spesifikasi sistem WAJIB bersumber dari berkas template master di:
`E:\WORKSPACE\MUALNURDARZA\TEMPLATES\AI-CODING-SPECS/`

```text
TEMPLATES/AI-CODING-SPECS/
├── PANDUAN-IMPLEMENTASI.md               # Metodologi operasional adopsi template
├── SHORTCUT-PROMPT.md                    # Generator draf cepat untuk sesi chat
├── CLAUDE.md                             # Berkas jembatan satu baris: @AGENTS.md
├── AGENTS.md                             # Manual onboarding dan aturan root AI
├── README.md                             # Panduan orientasi untuk pengembang manusia
└── DOCS/
    ├── PRD.md                            # Spesifikasi produk, batasan MVP, & Out of Scope
    ├── DESIGN-SYSTEM.md                  # Token visual, kode Hex pasti, & skala 8px
    ├── ARCHITECTURE.md                   # Topologi 5 layer, tech stack resmi, & data flow
    ├── CODE-STYLE.md                     # Konvensi TypeScript strict, penamaan, & status UI
    ├── SECURITY.md                       # Model ancaman, isolasi .env, & validasi Zod
    └── TESTING.md                        # Piramida uji, target coverage, & ambang Quality Gate
```

---

## 3. Tingkatan Paket Spesifikasi

Setiap proyek perangkat lunak diklasifikasikan ke dalam salah satu tingkatan berikut:

| Tingkatan Proyek | Paket Berkas Wajib | Berkas yang Dihasilkan |
|---|---|---|
| **Tingkat 1: Prototipe / MVP** | **Paket Inti (The 4 Files)** | 1. `docs/PRD.md`<br/>2. `docs/DESIGN-SYSTEM.md`<br/>3. `docs/ARCHITECTURE.md`<br/>4. `AGENTS.md` (di root)<br/>5. `CLAUDE.md` (root bridge: `@AGENTS.md`)<br/>6. `README.md` (onboarding manusia) |
| **Tingkat 2: Produksi Penuh / Enterprise** | **Paket Lengkap (8 Berkas)** | Seluruh Paket Inti ditambah:<br/>7. `docs/CODE-STYLE.md`<br/>8. `docs/SECURITY.md`<br/>9. `docs/TESTING.md`<br/>*(Ditambah BRD/FRD/RTM jika pengadaan korporat)* |

---

## 4. Alur Kerja 5 Babak Pra-Koding (Workflow Pipeline)

```mermaid
flowchart TD
    Req["Instruksi Pengguna: Buat / Rancang Sistem"] --> Babak0["Babak 0: Wawancara GRILL-ME (AskUserQuestion)"]
    
    Babak0 --> Babak1["Babak 1: Salin Template dari TEMPLATES/AI-CODING-SPECS/"]
    
    Babak1 --> Babak2["Babak 2: Pengisian Terstruktur Berurutan (PRD -> AGENTS)"]
    
    Babak2 --> Babak3["Babak 3: Audit Kepatuhan & Pembekuan (Frozen Specs)"]
    
    Babak3 --> Gate{"Persetujuan Pengguna Diperoleh?"}
    
    Gate -->|"Belum / Ada Revisi"| Babak2
    Gate -->|"Disetujui"| Babak4["Babak 4: Pelepasan ke PEREKAYASA (Koding Dimulai)"]
```

### Babak 0: Wawancara Klarifikasi GRILL-ME
- Dilakukan oleh `ANALIS` difasilitasi oleh `ORKESTRATOR`.
- Wajib menggunakan tool `AskUserQuestion`.
- Mengunci 4 frontier utama:
  1. **Lingkup MVP & Out of Scope**: Apa alur inti dan apa yang ditolak untuk versi 1.
  2. **Identitas Visual**: Karakter desain, tema gelap/terang, dan warna primer/aksen.
  3. **Arsitektur & Tech Stack**: Framework, runtime, metode persistensi (lokal/cloud).
  4. **Aturan Agen & Mutu**: Ketat/longgar, pengujian, dan penanganan rahasia.

### Babak 1: Instansiasi Template
- Salin template dari `TEMPLATES/AI-CODING-SPECS/` ke repositori target (hanya apabila jalur proyek eksternal disebutkan eksplisit oleh pengguna):
  - Berkas `AGENTS.md`, `CLAUDE.md`, dan `README.md` ditempatkan di root repositori proyek.
  - Berkas spesifikasi teknis ditempatkan di dalam folder `docs/`.
  - Berkas salinan kanonikal dicatat di vault pada `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/` saat staging).

### Babak 2: Pengisian Dokumen Berurutan (Sequential Drafting)
Wajib mengisi dokumen dengan urutan linier tanpa melompat:
1. `docs/PRD.md` (Dipimpin `ANALIS`): Menetapkan apa yang dibuat, target pengguna, metrik, dan pasal `Out of Scope` yang tidak boleh dilanggar.
2. `docs/DESIGN-SYSTEM.md` (Dipimpin `PERANCANG`): Menetapkan kata kunci brand, tabel kode Hex pasti, skala kelipatan 8px, ukuran tipografi pasti (px), radius, dan pustaka ikon. Dilarang kata subjektif seperti "warna cerah" tanpa nilai heksadesimal.
3. `docs/ARCHITECTURE.md` (Dipimpin `PEREKAYASA`): Menetapkan diagram topologi, tabel teknologi terotorisasi, denah pohon folder, dan 5 langkah alur data.
4. `AGENTS.md` & `CLAUDE.md` (Dipimpin `ORKESTRATOR`): Mengonsolidasikan pre-flight checklist, aturan umum engineering, perintah utilitas, dan protokol saat ragu.
5. `README.md` (Dipimpin `KURATOR` & `ANALIS`): Menuliskan ringkasan orientasi pengembang manusia, prasyarat sistem, dan langkah instalasi.
6. *(Untuk Tingkat Produksi)*: `docs/CODE-STYLE.md`, `docs/SECURITY.md`, dan `docs/TESTING.md`.

### Babak 3: Audit Kepatuhan & Quality Gate
- `AUDITOR` memeriksa:
  - Apakah bagian `Out of Scope` pada `PRD.md` telah diisi secara eksplisit.
  - Apakah seluruh token warna pada `DESIGN-SYSTEM.md` memiliki kode Hex pasti.
  - Apakah tabel `Tech Stack` pada `ARCHITECTURE.md` membatasi dependensi secara ketat.
  - Apakah seluruh berkas 100% bebas dari karakter emoji (*Zero Emoji Compliance*).
  - Apakah berkas di root memuat `AGENTS.md` dan `CLAUDE.md` (`@AGENTS.md`).
- `ORKESTRATOR` menyajikan ringkasan spesifikasi kepada pengguna untuk persetujuan pembekuan (*frozen specification*).

### Babak 4: Implementasi Koding (Pelepasan ke PEREKAYASA)
- Hanya setelah Babak 3 disetujui pengguna, `PEREKAYASA` diizinkan memulai pengerjaan kode.
- `PEREKAYASA` wajib membaca `AGENTS.md` dan berkas di `docs/` sebelum menulis berkas sumber apa pun.

---

## 5. Matriks Tanggung Jawab 10 Agen MUALNURDARZA

| Berkas | Lokasi Berkas | Agen Utama | Peran Utama |
|---|---|---|---|
| `PRD.md` | `docs/` | `ANALIS` | Memimpin perumusan masalah, batasan MVP, KPI, dan pasal penolakan `Out of Scope`. |
| `DESIGN-SYSTEM.md` | `docs/` | `PERANCANG` | Mengunci kode warna Hex pasti, tipografi, skala 8px, dan komponen visual. |
| `ARCHITECTURE.md` | `docs/` | `PEREKAYASA` | Mengunci topologi sistem, daftar dependensi terotorisasi, dan alur data. |
| `CODE-STYLE.md` | `docs/` | `PEREKAYASA` | Menetapkan konvensi penamaan, linter, dan penanganan status asinkron UI. |
| `SECURITY.md` | `docs/` | `PENGUJI` | Menetapkan model ancaman, proteksi kredensial .env, dan validasi server Zod. |
| `TESTING.md` | `docs/` | `PENGUJI` & `AUDITOR` | Menetapkan piramida uji, target coverage, dan kriteria Quality Gate. |
| `README.md` | Root | `KURATOR` & `ANALIS` | Menyusun panduan orientasi manusia dan instruksi lingkungan kerja. |
| `AGENTS.md` | Root | `ORKESTRATOR` | Menetapkan pre-flight checklist dan protokol operasional agen AI. |
| `CLAUDE.md` | Root | `ORKESTRATOR` | Menetapkan berkas jembatan satu baris: `@AGENTS.md`. |
| Gerbang Mutu Akhir | Lintas Dokumen | `AUDITOR` & `ORKESTRATOR` | Memverifikasi kelengkapan spesifikasi sebelum kode sumber disentuh. |

---

## 6. Protokol Pemeliharaan Berkas Hidup (Living Document Rule)

Jika di tengah proses implementasi terdapat kebutuhan perubahan arsitektur, penambahan dependensi baru, atau penyesuaian warna:
1. `PEREKAYASA` atau agen terkait **DILARANG LANGSUNG MENGUBAH KODE SUMBER**.
2. Perbarui berkas spesifikasi di `docs/` terlebih dahulu.
3. Lakukan komit perubahan spesifikasi ke Git.
4. Lanjutkan pengkodean sesuai spesifikasi baru yang telah diperbarui.

---

## 7. Kepatuhan Baku Sistem

- **Zero Emoji**: Dilarang keras menggunakan karakter emoji atau emoticon apa pun dalam seluruh berkas spesifikasi, diagram, dan antarmuka.
- **Nilai Deterministik**: Hindari deskripsi ambigu ("bagus", "cepat", "modern"). Gunakan nilai metrik pasti (Hex `#2563EB`, margin `16px`, LCP `< 1.2s`).
- **Isolasi Folder Proyek**: Kode sumber web apps disimpan di direktori eksternal di luar vault (hanya diakses apabila jalur disebutkan eksplisit oleh pengguna dalam sesi aktif). Dokumentasi kanonikal diarsipkan di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/`).
