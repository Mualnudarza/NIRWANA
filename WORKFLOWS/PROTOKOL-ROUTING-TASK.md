# PROTOKOL ROUTING TASK DAN PENENTUAN DELIVERABLES

Dokumen ini merupakan prosedur operasional standar bagi pengguna dan agen ORKESTRATOR dalam menentukan klasifikasi penugasan, pemetaan direktori luaran (*deliverables*), serta langkah triase saat menerima pekerjaan baru dalam ekosistem MUALNURDARZA.

Tujuan utama protokol ini adalah mengeliminasi kebingungan lokasi penyimpanan, menjaga agar akar direktori vault tetap steril, dan memastikan setiap artefak pekerjaan memiliki konteks bisnis yang tertelusur secara instan.

Rujukan katalog induk deliverable: [[DIREKTORI-DELIVERABLES]].

## 1. Taksonomi Empat Jalur Penugasan

Setiap pekerjaan yang masuk ke dalam sistem diklasifikasikan ke dalam salah satu dari empat jalur utama:

### 1.1 Jalur 0: Staging Sementara (Default Tanpa Folder Spesifik)
Jalur ini berlaku jika pekerjaan menghasilkan dokumen resmi, laporan, slide, analisis, model BPMN, spreadsheet, atau artefak terbitan untuk pemangku kepentingan luar, namun pengguna **TIDAK menyebutkan subfolder tujuan spesifik** saat memberikan instruksi kerja.
Aturan pelaksanaan:
1. Simpan seluruh berkas hasil kerja langsung ke wadah penampungan sementara: `DELIVERABLES/TEMPORARY/<NAMA-BERKAS>`.
2. Dilarang keras membuat subfolder baru di dalam `DELIVERABLES/` secara sepihak atau spekulatif tanpa instruksi eksplisit pengguna.
3. Berkas di `DELIVERABLES/TEMPORARY/` **tidak memerlukan** pembuatan `README.md` proyek baru dan **dilarang didaftarkan** ke katalog induk [[DIREKTORI-DELIVERABLES]].
4. Berkas tetap berada di `DELIVERABLES/TEMPORARY/` hingga pengguna memberikan perintah pemindahan eksplisit ke folder tujuan permanen.

### 1.2 Jalur 1: Deliverable Inisiatif Baru (Atas Instruksi Eksplisit Pengguna)
Jalur ini berlaku jika pengguna secara eksplisit memerintahkan pembuatan inisiatif atau subfolder baru di `DELIVERABLES/` (misalnya: *"Buatkan folder baru PROYEK-X dan pindahkan ke sana"* atau *"Inisiasi proyek baru PROYEK-X di deliverables"*).
Aturan pelaksanaan:
1. Agen membuat subfolder baru di dalam `DELIVERABLES/` dengan nama huruf kapital (UPPERCASE), 1 hingga 4 kata dipisahkan tanda hubung tunggal (`-`), contoh: `DELIVERABLES/OBSERVASI-CALON-PEGAWAI/`.
2. Wajib membuat berkas `README.md` di dalam folder baru tersebut menggunakan struktur baku 4 bagian sebagai ringkasan konteks.
3. Wajib mendaftarkan inisiatif baru ke dalam katalog induk di [[DIREKTORI-DELIVERABLES]].

### 1.3 Jalur 2: Deliverable Inisiatif Aktif (Folder Disebutkan Eksplisit atau Promosi)
Jalur ini berlaku jika pekerjaan sejak awal ditugaskan ke folder tertentu yang sudah terdaftar di `DELIVERABLES/` (contoh: *"Simpan di DWP-KNOWLEDGE-BASE"*) atau ketika pengguna memerintahkan pemindahan berkas dari `DELIVERABLES/TEMPORARY/` ke folder inisiatif yang sudah ada.
Aturan pelaksanaan:
1. Simpan atau pindahkan berkas hasil kerja langsung ke dalam subfolder yang sesuai di `DELIVERABLES/<NAMA-PROYEK>/`.
2. Perbarui tabel inventaris berkas pada berkas `README.md` di dalam folder target tersebut.
3. Pastikan penamaan berkas mematuhi format kapital 1 hingga 4 kata.

### 1.4 Jalur 3: Pengetahuan Internal & Tata Kelola Vault
Jalur ini berlaku jika pekerjaan tidak menghasilkan dokumen terbitan untuk pihak luar, melainkan berupa kristalisasi ide, sintesis riset, template kerja, pedoman tata kelola, atau catatan konsep.
Aturan pelaksanaan:
1. Dilarang keras membuat folder baru di `DELIVERABLES/`.
2. Arahkan luaran ke repositori internal yang relevan:
   - Draf mentah dan tangkapan ide cepat: `SECOND-BRAIN/INBOX/`
   - Catatan konsep permanen dan sintesis literatur: `SECOND-BRAIN/WIKI/`
   - Berkas template yang dapat digunakan berulang: `TEMPLATES/`
   - Standar operasional prosedur internal vault: `WORKFLOWS/`
   - Spesifikasi target arsitektur dan ADR: `ARCHITECTURE/`

## 2. Pohon Keputusan Triase Penugasan

Gunakan alur keputusan berikut saat menganalisis permintaan kerja baru:

```mermaid
flowchart TD
    Start["Instruksi Kerja Diterima"] --> Q1{"Apakah menghasilkan artefak resmi terbitan untuk stakeholder?"}
    
    Q1 -->|"Ya (Dokumen / Laporan / Desain)"| Q_Target{"Apakah pengguna menyebutkan folder spesifik di DELIVERABLES/?"}
    
    Q_Target -->|"Tidak Disebutkan (Default)"| J0["Jalur 0: Staging Sementara"]
    J0 --> ActionJ0["Simpan di DELIVERABLES/TEMPORARY/<br/>Catat di Manifes Staging<br/>Tunggu Perintah Promosi Pengguna"]
    
    Q_Target -->|"Ya (Disebutkan)"| Q2{"Apakah inisiatif proyek sudah ada di DELIVERABLES/?"}
    
    Q2 -->|"Ya (Proyek Eksis)"| J2["Jalur 2: Deliverable Inisiatif Aktif"]
    J2 --> ActionJ2["Simpan di DELIVERABLES/<NAMA-PROYEK>/<br/>Perbarui README.md folder"]
    
    Q2 -->|"Tidak (Perintah Buat Baru)"| J1["Jalur 1: Deliverable Inisiatif Baru"]
    J1 --> ActionJ1["Buat folder DELIVERABLES/<NAMA-PROYEK>/<br/>Buat README.md 4 bagian<br/>Daftarkan ke DIREKTORI-DELIVERABLES"]
    
    Q1 -->|"Tidak (Pengetahuan / Internal)"| Q3{"Jenis artefak internal apa yang dihasilkan?"}
    
    Q3 -->|"Template Reusable"| T1["Simpan di TEMPLATES/"]
    Q3 -->|"Konsep / Riset / Kamus"| T2["Simpan di SECOND-BRAIN/WIKI/"]
    Q3 -->|"Draf Kasar / Ide Mentah"| T3["Simpan di SECOND-BRAIN/INBOX/"]
    Q3 -->|"SOP / Alur Tata Kelola"| T4["Simpan di WORKFLOWS/"]
    Q3 -->|"Arsitektur / ADR"| T5["Simpan di ARCHITECTURE/"]
```

## 3. Standar Struktur README di Folder Deliverables

Setiap subfolder di `DELIVERABLES/` wajib memiliki berkas `README.md` yang disusun tanpa divider pemisah (`---`) dengan struktur 4 bagian berikut:

```markdown
# [NAMA INISIATIF / PROYEK]

Dokumen ini memuat ringkasan konteks, kepemilikan inisiatif, dan peta berkas resmi yang dihasilkan dalam lingkup proyek ini.

## 1. Latar Belakang dan Tujuan Inisiatif
[Uraian singkat 1-2 paragraf mengenai latar belakang bisnis, masalah yang diselesaikan, dan sasaran strategis dari proyek ini.]

## 2. Pemilik Proses dan Pemangku Kepentingan
- Pemilik Inisiatif: [Nama / Unit Kerja / Peran]
- Target Audiens / Pengguna: [Pihak yang menerima manfaat atau membaca artefak]
- Agen Pelaksana: [Agen MUALNURDARZA yang bertugas, misal: ANALIS / PENYUSUN]

## 3. Inventaris Berkas Deliverable
| No | Nama Berkas | Format | Deskripsi & Kegunaan | Status |
| :-: | :--- | :---: | :--- | :---: |
| 1 | [NAMA-BERKAS.ext] | [MD/DOCX/PDF] | [Deskripsi fungsi dokumen] | [Aktif / Selesai] |

## 4. Rujukan Konsep dan Wiki Terkait
- Dokumen Konsep: [NAMA-CATATAN-WIKI]
- Standar Prosedur: [NAMA-SOP-WORKFLOW]
```

## 4. Protokol Promosi dan Pemindahan Berkas Staging

Ketika pengguna memberikan instruksi pemindahan atas berkas yang berada di `DELIVERABLES/TEMPORARY/`, agen wajib mengeksekusi salah satu dari tiga prosedur baku berikut:

### 4.1 Skenario A: Promosi ke Folder Inisiatif yang Sudah Ada
*Pola Instruksi*: *"Pindahkan [berkas] ke folder [NAMA-FOLDER-EKSIS]"* atau *"Masukkan hasil tadi ke DWP-KNOWLEDGE-BASE"*.
Prosedur pelaksanaan:
1. Pindahkan fisik berkas dari `DELIVERABLES/TEMPORARY/<NAMA-BERKAS>` ke `DELIVERABLES/<NAMA-FOLDER-EKSIS>/<NAMA-BERKAS>`.
2. Buka dan perbarui tabel inventaris berkas (Bagian 3) pada berkas `DELIVERABLES/<NAMA-FOLDER-EKSIS>/README.md`.
3. Bersihkan baris entri berkas tersebut dari tabel inventaris di `DELIVERABLES/TEMPORARY/README.md`.
4. Laporkan pemindahan yang berhasil beserta lokasi berkas terbarunya.

### 4.2 Skenario B: Promosi ke Inisiatif Baru
*Pola Instruksi*: *"Buatkan folder baru [NAMA-PROYEK-BARU] dan pindahkan ke sana"* atau *"Jadikan ini inisiatif baru bernama RETENSI-PELANGGAN"*.
Prosedur pelaksanaan:
1. Buat direktori baru: `DELIVERABLES/<NAMA-PROYEK-BARU>/` (huruf kapital, 1-4 kata dipisahkan strip).
2. Pindahkan fisik berkas dari `DELIVERABLES/TEMPORARY/<NAMA-BERKAS>` ke folder baru tersebut.
3. Buat berkas `DELIVERABLES/<NAMA-PROYEK-BARU>/README.md` menggunakan struktur baku 4 bagian.
4. Daftarkan inisiatif baru tersebut ke dalam tabel indeks utama pada [[DIREKTORI-DELIVERABLES]].
5. Bersihkan baris entri berkas tersebut dari tabel inventaris di `DELIVERABLES/TEMPORARY/README.md`.

### 4.3 Skenario C: Pembatalan dan Pembersihan Draf Staging
*Pola Instruksi*: *"Draf tadi tidak jadi dipakai, hapus saja"* atau *"Batalkan hasil sementara"*.
Prosedur pelaksanaan:
1. Hapus berkas fisik bersangkutan dari `DELIVERABLES/TEMPORARY/`.
2. Hapus baris entri berkas tersebut dari `DELIVERABLES/TEMPORARY/README.md`.
3. Struktur folder deliverables permanen tetap 100% bersih tanpa residu draf yang dibatalkan.

## 5. Peran dan Otomasi Agen ORKESTRATOR

Saat menerima instruksi dari pengguna:
1. **Penegakan Default Staging**: Jika instruksi kerja menghasilkan artefak resmi tetapi pengguna **tidak menyebutkan folder tujuan spesifik**, ORKESTRATOR wajib mengarahkan agen pelaksana untuk menyimpan hasil kerja ke `DELIVERABLES/TEMPORARY/`.
2. **Larangan Spekulasi Folder**: ORKESTRATOR dan seluruh agen fungsional **DILARANG KERAS** membuat subfolder baru di dalam `DELIVERABLES/` secara sepihak atau spekulatif tanpa instruksi eksplisit pengguna.
3. **Pemeriksaan Direktori Eksis**: Jika pengguna menyebutkan konteks folder, ORKESTRATOR wajib mengecek [[DIREKTORI-DELIVERABLES]] sebelum memutuskan lokasi penyimpanan berkas.
4. **Pencegahan Berkas Liar**: Agen dilarang keras meninggalkan berkas luaran berserakan di akar direktori `MUALNURDARZA/` atau menumpuk di akar `DELIVERABLES/`. Seluruh luaran wajib berada di `DELIVERABLES/<NAMA-PROYEK>/` atau `DELIVERABLES/TEMPORARY/`.

## 6. Model Keputusan Pemilihan Agen Berbasis TypeSafe

Dalam menentukan agen yang ditugaskan, ORKESTRATOR mengadopsi kerangka kerja TypeSafe System One Decision Model: **"Judgments as Inputs, Decisions in Truth Table"**. Logika ini memastikan pendelegasian tugas dilakukan secara objektif, bebas bias spekulatif, dan transparan.

### 6.1 Dekonstruksi State Masukan
Setiap instruksi pengguna dipetakan ke dalam variabel penilaian terkalibrasi:

1. `primary_intent` (Choice): Domain utama permintaan:
   - `eksplorasi_konsep`: Pertanyaan teori, metodologi, atau penjelasan (rute Framework JELAS).
   - `spesifikasi_bisnis`: BRD, FRD, RACI, kamus KPI, atau rekayasa kebutuhan.
   - `rekayasa_software`: Kode aplikasi, skrip, skema database, atau Docker container.
   - `desain_antarmuka`: Desain UI/UX, wireframe, design system, atau audit aksesibilitas.
   - `audit_kepatuhan`: Audit format dokumen, watermark, atau uji penetrasi keamanan siber.
   - `dokumen_formal`: Dokumen resmi Word Dasaria (.docx), spreadsheet (.xlsx), atau PDF.
   - `visual_slide`: Slide presentasi (PPTX/HTML), proses bisnis BPMN, atau diagram arsitektur.
   - `animasi_video`: Lini produksi animasi 2D ReelMimic.
   - `tata_kelola_vault`: Pembersihan wiki, sinkronisasi task, atau restrukturisasi folder.
2. `is_underspecified` (Noul 0.0 - 1.0): Probabilitas apakah instruksi masih abstrak, luas, atau ambigu. Jika > 0.6, wajib memicu sesi wawancara `GRILL-ME` terlebih dahulu.
3. `needs_historical_rag` (Noul 0.0 - 1.0): Probabilitas apakah tugas memerlukan pembacaan catatan masa lalu atau repositori SECOND-BRAIN. Jika > 0.5, wajib melibatkan `KURATOR` di tahap awal.
4. `risk_level` (Score 1 - 3): Tingkat risiko luaran (1: draf internal, 2: dokumen kerja tim, 3: publikasi formal pemangku kepentingan). Risiko tingkat 2 dan 3 mewajibkan verifikasi gerbang kendali mutu oleh Direktorat III (`AUDITOR` / `PENGUJI`).

### 6.2 Tabel Kebenaran (Truth Table) Pendelegasian

```mermaid
flowchart TD
    State["Instruksi Pengguna (State Input)"] --> Eval{"Evaluasi Variabel TypeSafe"}
    
    Eval -->|"is_underspecified > 0.6"| Grill["ANALIS (Skill GRILL-ME)<br/>Wawancara Penajaman"]
    Grill --> Specs["Spesifikasi Matang"]
    
    Eval -->|"needs_historical_rag > 0.5"| Rag["KURATOR (Skill RAG / Wiki)<br/>Ekstraksi Konteks Vault"]
    Rag --> Exec
    
    Eval -->|"Intent Jelas"| Exec{"Pemetaan Domain Utama"}
    Specs --> Exec
    
    Exec -->|"spesifikasi_bisnis"| D1A["ANALIS (Direktorat I)"]
    Exec -->|"rekayasa_software"| D2A["PEREKAYASA (Direktorat II)"]
    Exec -->|"desain_antarmuka"| D2B["PERANCANG (Direktorat II)"]
    Exec -->|"dokumen_formal"| D4A["PENYUSUN (Direktorat IV)"]
    Exec -->|"visual_slide"| D4B["VISUALISATOR (Direktorat IV)"]
    Exec -->|"animasi_video"| D4C["SUTRADARA (Direktorat IV)"]
    Exec -->|"eksplorasi_konsep"| D0["ORKESTRATOR (Framework JELAS)"]
    
    D1A & D2A & D2B & D4A & D4B & D4C --> QGate{"risk_level >= 2?"}
    QGate -->|"Ya"| D3["AUDITOR / PENGUJI (Direktorat III)<br/>Gerbang Kendali Mutu"]
    QGate -->|"Tidak (Draf/Level 1)"| Release["Rilis ke Pengguna"]
    D3 -->|"Lolos Verifikasi"| Release
```

Rujukan operasional: modul skill `.claude/skills/TASK-ROUTER/SKILL.md` dan skill kanonikal `typesafe-ai` (tidak ditautkan sebagai wikilink sesuai [[ATURAN-WIKILINKS]] pasal 1.3).

