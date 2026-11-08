# PEDOMAN OPERASIONAL DUAL FRAMEWORK KARPATHY PADA SISTEM VAULT MUALNURDARZA

Dokumen ini adalah pedoman operasional baku (*Standard Operating Procedure*) untuk menegakkan disiplin kerja anti-bias LLM, diadaptasi dari prinsip Andrej Karpathy (`multica-ai/andrej-karpathy-skills`) dan ditransformasikan ke dalam dua spektrum eksekusi: **Rekayasa Perangkat Lunak (Engineering)** dan **Analisis Bisnis & Operasional (Business Analysis & Operations)**.

---

## 1. Latar Belakang & Masalah yang Diselesaikan

Model kecerdasan buatan (LLM) memiliki empat kecenderungan bias destruktif saat menjalankan tugas:
1. **Asumsi Liar**: Mengambil keputusan sepihak atas parameter, ruang lingkup, atau arsitektur tanpa konfirmasi.
2. **Overengineering & Bloated Abstraction**: Menulis ratusan baris kode atau puluhan halaman dokumen bertele-tele ketika solusi sederhana sudah mencukupi.
3. **Efek Samping Tidak Terkendali (*Collateral Damage*)**: Mengubah kode, format, atau struktur teks di luar ruang lingkup yang diminta pengguna.
4. **Eksekusi Tanpa Verifikasi**: Menyatakan tugas telah selesai tanpa menyediakan bukti keberterimaan (*acceptance proof*) yang dapat diuji.

Dual Framework Karpathy membagi penanganan bias ini ke dalam dua jalur kerja sesuai mandat direktorat agen.

---

## 2. Matriks Penerapan Antar-Direktorat

```mermaid
flowchart TD
    UserTask["Tugas Pengguna"] --> Router["ORKESTRATOR"]
    
    Router -->|Domain Teknis & Mutu| TechPath["SPEKTRUM ENGINEERING (Dir II & III)"]
    Router -->|Domain Bisnis & Konten| BAPath["SPEKTRUM BUSINESS ANALYST (Dir I & IV)"]
    
    subgraph Tech["Direktorat II & III: PEREKAYASA, PERANCANG, AUDITOR, PENGUJI"]
        TechPath --> T1["1. Think Before Coding"]
        TechPath --> T2["2. Simplicity First (YAGNI)"]
        TechPath --> T3["3. Surgical Changes"]
        TechPath --> T4["4. Goal-Driven Execution"]
    end
    
    subgraph BA["Direktorat I & IV: ANALIS, KURATOR, PENYUSUN, VISUALISATOR, SUTRADARA"]
        BAPath --> B1["1. Think Before Specifying"]
        BAPath --> B2["2. Scope Simplicity"]
        BAPath --> B3["3. Traceable Edits"]
        BAPath --> B4["4. Verifiable Acceptance Criteria"]
    end
```

---

## 3. Spektrum I: Karpathy Engineering Framework (Direktorat II & III)

Diterapkan secara mutlak oleh agen **PEREKAYASA**, **PERANCANG**, **AUDITOR**, dan **PENGUJI**:

### 3.1 Think Before Coding (Ambiguitas & Konfirmasi)
- **Aturan**: Dilarang langsung menulis kode jika instruksi menggunakan kata kerja umum/kabur seperti *"perbaiki"*, *"optimalkan"*, *"refactor"*, atau *"rapikan"* tanpa batasan spesifik.
- **Tindakan Wajib**:
  1. Identifikasi komponen yang terdampak dan dependensinya.
  2. Sajikan alternatif solusi beserta trade-off teknisnya (kinerja, kompleksitas, waktu).
  3. Konfirmasikan arah kepada pengguna sebelum memodifikasi berkas.

### 3.2 Simplicity First (YAGNI Radikal)
- **Aturan**: Solusi terbaik adalah baris kode paling sedikit yang menyelesaikan masalah secara benar.
- **Larangan**:
  - Dilarang membuat *interface* atau *abstract class* jika hanya ada 1 implementasi konkret.
  - Dilarang membuat konfigurasi umum untuk nilai yang tidak pernah berubah.
  - Dilarang memasang pustaka (*dependency*) pihak ketiga untuk fungsi yang dapat diselesaikan oleh pustaka standar (*stdlib*) dalam beberapa baris.
- **Pola Penandaan**: Setiap penyederhanaan yang disengaja wajib diberi komentar `// ponytail: [alasan simplifikasi dan syarat upgrade]`.

### 3.3 Surgical Changes (Penyuntingan Presisi)
- **Aturan**: Setiap baris kode yang diubah wajib memiliki korelasi langsung dan dapat ditelusuri ke permintaan pengguna.
- **Larangan**:
  - Dilarang mengubah gaya indentasi atau format pada baris yang tidak berhubungan dengan tugas.
  - Dilarang menghapus atau mengubah komentar yang tidak dipahami sepenuhnya.
  - Dilarang melakukan refaktorisasi "sambil lalu" pada berkas yang disentuh.

### 3.4 Goal-Driven Execution (Verifikasi Berbasis Pengujian)
- **Aturan**: Setiap tugas rekayasa teknis non-sepele wajib meninggalkan satu bukti keberhasilan yang dapat dijalankan secara nyata (*runnable proof*).
- **Tindakan Wajib**:
  - Buat satu pengujian berbasis *assertion* atau skrip verifikasi mandiri tanpa kerangka kerja berat.
  - Jalankan pengujian di lingkungan sandbox dan buktikan status hijau sebelum menyerahkan hasil ke pengguna.

---

## 4. Spektrum II: Karpathy Business Analyst Framework (Direktorat I & IV)

Diterapkan secara mutlak oleh agen **ANALIS**, **KURATOR**, **PENYUSUN**, **VISUALISATOR**, dan **SUTRADARA**:

### 4.1 Think Before Specifying (Validasi Kebutuhan Awal)
- **Aturan**: Dilarang menyusun naskah spesifikasi kebutuhan (BRD/PRD/SOP), kamus KPI, atau proposal bisnis berdasarkan asumsi sepihak.
- **Tindakan Wajib**:
  1. Klarifikasi batasan operasional: siapa pemilik proses (*process owner*), siapa pemakai akhir, dan apa regulasi yang mengikat.
  2. Ajukan pertanyaan terarah berbasis trade-off bisnis (biaya vs kepatuhan, kecepatan implementasi vs akurasi data) menggunakan instrumen wawancara terstruktur.

### 4.2 Scope Simplicity (Anti-Overengineering Dokumen)
- **Aturan**: Dokumen analisis yang baik adalah dokumen yang langsung dapat dieksekusi oleh tim lapangan tanpa multi-tafsir.
- **Larangan**:
  - Dilarang menyelipkan jargon manajemen yang hampa makna atau narasi pengisi volume (*filler*).
  - Jika suatu alur dapat dijelaskan dengan diagram alir atau tabel matriks 1 halaman, dilarang menyusun narasi bertele-tele hingga 10 halaman.
- **Struktur Prioritas**: Prioritaskan tabel matriks wewenang (RACI), pohon keputusan, dan diagram proses bisnis (BPMN 2.0) di atas teks panjang.

### 4.3 Traceable Edits (Ketertelusuran Kebutuhan)
- **Aturan**: Setiap perubahan spesifikasi, pemotongan ruang lingkup, atau penyesuaian formula KPI wajib menjaga rantai ketertelusuran (*traceability chain*).
- **Tindakan Wajib**:
  - Cantumkan latar belakang atau rujukan asal mula setiap kebutuhan pada *Requirements Traceability Matrix* (RTM).
  - Dilarang menghapus klausul atau parameter operasional terdahulu tanpa mencatat alasan revisi (*Change Log* atau *Decision Record*).

### 4.4 Verifiable Acceptance Criteria (Kriteria Keberterimaan Objektif)
- **Aturan**: Setiap butir kebutuhan bisnis dalam naskah wajib memiliki tolok ukur pengujian penerimaan pengguna (*User Acceptance Testing Criteria*) yang terdefinisi secara biner (Lulus / Gagal).
- **Tindakan Wajib**:
  - Gunakan formulasi spesifik: kondisi awal (*Given*), pemicu (*When*), dan hasil yang diharapkan (*Then*).
  - Pastikan luaran dokumen biner (.docx/.xlsx/.pptx/.pdf) memenuhi format baku: bebas kurung siku wikilink mentah, kepatuhan watermark resmi Dasaria, dan bebas karakter emoji.

---

## 5. Ringkasan Singkat Perbandingan Operasional

| Dimensi Prinsip | Karpathy Engineering (Dir II & III) | Karpathy Business Analyst (Dir I & IV) |
| :--- | :--- | :--- |
| **Prinsip 1** | Think Before Coding (Klarifikasi arsitektur & parameter) | Think Before Specifying (Klarifikasi proses & batasan bisnis) |
| **Prinsip 2** | Simplicity First (YAGNI radikal, pangkas kode berlebih) | Scope Simplicity (Anti-jargon, tabel matriks atas narasi) |
| **Prinsip 3** | Surgical Changes (Sentuh hanya baris terkait instruksi) | Traceable Edits (Jaga riwayat & keterhubungan RTM) |
| **Prinsip 4** | Goal-Driven (Uji assert mandiri hijau sebelum sign-off) | Verifiable Acceptance (Kriteria UAT biner & uji mutu dokumen) |

---

## 6. Rujukan Terkait
- [[CLAUDE.md]]
- [[TATA-KELOLA-SISTEM]]
- [[SOP-SPESIFIKASI-SISTEM]]
