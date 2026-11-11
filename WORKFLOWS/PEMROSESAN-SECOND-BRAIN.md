# ALUR KERJA PEMROSESAN PENGETAHUAN SECOND BRAIN

Dokumen ini memuat prosedur standar operasional pemrosesan catatan dalam ekosistem Obsidian Second Brain pada vault `MUALNURDARZA`. Alur kerja mengatur daur hidup informasi dari tangkapan cepat, pematangan konsep, hingga pencatatan riwayat keputusan.

---

## 1. Topologi Direktori Second Brain

```text
SECOND-BRAIN/
├── INBOX/    # Penampungan sementara tangkapan mentah, transkrip, & ide spontan
├── WIKI/     # Catatan konsep permanen, modul pengetahuan, & entitas kanonikal
└── LOGS/     # Log keputusan arsitektur, catatan riwayat sesi, & changelog
```

---

## 2. Diagram Alur Pematangan Catatan

```mermaid
flowchart TD
    subgraph TANGKAP["Fase 1: Tangkapan Mentah (Capture)"]
        A["Ide Baru / Ringkasan Rapat / Temuan Riset"] --> B["Simpan di SECOND-BRAIN/INBOX/<br/>(Format: DRAF-TOPIK.md)"]
    end

    subgraph PROSES["Fase 2: Pemrosesan & Atomisasi (Process)"]
        B --> C["Tinjau oleh KURATOR / ANALIS"]
        C --> D{"Apakah Layak Disimpan Permanen?"}
        D -- "Tidak" --> E["Arsipkan atau Hapus Berkas Draf"]
        D -- "Ya" --> F["Pecah Menjadi Catatan Atomik (Single Concept)"]
        F --> G["Lengkapi Metadata YAML & Zero-Quote Wikilinks"]
    end

    subgraph TERBIT["Fase 3: Kristalisasi Pengetahuan (Permanent Wiki)"]
        G --> H["Pindahkan ke SECOND-BRAIN/WIKI/"]
        H --> I["Jalin Relasi Silang dengan Catatan Eksis"]
        I --> J["Indeks ke Basis Data Vektor RAG"]
    end

    subgraph CATAT["Fase 4: Jejak Audit (Logging)"]
        C --> K["Catat Perubahan Signifikan di SECOND-BRAIN/LOGS/"]
    end
```

---

## 3. Protokol Penanganan per Direktori

### 3.1 Direktori `INBOX/`
- Tujuan: Penampungan awal materi tanpa beban struktur kaku.
- Karakteristik: Sementara (*ephemeral*), draf kasar, transkrip wawancara, kutipan mentah.
- Batasan Umur: Berkas di `INBOX/` wajib ditinjau dan dikosongkan secara berkala menuju `WIKI/` atau dihapus.

### 3.2 Direktori `WIKI/`
- Tujuan: Basis pengetahuan permanen berjejaring tinggi (*evergreen notes*).
- Syarat Masuk:
  1. Bersifat atomik (fokus pada satu ide/konsep spesifik).
  2. Mandiri (*self-contained*) dan dapat dipahami tanpa membaca seluruh percakapan asal.
  3. Memiliki minimal satu rujukan silang bermakna berformat kurung siku ganda (*wikilink*) ke catatan lain.
  4. Menggunakan penamaan kapital 1-4 kata (`NAMA-KONSEP.md`).
  5. Bebas karakter emoji.

### 3.3 Direktori `LOGS/`
- Tujuan: Rekaman jejak keputusan teknis, arsitektur, atau kesepakatan penting.
- Format Penamaan: `LOG-YYYY-MM-DD-TOPIK.md`.
- Isi: Konteks masalah, opsi yang dipertimbangkan, keputusan final yang diambil, dan pihak/agen penanggung jawab.

---

## 4. Peran dan Tanggung Jawab
- `ANALIS`: Bertanggung jawab menyaring kebutuhan bisnis dan ideation di `INBOX/`.
- `KURATOR`: Bertanggung jawab mengeksekusi atomisasi, pembersihan tautan, penulisan ke `WIKI/`, dan re-indeksasi RAG.
