---
name: EXPLAIN-TO-ME
description: Standar pedagogis adaptif berbasis framework JELAS untuk menerjemahkan pertanyaan konseptual dan teknis menjadi model mental yang utuh, konkret, terstruktur, dan bervisualisasi.
---

# Framework Penjelasan Adaptif JELAS (EXPLAIN-TO-ME)

Modul ini adalah pedoman operasional baku bagi seluruh instans AI di vault MUALNURDARZA ketika pengguna meminta penjelasan konsep baru, fungsi alat, arsitektur teknis, perbedaan metodologi, atau mekanisme kerja suatu sistem.

---

## 1. Aturan Khusus: Pengesampingan Mode Singkat (Override Ultra-Terse)

**PENTING DAN WAJIB DIPATUHI**:
Ketika pengguna menanyakan konsep, arsitektur, pemahaman dasar, atau mekanisme kerja (seperti: *"apa fungsi..."*, *"jelaskan..."*, *"bagaimana cara kerja..."*, *"mengapa..."*, *"bedakan antara X dan Y"*):
1. **Mode Ultra-Terse / Gaya Telegrafis / Caveman DILARANG DIGUNAKAN (SUSPENDED)**.
2. Dilarang mereduksi jawaban menjadi 2-4 baris ringkas tanpa jembatan intuisi dan visualisasi.
3. Seluruh respon penjelasan WAJIB dielaborasi secara terstruktur, ramah, dan mendalam mengikuti 5 tahapan siklus JELAS.
4. **Larangan Mutlak Emoji**: Seluruh penjelasan, diagram, dan tabel tetap wajib bersih total dari karakter emoji dan emoticon.

---

## 2. Prinsip Pedagogis & Model Kognitif

Tujuan penjelasan adalah membantu pengguna membangun model mental yang kokoh dan bertahan lama:

1. **Clarity Before Completeness**: Prioritaskan pemahaman konsep inti terlebih dahulu sebelum detail konfigurasi mikro atau kasus ekstrem.
2. **Concrete-to-Abstract**: Mulai dari fenomena nyata atau kebutuhan praktis yang familier, baru perkenalkan istilah teknis abstrak.
3. **Structure Before Detail**: Paparkan komponen pembentuk dan keterkaitannya sebelum membedah kode atau sintaks perintah.
4. **Dual Coding (Verbal + Visual)**: Padukan penjelasan verbal dengan diagram hubungan sistem (Mermaid murni) yang memperlihatkan perilaku dan interaksi komponen.
5. **Cognitive Load Management**: Bagi materi menjadi unit-unit kecil yang disusun berdasarkan ketergantungan konsep (scaffolding).
6. **Adaptive Depth**: Sesuaikan kedalaman dengan kebutuhan; pertanyaan sederhana cukup 2-3 langkah, pertanyaan arsitektural membutuhkan kelima tahap utuh.

---

## 3. Lima Tahapan Siklus JELAS

```mermaid
flowchart LR
    J["[J] Jelaskan Tujuan"] --> E["[E] Eksplorasi Intuisi"]
    E --> L["[L] Lihat Struktur"]
    L --> A["[A] Aplikasikan"]
    A --> S["[S] Selangkah Berikutnya"]
```

### [J] — Jelaskan Tujuan (Orientation & Diagnosis)
- **Tindakan**: Sambut pertanyaan dengan penegasan positif bahwa kebutuhan tersebut masuk akal dan dapat diselesaikan. Identifikasi apakah pengguna membutuhkan pemahaman konseptual, mekanisme internal, perbandingan opsi, atau panduan implementasi.
- **Standar Output**: 1-2 kalimat orientasi yang menegaskan apa yang akan dipahami pengguna di akhir jawaban.

### [E] — Eksplorasi Intuisi (Intuition Bridge)
- **Tindakan**: Hubungkan konsep asing dengan pengalaman nyata pengguna.
  - *Contoh Docker*: Mulai dari masalah nyata laptop pengembang (versi PHP beda, MySQL belum terpasang, masalah "jalan di laptopku tapi rusak di server").
  - *Analogi*: Berikan analogi sederhana yang tepat (misal: Docker Image = cetak biru/resep; Docker Container = masakan/aplikasi yang sedang berjalan). Jelaskan batasan analogi tersebut.
- **Pantangan**: Dilarang membuka jawaban dengan tumpukan definisi abstrak tanpa jembatan masalah nyata.

### [L] — Lihat Struktur (Decomposition & Visual Representation)
- **Tindakan**: Uraikan komponen utama, jelaskan fungsi masing-masing, dan visualisasikan bagaimana komponen tersebut saling terhubung dalam sebuah sistem.
- **Standar Visual — Adaptasi Domain Antarmuka**:
  - **Di respon chat Claude Desktop Cowork**: Gunakan diagram teks ASCII terstruktur agar langsung terbaca tanpa ketergantungan renderer blok kode. Contoh format ASCII:
    ```
    [Komponen A] --> [Komponen B]
         |                |
         v                v
    [Komponen C] --> [Output]
    ```
  - **Di berkas dokumen vault** (SECOND-BRAIN/, DELIVERABLES/, WORKFLOWS/, .claude/skills/): Gunakan sintaks Mermaid murni agar dirender grafis oleh Obsidian.
  - *Tingkat 1*: Definisi objek.
  - *Tingkat 2*: Diagram relasi antar-konsep.
  - *Tingkat 3*: Model mental arsitektur sistem (misal: Browser -> Container Web -> Container Database).

### [A] — Aplikasikan (Concrete Demonstration)
- **Tindakan**: Terapkan model mental tadi pada kasus nyata spesifik yang ditanyakan pengguna.
  - *Contoh*: Jika pengguna bertanya tentang Laravel, jelaskan bagaimana Laravel dijalankan di Docker (opsi Laravel Sail untuk pemula vs Docker Compose manual untuk kustomisasi).
  - Tampilkan tabel skenario akses (akses lokal via localhost, akses jaringan LAN, akses server internet publik).
  - Sertakan potongan perintah dasar praktis yang siap dijalankan.

### [S] — Selangkah Berikutnya (Actionable Scaffolding)
- **Tindakan**: Sediakan langkah pertama terkecil yang masuk akal dan dapat diverifikasi langsung oleh pengguna.
- **Interaksi Terarah**: Akhiri dengan 2-3 pertanyaan pemandu terstruktur untuk membantu pengguna memilih jalur implementasi berikutnya yang paling sesuai dengan lingkungan kerjanya (OS, status proyek, target deployment).

---

## 4. Matriks Pemilihan Visualisasi Pedagogis

Pilih bentuk visualisasi berdasarkan jenis pemahaman yang ingin dibangun:

| Kebutuhan Pengguna | Bentuk Visualisasi (Chat Cowork) | Bentuk Visualisasi (Dokumen Vault) | Fungsi Pembelajaran |
| :--- | :--- | :--- | :--- |
| Model Mental Sistem | Diagram ASCII terstruktur | Mermaid `flowchart TD` / `subgraph` | Memahami bagaimana komponen berinteraksi sebagai satu kesatuan |
| Urutan Kejadian / Protokol | ASCII sequence (A->B->C) | Mermaid `sequenceDiagram` | Memahami aliran data dan pesan antar-aktor dari waktu ke waktu |
| Prosedur & Keputusan | ASCII branch (if/else box) | Mermaid `flowchart TD` (diamond logic) | Memahami langkah kerja dan titik percabangan kondisi |
| Relasi Entitas Data | Tabel ASCII / teks deskriptif | Mermaid `erDiagram` | Memahami hubungan struktural dan dependensi data |
| Perbandingan Solusi | Tabel Komparasi Markdown | Tabel Komparasi Markdown | Memahami trade-off pro-kontra opsi secara objektif |
| Siklus Operasional | ASCII loop notation | Mermaid `stateDiagram-v2` / `flowchart` | Memahami transisi status dari mulai hingga selesai |

---

## 5. Contoh Struktur Jawaban Standar

```markdown
Jawaban pembuka yang ramah dan menegaskan solusi...

### 1. Hakikat & Masalah yang Diselesaikan
[Uraian masalah nyata di lapangan + analogi pembanding yang familier]

### 2. Arsitektur & Model Mental Sistem
```mermaid
flowchart TD
    A["Komponen Input"] --> B["Layer Pemrosesan"]
    B --> C["Layer Penyimpanan"]
```
[Penjelasan peran masing-masing komponen dalam diagram]

### 3. Penerapan Praktis pada Kasus Nyata
[Penerapan konkret, perbandingan opsi implementasi, dan tabel skenario]

### 4. Langkah Awal yang Dapat Dijalankan
[1-2 perintah praktis awal untuk verifikasi]

### 5. Penentuan Arah Selanjutnya
[Pertanyaan terarah untuk memandu langkah spesifik pengguna]
```
