---
name: "PRESENTATION-ANALYZER"
description: Membedah berkas presentasi (PowerPoint .pptx atau dokumen slide .pdf) menjadi buku naskah telaah mendalam format Markdown yang mengalir, komprehensif, bebas transkrip mentah, dilengkapi studi kasus industri nyata, kerangka kerja manajerial atau formula kuantitatif kontekstual (anti-rumus pseudo), diagram alur, simulasi tanya-jawab kritis (Q&A defense), dan tautan neuron Obsidian wikilinks.
---
# SKILL: PRESENTATION DEEP ANALYZER (PEMBEDAH PRESENTASI MENDALAM)

## 1. Tujuan & Filosofi Skill
Skill ini digunakan untuk mendekonstruksi dan menganalisis berkas presentasi visual (berformat `.pptx` maupun `.pdf` hasil ekspor slide) menjadi sebuah **Buku Naskah Telaah Mendalam (Comprehensive Companion Monograph)** dalam format Markdown (.md).

Slide presentasi bisnis maupun akademik pada umumnya hanya memuat butir-butir ringkas (*bullet points*). Skill ini bertugas membongkar seluruh logika tersembunyi, latar belakang teoretis, dampak operasional, dan rincian teknis di balik setiap slide, sehingga menghasilkan luaran yang berbobot intelektual tinggi, naratif, mengalir, dan siap dipelajari atau dipertahankan di hadapan dewan penguji maupun manajemen puncak.

---

## 2. Aturan Gaya Bahasa, Tautan, dan Pengayaan Materi

1. **Bahasa Formal yang Membumi**:
   - Naskah disusun dengan bahasa formal, berwibawa, profesional, namun tetap mudah dipahami tanpa kata-kata elitis yang berbelit-belit.
   - **Pantangan Istilah Tinggi**: Dilarang menggunakan istilah rumit/elitis. Lakukan penggantian kata berikut:
     - Ganti kata *"taksonomi"* menjadi *"pengelompokan"*, *"klasifikasi"*, atau *"kategori"*.
     - Ganti kata *"paradigma"* menjadi *"pola pikir"* atau *"pendekatan"*.
     - Ganti kata *"nomenklatur"* menjadi *"istilah baku"* atau *"penamaan"*.
     - Ganti kata *"dekomposisi"* menjadi *"pemecahan tahapan"* atau *"penguraian"*.
2. **Kebijakan Ketat Tautan Neuron (Strict Anti-Ghost Link Policy)**:
   - **HANYA Tautkan Simpul yang Nyata Ada di Second Brain**: Sintaks kurung siku ganda [[...]] **HANYA diizinkan** jika berkas catatannya BENAR-BENAR EKSIS di `_SYSTEM/CLAUDE-BRAIN/SECOND-BRAIN/` (`CONCEPTS/`, `DOMAINS/`, atau `ENTITIES/`), seperti [[MANUFAKTUR-DAN-MANAJEMEN-OPERASI]], [[BPMN-2.0]], [[7-QC-TOOLS]], [[MANAJEMEN-KUALITAS-OPERASIONAL]].
   - **Larangan Mutlak Tanda Petik (Zero-Quote Policy)**: DILARANG KERAS membungkus wikilink dengan tanda petik tunggal (`'`), tanda petik ganda (`"`), atau backtick (`` ` ``) baik di luar maupun di dalam kurung siku ganda. Tautan wajib murni: `[[NAMA-SIMPUL]]`.
   - **Prioritas Tautan di Batang Tubuh (Body Links Priority)**: Seluruh relasi pengetahuan dan keterkaitan dokumen wajib ditempatkan pada isi dokumen (body markdown), bukan semata-mata di dalam frontmatter YAML.
   - **DILARANG KERAS Membungkus Kata Umum atau Istilah Sembarangan**: Dilarang membungkus kata benda umum, istilah asing, nama buku/paper, nama pengarang/tokoh, nama stasiun kerja, judul slide, atau konsep yang belum memiliki berkas catatan Second Brain dengan kurung siku ganda [[...]]. Kata-kata tersebut wajib ditulis sebagai teks biasa, cetak miring (*italics*), atau cetak tebal (**bold**). Pelanggaran aturan ini menyebabkan ratusan simpul hantu (*unresolved broken links*) yang mengotori Graph View Obsidian.
   - **Daftar Isi Bersih Tanpa Anchor Rusak**: Daftar isi wajib berupa penomoran dan teks bersih profesional tanpa tautan anchor kurung siku ganda [[#...]].
   - **Diagram Mermaid Bersih**: DILARANG menyematkan kurung siku ganda [[...]] di dalam label kotak diagram Mermaid (`graph TD/LR`, dll.) untuk mencegah kegagalan render (*parse error*).
   - **Integritas Penulisan Rumus LaTeX**: Seluruh rumus matematika wajib ditulis menggunakan string mentah (*raw string* / escaped) agar tidak terkorupsi oleh karakter kontrol ASCII (`\frac`, `\approx`, `\alpha`, `\bar`, `\times`, `\rho`).
3. **Larangan Mutlak Emoticon / Emoji**:
   - Dilarang keras menggunakan emoticon atau karakter emoji apa pun di seluruh judul, sub-judul, teks, rumus, maupun tabel. Format tulisan wajib bersih dan profesional.
4. **Kebijakan Pengayaan Dua Jalur & Larangan Rumus Palsu (Dual-Track Enrichment & Anti-Pseudo-Formula Policy)**:
   - **Jalur Kualitatif / Manajerial / Konseptual (SIM, Business Intelligence, Strategi Organisasi, Etika, Arsitektur Sistem)**:
     - **DILARANG KERAS memaksakan rumus atau mengarang formula matematika semu** (contoh larangan: mengalikan kata sifat seperti $\text{Nilai} = \text{Akurasi} \times \text{Kecepatan}$, atau meminjam rumus fisika/teknik kuantum/robotika yang tidak relevan dengan esensi manajerial).
     - **Wajib gunakan Kerangka Kerja Konseptual (Conceptual Framework) atau Model Manajerial Baku**: Sajikan diagram alur Mermaid (`graph TD/LR`, tanpa kurung siku ganda), model proses baku (seperti Simon Decision Model, CRISP-DM, DAMA-DMBOK, Leavitt's Diamond, TAM, McKinsey 7S, NIST AI RMF), atau matriks evaluasi terstruktur (seperti Maturity Model level 1-5, RACI, Gap Analysis, Matriks Dampak vs Kompleksitas).
   - **Jalur Kuantitatif / Perhitungan / Riset Operasional (Ekonomi Manajerial, Manajemen Operasi, Keuangan, Optimasi)**:
     - Gunakan rumus matematika baku dari literatur ilmiah resmi (seperti EOQ, Hukum Little, Elastisitas Permintaan, Antrean M/M/1, Titik Impas/BEP, NPV, IRR). Dilarang mengarang rumus buatan sendiri.
     - Sajikan notasi LaTeX bersih (`$$...$$`), intuisi logika di balik formula, kamus variabel parameter, dan simulasi numerik operasional jika memperjelas materi.

---

## 3. Struktur Dokumen Luaran (Gaya Mengalir & Kaya Konteks)

Hindari pola checklist atau formulir kaku. Susun naskah seperti sebuah monograf buku telaah yang runtut dengan struktur organik berikut:

### Bagian Pembuka: Judul & Peta Konseptual Dokumen
- **Judul Utama & Rujukan Acuan**: Menampilkan topik presentasi dan rujukan pengarang/penyusun materi.
- **Daftar Isi & Struktur Pembahasan**: Membagi seluruh slide ke dalam bab fase logis.
- **Pengantar & Peta Konseptual Dokumen**: Menjelaskan arsitektur besar presentasi, benang merah antar-slide, tujuan strategis, dan bagaimana materi ini mengikat dari awal hingga akhir.

### Pengelompokan Bab Fase Tematik
Kelompokkan slide-slide yang berurutan ke dalam fase tematis yang koheren, contoh:
- *Bagian I: Fondasi Filosofis & Urgensi Strategis* (Slide pembuka, latar belakang masalah, landasan nilai)
- *Bagian II: Arsitektur Kerangka Kerja & Model Sistem* (Struktur pilar, alur proses hulu-hilir)
- *Bagian III: Instrumen Pengendalian Teknis & Analisis Operasional* (Metrik, framework evaluasi, kendali mutu, alat uji)
- *Bagian IV: Sintesis Kepemimpinan, Evaluasi & Rekomendasi* (Arah masa depan, mitigasi risiko, kesimpulan)

### Pembedahan Slide per Slide (Slide-by-Slide Anatomy)
Setiap slide dibahas secara tuntas, padat, dan mengalir tanpa menyalin ulang teks slide mentah:

1. **A. Pesan Inti Strategis (Core Strategic Takeaway)**:
   - 1-2 kalimat tegas berbobot yang merangkum esensi operasional dan pesan bisnis utama slide.
   - **DILARANG KERAS menyalin butir-butir teks (*bullet points*) mentah** dari slide atau mendeskripsikan elemen dekoratif visual (seperti warna kotak, letak ikon). Pembaca sudah memegang salinan slide.
2. **B. Dekonstruksi Logika Operasional**:
   - Membedah istilah teknis, dinamika sistem, dan logika tersembunyi (*unspoken mechanics*) di balik slide secara mendalam.
   - Menjelaskan konsekuensi manajerial, pertukaran dampak (*trade-offs*), dan mekanisme kerja proses.
3. **C. Landasan Teoretis & Pengayaan Relevan (Pilih Sesuai Karakteristik Materi)**:
   - Menghubungkan konsep slide ke literatur akademik, pemikir manajemen, dan standar industri global.
   - **Jika Materi Konseptual / Manajerial / Kualitatif (Anti-Rumus Palsu)**:
     - Terapkan Kerangka Kerja Konseptual, Model Proses Manajerial, atau Matriks Keputusan baku (contoh: Maturity Model, Diagram Mermaid, RACI, Gap Analysis, CRISP-DM, Leavitt Diamond). Dilarang membuat rumus semu.
   - **Jika Materi Kuantitatif / Hitungan Matematis**:
     - Tulis formula resmi dengan notasi LaTeX bersih (`$$...$$`), intuisi logika di balik rumus, serta kamus parameter variabel lengkap.
4. **D. Penerapan di Dunia Industri Nyata**:
   - Menghadirkan 1 studi kasus industri konkret (otomotif, perbankan/fintech, logistik, rumah sakit, ritel modern).
   - Menjelaskan konsekuensi nyata jika prinsip tersebut diabaikan di lantai operasi.
5. **E. Panduan Diskusi & Simulasi Pertanyaan Kritis (Q&A Defense)**:
   - 1 pertanyaan tajam dan menantang yang berpotensi diajukan oleh dosen penguji magister atau direksi.
   - 1 draf jawaban strategis yang berbasis bukti data, kerangka kerja manajerial (untuk topik kualitatif) atau formula kuantitatif (untuk topik hitungan), serta logika solusi operasional.

---

## 4. Prosedur Eksekusi Teknis

Saat pengguna meminta untuk membedah presentasi:

1. **Tahap Ekstraksi Berkas (Ingestion)**:
   - **Jika Format PPTX**:
     Gunakan skrip Python dengan pustaka `python-pptx` untuk membaca setiap slide secara berurutan. Ekstrak:
     - Judul slide (*slide title*)
     - Seluruh kotak teks dan paragraf (*shapes text*)
     - Tabel dan nilai di dalamnya
     - Catatan pembicara (*speaker notes / notes_slide*) karena sering memuat konteks paling berharga.
   - **Jika Format PDF**:
     Gunakan pustaka ekstraksi dokumen (`pdfplumber` atau `pypdf`) untuk mengekstrak teks halaman per halaman. Periksa tata letak visual untuk memetakan grafik atau bagan alur.
2. **Tahap Pencocokan Second Brain & Referensi Eksternal**:
   - Pindai kata kunci slide terhadap katalog `INDEX-MOC.md` di `_SYSTEM/CLAUDE-BRAIN/SECOND-BRAIN/`.
   - Tautkan simpul terkait HANYA jika berkasnya sudah eksis di Second Brain (misal: [[MANUFAKTUR-DAN-MANAJEMEN-OPERASI]], [[BPD]], [[TOPSIS]], [[BPMN-2.0]]).
   - Dilarang membuat wikilink untuk konsep/istilah yang belum ada filenya.
   - Lakukan penelusuran referensi ringkas untuk memastikan keakuratan kerangka kerja atau formula resmi.
3. **Tahap Penyusunan Naskah Markdown**:
   - Tulis naskah monograf pembahasan mendalam dengan gaya narasi mengalir, komprehensif, dan menyeluruh.
   - Terapkan kebijakan Dual-Track: sajikan framework/matriks untuk topik kualitatif, dan rumus resmi hanya untuk topik kuantitatif. Hindari pemaksaan rumus semu.
   - Pastikan simulasi Q&A defense tersedia untuk poin-poin kritis di setiap slide.
4. **Tahap Penyimpanan Berkas**:
   - Simpan berkas hasil bedah ke folder staging harian:
     `E:\WORKSPACE\GLOBAL-VAULT\DAILY-LOGS/YYYY-MM-DD/PEMBAHASAN-DETAIL-SLIDE-[NAMA-TOPIK].md`
   - Jika pengguna memberikan instruksi lokasi khusus (misal di folder proyek atau kuliah magister), simpan langsung ke path tujuan tersebut.
