---
name: TASK-ROUTER
description: Logika perutean instruksi pengguna ke 4 direktorat, model keputusan truth table TypeSafe, protokol quality gate, dan format koordinasi kerja.
---

# PANDUAN OPERASIONAL SKILL TASK-ROUTER

Modul ini digunakan oleh agen basis ORKESTRATOR untuk menganalisis instruksi pengguna, memecah tugas menjadi paket kerja modular, menentukan agen pelaksana yang tepat menggunakan model keputusan TypeSafe (Truth Table & Calibrated Judgments), serta menegakkan gerbang kendali mutu sebelum hasil diserahkan.

---

## 1. Model Keputusan TypeSafe untuk Perutean Tugas

Mengadopsi prinsip inti TypeSafe: **"Judgments as Inputs, Decisions in Truth Table"**. ORKESTRATOR tidak melakukan tebakan spekulatif atas penugasan agen, melainkan mendekonstruksi kondisi tugas ke dalam penilaian terkalibrasi (*typed atomic judgments*) lalu mengevaluasinya melalui tabel kebenaran deterministik.

### 1.1 Dekonstruksi State Masukan
Setiap instruksi pengguna didekonstruksi menjadi variabel state berikut:

- `primary_intent`: Choice [eksplorasi_konsep, spesifikasi_bisnis, rekayasa_software, desain_antarmuka, audit_kepatuhan, dokumen_formal, visual_slide, animasi_video, tata_kelola_vault]
- `is_underspecified`: Noul (probabilitas 0.0 - 1.0 bahwa instruksi bersifat luas/ambigu dan membutuhkan wawancara penajaman)
- `has_frozen_specs`: Boolean (apakah dokumen The 4 Files Framework di docs/ dan root sudah lengkap dari TEMPLATES/AI-CODING-SPECS/ dan disetujui pengguna?)
- `needs_historical_rag`: Noul (probabilitas 0.0 - 1.0 bahwa penyelesaian tugas memerlukan rujukan catatan historis/proyek terdahulu di SECOND-BRAIN)
- `risk_level`: Score [1: Eksplorasi/Draf Internal, 2: Dokumen Kerja Menengah, 3: Terbitan Formal/Produksi Berisiko Tinggi]
- `output_target`: Choice [chat_only, second_brain_wiki, templates, workflows, architecture, deliverables_temporary, deliverables_project]
  * `deliverables_temporary`: Default untuk seluruh luaran resmi stakeholder jika pengguna **tidak menyebutkan folder tujuan spesifik** (`DELIVERABLES/TEMPORARY/<NAMA-BERKAS>`). Dilarang membuat subfolder baru secara sepihak.
  * `deliverables_project`: Luaran resmi yang foldernya **secara eksplisit ditentukan** oleh pengguna atau dipromosikan (`DELIVERABLES/<NAMA-PROYEK>/<NAMA-BERKAS>`).

### 1.2 Standar Routing, Delegasi, dan Pelaporan

Sebelum pekerjaan besar, rangkum tujuan, cakupan, dan hasil yang diharapkan lalu minta konfirmasi. Delegasikan pekerjaan multi-domain, audit luas/banyak berkas, atau bagian independen yang dapat berjalan paralel. Tugas sederhana/satu-domain ditangani langsung; pilih agen berdasarkan domain, bukan jumlah agen.

Untuk dokumen formal, patuhi format yang diminta: WordCraft untuk DOCX/PDF, GridCraft untuk XLSX. Markdown tetap Markdown kecuali pengguna meminta konversi. Gunakan tool yang tersedia dan relevan; jangan menyatakan pemakaian tool yang tidak benar-benar terjadi.

Untuk deliverable internal, tautkan catatan/dokumen vault relevan yang sudah ada. Bila konsep permanen penting belum punya halaman, usulkan halaman wiki dan tunggu persetujuan sebelum membuatnya.

Setiap task/sesi kerja yang menghasilkan pekerjaan wajib ditutup dengan laporan di chat, termasuk tugas tanpa berkas, audit, delegasi, dan sesi latar belakang. Sertakan pekerjaan, agen aktual, skill/tool aktual, hasil/kesimpulan, lokasi, verifikasi; tulis “tidak ada” atau “belum diverifikasi” bila sesuai. Jangan hanya menaruh hasil di log/berkas atau mengklaim yang tidak dilakukan. Pertanyaan sederhana tanpa pekerjaan boleh singkat.

---

### 1.3 Tabel Kebenaran (Truth Table) Penugasan Agen

**Catatan:** penomoran bagian berikutnya perlu disesuaikan saat pemeliharaan dokumen.

| `primary_intent` | `is_underspecified` | `has_frozen_specs` | `needs_rag` | `risk_level` | Alur Kerja Pipeline Agen (Sekuensial) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `eksplorasi_konsep` | - | - | - | 1 | `ORKESTRATOR` (Framework JELAS, respon mandiri di chat) |
| `spesifikasi_bisnis` | > 0.6 | - | - | 2-3 | `ANALIS` (GRILL-ME) -> `ANALIS` (BRD/FRD) -> `AUDITOR` (QA) |
| `spesifikasi_bisnis` | <= 0.6 | - | > 0.5 | 2-3 | `KURATOR` (RAG) -> `ANALIS` (Spesifikasi) -> `AUDITOR` (QA) |
| `spesifikasi_bisnis` | <= 0.6 | - | <= 0.5 | 2-3 | `ANALIS` (Spesifikasi Kebutuhan) -> `AUDITOR` (Format Review) |
| `rekayasa_software` | - | **FALSE** | - | 1-3 | **Fase 0 Wajib Pra-Koding (AI-CODING-SPECS)**:<br/>1. `ANALIS` (Wawancara GRILL-ME via `AskUserQuestion`)<br/>2. Salin template dari `TEMPLATES/AI-CODING-SPECS/`<br/>3. `ANALIS` & `PERANCANG` & `PEREKAYASA` susun The 4 Files (`docs/PRD.md`, `docs/DESIGN-SYSTEM.md`, `docs/ARCHITECTURE.md`, `AGENTS.md`)<br/>4. `ORKESTRATOR` & `AUDITOR` (Quality Gate & Konfirmasi Pengguna)<br/>*(Dilarang keras menyentuh kode sebelum tahap ini disetujui)* |
| `rekayasa_software` | - | **TRUE** | - | 1-3 | `PEREKAYASA` (Implementasi terpandu spesifikasi `docs/` & `AGENTS.md`) -> `PENGUJI`/`AUDITOR` (Uji QA & Verifikasi) |
| `desain_antarmuka` | - | - | - | 1-3 | `PERANCANG` (UI/UX) -> `PEREKAYASA` (Komponen) -> `AUDITOR` (A11y) |
| `audit_kepatuhan` | - | - | - | 2-3 | `AUDITOR` (Format/Kepatuhan Dokumen) atau `PENGUJI` (Keamanan Siber) |
| `dokumen_formal` | - | - | > 0.5 | 2-3 | `KURATOR` (Sintesis) -> `PENYUSUN` (Word Dasaria/Excel/PDF) -> `AUDITOR` |
| `visual_slide` | - | - | - | 1-3 | `VISUALISATOR` (PPTX/HTML Slide/BPMN) -> `AUDITOR` (Review) |
| `animasi_video` | - | - | - | 2-3 | `SUTRADARA` (ReelMimic Storyboard & Aset) -> `AUDITOR` (Lisensi) |
| `tata_kelola_vault` | - | - | - | 1-2 | `KURATOR` (Organisasi/Wiki) atau `ORKESTRATOR` (Skrip Sinkronisasi) |

---

## 2. Matriks Penugasan 4 Direktorat

| Domain Tugas | Direktorat Pelaksana | Agen Utama | Agen Pendukung |
| :--- | :--- | :--- | :--- |
| Analisis Kebutuhan, BRD, FRD, RTM | Direktorat I | ANALIS | KURATOR |
| Analisis Data, SQL, Kamus KPI | Direktorat I | ANALIS | - |
| Penajaman Ide, Evaluasi Bisnis | Direktorat I | ANALIS | - |
| Riset Tesis, Studi Ilmiah | Direktorat I | KURATOR | - |
| Pengelolaan Wikilinks, Second Brain, RAG | Direktorat I | KURATOR | - |
| Rekayasa Perangkat Lunak, Kode, DB | Direktorat II | PEREKAYASA | PERANCANG |
| Desain Antarmuka, Design System, UX | Direktorat II | PERANCANG | PEREKAYASA |
| Audit Dokumen, Cek Kepatuhan Format | Direktorat III | AUDITOR | - |
| QA Testing, Pengujian Fungsional | Direktorat III | AUDITOR | - |
| Uji Penetrasi Keamanan Siber | Direktorat III | PENGUJI | - |
| Dokumen Formal Word Dasaria, Excel, PDF | Direktorat IV | PENYUSUN | - |
| Presentasi Slide, BPMN, Diagram Arsitektur | Direktorat IV | VISUALISATOR | - |
| Produksi Video Animasi 2D | Direktorat IV | SUTRADARA | - |

---

## 3. Alur Pendelegasian 4 Langkah

1. **Analisis Intensi & Evaluasi Truth Table**:
   Dekomposisi state masukan sesuai prinsip TypeSafe. Jika tugas mencakup banyak domain (contoh: pembuatan SOP yang butuh dokumen Word dan diagram alur), tetapkan rantai sekuensial antar-agen.

2. **Pengambilan Konteks Grounding (RAG)**:
   Panggil agen KURATOR jika `needs_historical_rag > 0.5` untuk mengekstrak catatan historis, template lama, atau materi riset di SECOND-BRAIN.

3. **Eksekusi Spesialis**:
   Serahkan pelaksanaan tugas teknis ke agen posisi yang berwenang. Jangan membiarkan agen mengeksekusi di luar domainnya.

4. **Gerbang Kendali Mutu (Quality Gate)**:
   Sebelum diserahkan ke pengguna:
   - Dokumen formal wajib diverifikasi oleh AUDITOR (bebas emoji, font 14/12pt justify, watermark resmi).
   - Diagram visual wajib diverifikasi oleh AUDITOR atau VISUALISATOR (notasi standar, format Mermaid/Draw.io).
   - Kode aplikasi wajib melalui verifikasi fungsi dan bebas kompleksitas tidak perlu (prinsip YAGNI).

---

## 4. Format Penyerahan Laporan Koordinasi

Setiap koordinasi tugas disampaikan dengan ringkas, lugas, dan terstruktur:

- **Paket Tugas**: Rincian tujuan dan ruang lingkup.
- **Model Keputusan**: Evaluasi singkat state masukan TypeSafe.
- **Pelaksana**: Agen yang benar-benar ditugaskan.
- **Skill/Tool Aktual**: Hanya yang benar-benar digunakan.
- **Artefak Luaran**: Format berkas dan lokasi penyimpanan di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/` jika folder tujuan belum ditentukan pengguna).
- **Verifikasi**: Pemeriksaan yang benar-benar dilakukan; nyatakan jika tidak ada.
