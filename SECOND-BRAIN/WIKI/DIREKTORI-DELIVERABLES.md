# DIREKTORI MASTER DELIVERABLES DAN PEMETAAN INISIATIF

Dokumen rujukan ini merupakan indeks pusat (*single source of truth*) yang memetakan seluruh inisiatif proyek, subfolder luaran di `DELIVERABLES/`, konteks bisnis, serta tautan dokumen konsep di `SECOND-BRAIN/WIKI/`. Dokumen ini digunakan oleh pengguna dan agen AI untuk memahami konteks pekerjaan secara instan dan menentukan penempatan berkas deliverable tanpa keraguan.

Prosedur penentuan jalur, aturan penanganan tugas baru, dan mekanisme staging transit diatur dalam [[PROTOKOL-ROUTING-TASK]].

> **Kebijakan Staging Transit**: Seluruh berkas luaran yang dihasilkan pada sesi kerja di mana pengguna **tidak menyebutkan folder tujuan spesifik** secara otomatis ditampung di `DELIVERABLES/TEMPORARY/`. Direktori temporary tersebut tidak dimasukkan ke dalam tabel inisiatif aktif di bawah ini karena berstatus transit hingga pengguna memberikan perintah pemindahan definitif.

## 1. Matriks Indeks Folder Deliverables Aktif

Tabel berikut menyajikan seluruh direktori inisiatif yang aktif di dalam folder `DELIVERABLES/`:

| No | Folder Deliverable | Domain Inisiatif & Latar Belakang | Stakeholder Utama | Agen Pelaksana | Rujukan Wiki Terkait |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `OBSERVASI-CALON-PEGAWAI/` | Evaluasi observasi sesi microteaching dan penguasaan teknis calon pegawai/trainer untuk seleksi dan perancangan induksi L&D. | Tim HR & L&D Management | ANALIS | [[RUBRIK-OBSERVASI-CALON-PEGAWAI]] |
| 2 | `DWP-KNOWLEDGE-BASE/` | Pengembangan basis pengetahuan terpusat, manual operasional, dan dokumentasi sistem organisasi DWP. | Manajemen Operasional DWP | KURATOR, ANALIS | [[DWP-KNOWLEDGE-BASE]], [[DWP-DOKUMEN-INDUK]] |
| 3 | `MCP-MERMAID/` | Eksplorasi rekayasa dan pengujian server Model Context Protocol (MCP) untuk visualisasi diagram Mermaid interaktif. | Tim Arsitektur & Rekayasa | PEREKAYASA, VISUALISATOR | [[ARSITEKTUR-SISTEM]] |
| 4 | `TATA-KELOLA-DASARIA/` | Tata kelola mutu kelembagaan Dasaria, perumusan standar operasional prosedur (SOP), dan kepatuhan dokumen formal. | Pimpinan Eksekutif Dasaria | ANALIS, PENYUSUN, AUDITOR | [[DWP-MANUAL-MUTU]], [[DWP-SOP]] |
| 5 | `TESIS-S2-MANAJEMEN/` | Naskah akademik, instrumen penelitian, telaah literatur, dan metodologi riset tesis Magister Manajemen (Customer Perceived Value). | Dewan Pembimbing & Peneliti | KURATOR, ANALIS | [[CUSTOMER-PERCEIVED-VALUE]], [[THEMATIC-ANALYSIS]] |
| 6 | `TATA-KELOLA-RETENSI-KOHORT/` | Pemodelan proses bisnis BPMN 2.0 untuk tata kelola monitoring, investigasi, dan tindak lanjut retensi kohort P1-P4. | Aul / Tim Retensi & BP (HRBP) | VISUALISATOR, AUDITOR | [[SOP-PEMODELAN-BPMN]] |
| 7 | `KATALIS/` | Platform portal terpadu instrumen sistematis, pemodelan proses bisnis BPMN 2.0, dan simulasi token dinamis 100% lokal offline. | Mualnudarza / Inisiator | ORKESTRATOR, PEREKAYASA, ANALIS | [[KERANGKA-SPESIFIKASI-AI-CODING]] |
| 8 | `MANAGERIAL-ECONOMICS/` | Analisis struktur pasar lanjutan, strategi oligopoli duopoli minimarket (Indomaret vs Alfamart), efisiensi skala-cakupan, dan panduan presentasi manajerial. | Tim Mahasiswa Magister Manajemen / Peneliti | ANALIS, PENYUSUN | [[ANALISIS-STRUKTUR-PASAR]] |
| 9 | `EVALUASI-KUALITAS-NICE/` | Penyelarasan evaluasi kualitas WO instalasi PSB sistem NICE (audit aktual 885 WO / 881 valid: 212 normal, 669 abnormal), 4 Klaster 24 Rule Penilaian, penundaan (On-Hold) Opsi 5, monitoring Superset, & matriks survei prioritas/target untuk keputusan rapat User & Direksi. | Pak Risa (Direktur BS), BA, Tim CUNI, Tim BI, Mas Hasan, Mas Wawan, BL, PCO | ANALIS, PENYUSUN, AUDITOR | [[DWP-SOP]] |
| 10 | `RANCANGAN-DARWANZA/` | Perancangan ekosistem web pribadi 1 domain terpadu multi-subdomain: Nareka (portofolio publik), Danara (keuangan privat), Katalis (tools), dan modul bisnis. | Mualnudarza / Inisiator | ORKESTRATOR, ANALIS, PEREKAYASA, PERANCANG | [[KERANGKA-SPESIFIKASI-AI-CODING]] |

## 2. Kamus Konteks Cepat Tiap Inisiatif

Bagian ini menyediakan ringkasan singkat konteks strategis untuk masing-masing inisiatif:

### 2.1 Inisiatif Observasi Calon Pegawai
- Jalur Penyimpanan: `DELIVERABLES/OBSERVASI-CALON-PEGAWAI/`
- Konteks Bisnis: Proses seleksi dan pemetaan kompetensi calon trainer atau instruktur teknis berdasarkan 18 indikator kinerja terstruktur.
- Karakteristik Berkas: Laporan evaluasi individual format Markdown (`OBSERVASI-[NAMA].md`) tanpa divider, memuat dekomposisi 4 dimensi dan rekomendasi pengembangan.
- Templat Terkait: `TEMPLATES/TEMPLATE-OBSERVASI-KANDIDAT.md`

### 2.2 Inisiatif Basis Pengetahuan DWP
- Jalur Penyimpanan: `DELIVERABLES/DWP-KNOWLEDGE-BASE/`
- Konteks Bisnis: Konsolidasi materi operasional, pedoman organisasi, dan handbook teknis ke dalam dokumen formal terstandarisasi.
- Karakteristik Berkas: Dokumen manual mutu, SOP formal, panduan teknis, dan berkas Markdown siap cetak/konversi.

### 2.3 Inisiatif Eksplorasi MCP Mermaid
- Jalur Penyimpanan: `DELIVERABLES/MCP-MERMAID/`
- Konteks Bisnis: Pengembangan dan uji integrasi kemampuan visualisasi diagram Mermaid berbasis protokol MCP pada antarmuka lokal dan web.
- Karakteristik Berkas: Skrip uji, dokumentasi integrasi API/MCP, serta berkas contoh diagram struktural.

### 2.4 Inisiatif Tata Kelola Dasaria
- Jalur Penyimpanan: `DELIVERABLES/TATA-KELOLA-DASARIA/`
- Konteks Bisnis: Standardisasi tata kelola operasional dan audit kepatuhan korporasi Dasaria.
- Karakteristik Berkas: Pedoman manual mutu versi resmi, naskah SOP terpadu, dan matriks wewenang RACI.

### 2.5 Inisiatif Tesis S2 Manajemen
- Jalur Penyimpanan: `DELIVERABLES/TESIS-S2-MANAJEMEN/`
- Konteks Bisnis: Penyusunan proposal dan naskah tesis riset magister mengenai perceived value, analisis perilaku konsumen, dan strategi bisnis.
- Karakteristik Berkas: Bab naskah akademik, proposal tesis, instrumen kuesioner, dan catatan sintesis telaah literatur.

### 2.6 Inisiatif Tata Kelola Retensi Kohort
- Jalur Penyimpanan: `DELIVERABLES/TATA-KELOLA-RETENSI-KOHORT/`
- Konteks Bisnis: Standardisasi alur kerja lintas fungsi (BP, Aul, BA, PCO, BI) dalam tata kelola kualitas retensi kohort P1-P4, audit visit isolir, penanganan anomali proses/perilaku, dan desain KPI AE.
- Karakteristik Berkas: Berkas model resmi BPMN 2.0 XML (`TATA-KELOLA-RETENSI-KOHORT.bpmn`) dengan diagram tata letak nol tabrakan (zero-collision) serta berkas ringkasan konteks eksekutif (`README.md`).

### 2.7 Inisiatif KATALIS
- Jalur Penyimpanan: `DELIVERABLES/KATALIS/`
- Konteks Bisnis: Platform portal terpadu instrumen sistematis, pemodelan proses bisnis OMG BPMN 2.0, simulasi token interaktif, dan penyimpanan 100% lokal offline di hosting statis GitHub Pages.
- Karakteristik Berkas: Spesifikasi sistem arsitektur kanonikal (`SPESIFIKASI-SISTEM-KATALIS.md`) dan ringkasan eksekutif (`README.md`) yang tersinkronisasi dengan berkas spesifikasi pada repositori kode eksternal KATALIS (di luar vault, hanya diakses apabila jalur disebutkan eksplisit oleh pengguna).
- Rujukan Konsep: [[KERANGKA-SPESIFIKASI-AI-CODING]], [[SOP-SPESIFIKASI-SISTEM]]

### 2.8 Inisiatif Managerial Economics
- Jalur Penyimpanan: `DELIVERABLES/MANAGERIAL-ECONOMICS/`
- Konteks Bisnis: Analisis struktur pasar lanjutan studi kasus persaingan duopoli ritel modern (Indomaret vs Alfamart) untuk mata kuliah Ekonomi Manajerial jenjang Magister Manajemen.
- Karakteristik Berkas: Dokumen analisis komprehensif (`ANALISIS-STRUKTUR-PASAR.md`), ringkasan materi format ADHD (slide 1-12 & 17-18), bedah mendalam teori dan empiris (slide 13-16), naskah *speaker notes* verbatim, skrip darurat saat *blank*, dan simulasi pertanyaan kritis dosen beserta berkas ringkasan eksekutif (`README.md`).
- Rujukan Konsep: [[ANALISIS-STRUKTUR-PASAR]]

### 2.9 Inisiatif Evaluasi Kualitas NICE
- Jalur Penyimpanan: `DELIVERABLES/EVALUASI-KUALITAS-NICE/`
- Konteks Bisnis: Evaluasi berbasis data aktual kualitas WO PSB pada sistem NICE (`885` WO tercatat; `881` tervalidasi penuh: `212` normal / `24,1%`, `669` abnormal / `75,9%`, `4` pending; `1.560` slot gagal di `24` rule pada `15` cabang dan `50` teknisi), pengelompokan ke **4 Klaster Opsi Solusi** (*Optik*, *Fisik/Kerapian ODP-Modem*, *Foto/Label*, *Splicing*), penundaan **Opsi 5 (Pemisahan Aset)** pada status *On-Hold* hingga verifikasi lapangan `-21.50 dBm` rampung, pemantauan rutin *Superset*, serta **matriks survei keputusan rapat** agar User dan Direksi menentukan prioritas dan target OKR resmi.
- Karakteristik Berkas: Notulensi rapat resmi (`MOM-EVALUASI-KUALITAS-NICE.md`), arsip Draf 1 (`BPD - OPTIMASI PSB CUNI.docx`), Draf 3 BPD format Markdown (`BPD-OPTIMASI-PSB-CUNI.md`), serta ringkasan inisiatif (`README.md`).
- Rujukan Konsep: [[DWP-SOP]]

### 2.10 Inisiatif Rancangan Darwanza
- Jalur Penyimpanan: `DELIVERABLES/RANCANGAN-DARWANZA/`
- Konteks Bisnis: Perancangan ekosistem web pribadi 1 domain (`darwanza.com`) berbasis subdomain modular yang menyatukan Nareka (portofolio publik), Danara (keuangan privat), Katalis (tools), dan bisnis dengan pemanfaatan dan modifikasi basis data Supabase eksisting KATALIS serta The 4 Files Framework.
- Karakteristik Berkas: Berkas The 4 Files Framework lengkap (`README.md`, `AGENTS.md`, `CLAUDE.md`, `DOCS/PRD.md`, `DOCS/DESIGN-SYSTEM.md`, `DOCS/ARCHITECTURE.md`, `DOCS/DATABASE-SCHEMA.md`) dan naskah kanonikal `SPESIFIKASI-ARSITEKTUR-DARWANZA.md`.
- Rujukan Konsep: [[KERANGKA-SPESIFIKASI-AI-CODING]]

## 3. Protokol Penambahan Inisiatif Baru

Ketika ada pekerjaan atau proyek yang benar-benar baru:
1. Jalankan evaluasi triase sesuai [[PROTOKOL-ROUTING-TASK]].
2. Buat folder baru di `DELIVERABLES/<NAMA-PROYEK>/` dengan nama kapital 1 hingga 4 kata.
3. Buat berkas `README.md` di dalam folder tersebut menggunakan format 4 bagian baku.
4. Tambahkan baris inisiatif baru ke dalam tabel matriks pada Bab 1 dokumen ini.
5. Kaitkan dokumen konsep atau rujukan teoritisnya di `SECOND-BRAIN/WIKI/`.
