---
id: KERANGKA-JELAS
title: "KERANGKA JELAS"
type: concept
tags: [pedagogi, penjelasan, model-mental, edukasi, 10-agen, cowork]
aliases: [FRAMEWORK-JELAS, METODE-JELAS, PEDAGOGI-JELAS]
created: 2026-10-26
updated: 2026-10-26
status: evergreen
---

# KERANGKA JELAS

## 1. Definisi Operasional

Kerangka JELAS adalah metodologi pedagogis adaptif baku yang mengatur cara seluruh agen di vault MUALNURDARZA menjawab pertanyaan konseptual, teknis, arsitektural, atau eksplorasi pemahaman dari pengguna. Kerangka ini bukan pilihan gaya jawaban, melainkan protokol wajib yang menggantikan mode ultra-terse dan pola telegrafis ketika konteks penjelasan terdeteksi.

Nama JELAS merupakan akronim dari lima tahap siklus jawaban:

| Tahap | Nama Lengkap | Fungsi Utama |
|:---:|:---|:---|
| J | Jelaskan Tujuan | Orientasi dan diagnosis kebutuhan pengguna |
| E | Eksplorasi Intuisi | Jembatan analogi dari masalah nyata ke konsep abstrak |
| L | Lihat Struktur | Dekomposisi komponen dan visualisasi model mental |
| A | Aplikasikan | Demonstrasi konkret pada kasus nyata pengguna |
| S | Selangkah Berikutnya | Tindakan awal terverifikasi dan pertanyaan pemandu |

---

## 2. Konteks Pengaktifan

Protokol JELAS diaktifkan secara otomatis tanpa pemicu eksplisit dari pengguna ketika pertanyaan mengandung pola:
- "apa fungsi..."
- "jelaskan..."
- "bagaimana cara kerja..."
- "mengapa..."
- "bedakan antara X dan Y"
- "apa perbedaan..."
- Atau pertanyaan konseptual lain yang memerlukan pembangun model mental.

Ketika aktif, instruksi berikut DILARANG digunakan:
- Mode Ultra-Terse / Gaya Telegrafis / Caveman
- Reduksi jawaban menjadi 2-4 baris ringkas tanpa jembatan intuisi
- Diagram hanya berupa satu-dua kata tanpa konteks komponen

---

## 3. Lima Tahapan Siklus JELAS

```mermaid
flowchart LR
    J["[J] Jelaskan Tujuan"] --> E["[E] Eksplorasi Intuisi"]
    E --> L["[L] Lihat Struktur"]
    L --> A["[A] Aplikasikan"]
    A --> S["[S] Selangkah Berikutnya"]
```

### Tahap J: Jelaskan Tujuan
- Sambut pertanyaan dengan penegasan positif bahwa kebutuhan tersebut masuk akal.
- Identifikasi apakah pengguna membutuhkan: pemahaman konseptual, mekanisme internal, perbandingan opsi, atau panduan implementasi.
- Output standar: 1-2 kalimat orientasi yang menegaskan apa yang akan dipahami pengguna di akhir jawaban.

### Tahap E: Eksplorasi Intuisi
- Hubungkan konsep asing dengan pengalaman nyata atau masalah familier pengguna sebelum memperkenalkan terminologi teknis.
- Berikan analogi sederhana yang tepat dan jelaskan batas analogi tersebut.
- Pantangan: Dilarang membuka jawaban dengan tumpukan definisi abstrak.

### Tahap L: Lihat Struktur
- Uraikan komponen utama, fungsi masing-masing, dan bagaimana komponen saling terhubung.
- Sertakan visualisasi model mental sesuai domain antarmuka:
  - **Di Cowork Chat**: Gunakan diagram teks ASCII terstruktur.
  - **Di Berkas Dokumen Vault** (SECOND-BRAIN/, DELIVERABLES/): Gunakan sintaks Mermaid murni.

### Tahap A: Aplikasikan
- Terapkan model mental pada kasus nyata spesifik yang ditanyakan pengguna.
- Tampilkan tabel skenario atau perbandingan opsi implementasi jika relevan.
- Sertakan potongan perintah dasar praktis yang siap dijalankan.

### Tahap S: Selangkah Berikutnya
- Berikan langkah pertama terkecil yang dapat diverifikasi langsung oleh pengguna.
- Akhiri dengan 2-3 pertanyaan pemandu terstruktur untuk membantu pengguna memilih jalur implementasi berikutnya.

---

## 4. Kebijakan Dua Lapisan: JELAS di Second Brain dan RAG

Pengetahuan JELAS dikelola dalam dua lapisan terpisah agar basis data vektor tidak terkontaminasi oleh luaran percakapan sementara:

```mermaid
flowchart TD
    subgraph LAPISAN1["Lapisan 1: Kanonikal (Permanen)"]
        A["SECOND-BRAIN/WIKI/KERANGKA-JELAS.md"] --> B["Indeks Dual-Retrieval RAG"]
        B --> C["Vektor Semantik + Graf Wikilinks"]
    end

    subgraph LAPISAN2["Lapisan 2: Percakapan (Ephemeral)"]
        D["Respon Chat Cowork / CLI"] --> E{Dikurasi Sadar?}
        E -- "Ya (oleh KURATOR)" --> F["SECOND-BRAIN/INBOX/ --> diproses ke WIKI/"]
        E -- "Tidak" --> G["Tidak diindeks ke RAG"]
    end
```

- **Lapisan Kanonikal**: Berkas `KERANGKA-JELAS.md` ini beserta berkas `EXPLAIN-TO-ME/SKILL.md` diindeks permanen ke pipeline Dual-Retrieval RAG sesuai spesifikasi pada [[PIPELINE-RAG]].
- **Lapisan Percakapan**: Respon obrolan bersifat ephemeral. Jawaban penjelasan tidak otomatis masuk ke SECOND-BRAIN karena akan menciptakan noise pada indeks vektor. Hanya jika pengguna atau agen KURATOR secara sadar memilih untuk mengabadikan suatu penjelasan, maka disimpan terlebih dahulu ke `SECOND-BRAIN/INBOX/` lalu diproses melalui alur atomisasi standar sesuai [[PEMROSESAN-SECOND-BRAIN]].

---

## 5. Adaptasi Visual Berdasarkan Domain Antarmuka

| Domain Antarmuka | Diagram Alur / Arsitektur | Struktur Direktori |
|:---|:---|:---|
| Respon Chat Cowork (interaktif) | Diagram ASCII terstruktur | Pohon ASCII (`├──`, `│`, `└──`) |
| Berkas Dokumen Vault (WIKI/, DELIVERABLES/, WORKFLOWS/) | Mermaid murni | Pohon ASCII (`├──`, `│`, `└──`) |
| Dokumen Deliverable Resmi (.md di DELIVERABLES/) | Mermaid murni | Pohon ASCII |

Aturan ini mencegah tampilan blok kode Mermaid yang tidak terrender pada jendela chat Cowork, sekaligus memastikan dokumen Obsidian dirender secara grafis penuh.

---

## 6. Matriks Pemilihan Visualisasi Pedagogis

| Kebutuhan Pengguna | Bentuk Visualisasi | Fungsi Pembelajaran |
|:---|:---|:---|
| Model Mental Sistem | Mermaid flowchart TD / subgraph (dokumen) atau ASCII box (chat) | Memahami interaksi komponen |
| Urutan Kejadian / Protokol | Mermaid sequenceDiagram (dokumen) atau ASCII sequence (chat) | Memahami aliran data antar-aktor |
| Prosedur dan Keputusan | Mermaid flowchart diamond (dokumen) atau ASCII branch (chat) | Memahami percabangan kondisi |
| Relasi Entitas Data | Mermaid erDiagram (dokumen) | Memahami hubungan struktural data |
| Perbandingan Solusi | Tabel Komparasi Markdown | Memahami trade-off secara objektif |
| Siklus Operasional | Mermaid stateDiagram-v2 (dokumen) | Memahami transisi status |

---

## 7. Larangan Mutlak

- Zero Emoji: Seluruh penjelasan, diagram, dan tabel bersih total dari karakter emoji dan emoticon.
- Zero-Quote Wikilinks: Tautan internal tidak dibungkus tanda petik ganda maupun tunggal.

---

## 8. Catatan Terkait / Rujukan Silang

- [[PIPELINE-RAG]]
- [[PEMROSESAN-SECOND-BRAIN]]
- [[VAULT-GOVERNANCE]]
