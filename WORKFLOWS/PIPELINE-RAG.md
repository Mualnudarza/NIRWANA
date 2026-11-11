# ARSITEKTUR DAN TATA KELOLA PIPELINE DUAL-RETRIEVAL RAG

Dokumen ini memuat spesifikasi teknis pipeline Retrieval-Augmented Generation (RAG) ganda (*Dual-Retrieval*) pada vault `MUALNURDARZA`. Pipeline memadukan penelusuran semantik vektor berdimensi tinggi dengan penelusuran graf relasi berbasis tautan kurung siku ganda (*wikilinks*) Obsidian untuk mengeliminasi halusinasi model AI.

---

## 1. Arsitektur Dual-Retrieval

```mermaid
flowchart TD
    UserQuery["Kueri Pengguna"] --> Dispatcher["Pemeriksaan Konteks & Entitas"]
    
    subgraph JALUR1["Jalur 1: Penelusuran Semantik Vektor (Dense Retrieval)"]
        Dispatcher --> Embedder["Embedding Kueri"]
        Embedder --> VectorSearch["Pencarian Kesamaan Kosinus di Vector DB"]
        VectorSearch --> TopChunks["Kumpulan Chunk Teks Relevan (K=5)"]
    end
    
    subgraph JALUR2["Jalur 2: Penelusuran Graf Pengetahuan (Graph Traversal)"]
        Dispatcher --> EntityExtract["Ekstraksi Entitas & Wikilinks"]
        EntityExtract --> GraphWalk["Jelajah Hubungan Wikilinks 1-Hop & 2-Hop"]
        GraphWalk --> ContextNodes["Kumpulan Catatan Terkait di SECOND-BRAIN/WIKI/"]
    end
    
    TopChunks --> Synthesizer["Penggabungan Konteks (Reranker & Context Fusion)"]
    ContextNodes --> Synthesizer
    Synthesizer --> Generation["Injeksi Prompt Sistem & Generasi Jawaban Berdasar Fakta"]
    Generation --> FinalOutput["Hasil Akhir Terverifikasi dengan Sitasi Sumber"]
```

---

## 2. Spesifikasi Chunking & Skema Metadata

### 2.1 Parameter Chunking
- Ukuran Chunk: 500 hingga 1.000 token teks.
- Overlap (Tumpang Tindih): 10% hingga 15% (50 hingga 150 token).
- Pemecahan Berdasarkan Batas Semantik: Chunk dipotong pada batas heading Markdown (`##`, `###`) atau batas paragraf utuh, bukan memotong kalimat di tengah jalan.

### 2.2 Skema Metadata Chunk
Setiap pecahan vektor wajib menyimpan metadata lengkap:
```json
{
  "chunk_id": "HASH_MD5_CHUNK",
  "source_file": "SECOND-BRAIN/WIKI/NAMA-KONSEP.md",
  "section_header": "## 2. Arsitektur Inti",
  "commit_hash": "a1b2c3d4e5f67890",
  "wikilinks": ["KONSEP-A", "KONSEP-B"],
  "updated_at": "2026-10-22T19:45:00Z"
}
```

### 2.3 Standar Format RAG Semantik Baku Catatan WIKI
Setiap catatan baru yang dimasukkan ke `SECOND-BRAIN/WIKI/` wajib mematuhi struktur semantik terstandar berikut agar optimal saat dipotong (chunked) dan diindeks ke basis data vektor:

1. **Metadata YAML Frontmatter**:
   - `id`: Nama konsep unik huruf kapital dipisah tanda hubung (UPPERCASE-KEBAB-CASE).
   - `title`: Judul lengkap konsep dalam tanda petik.
   - `type`: Klasifikasi entitas (`concept`, `entity`, `framework`, `methodology`).
   - `tags`: Daftar tag topik relevan.
   - `aliases`: Daftar alias atau akronim konsep untuk pencarian sinonim.
   - `created`: Tanggal pembuatan (YYYY-MM-DD).
   - `updated`: Tanggal pembaruan terakhir (YYYY-MM-DD).
   - `status`: Status catatan (`seed`, `growing`, `permanent`).
   - `summary`: Ringkasan 1-2 kalimat esensi konsep untuk dense retrieval awal.

2. **Hierarki Heading Semantik**:
   - `# [JUDUL KONSEP]`: Judul utama dokumen.
   - `## 1. Definisi Operasional`: Uraian lugas, definisi teknis, dan esensi konsep (chunk 1).
   - `## 2. Konteks Penggunaan & Relevansi`: Keterkaitan dengan domain kerja, arsitektur, atau studi kasus (chunk 2).
   - `## 3. Rujukan Terkait / Sitasi`: Daftar tautan graf berformat kurung siku ganda tanpa tanda petik maupun backtick untuk perayapan graf (graph traversal).

---

## 3. Protokol Anti-Halusinasi & Sitasi

1. **Aturan Grounding Ketat**:
   Agen dilarang menambahkan klaim faktual, angka statistik, atau rujukan kebijakan yang tidak didukung oleh teks hasil penelusuran RAG atau dokumen resmi di `SECOND-BRAIN/WIKI/`.
2. **Kewajiban Sitasi Sumber**:
   Setiap jawaban berbasis RAG wajib mencantumkan tautan kanonikal berkas target pada bagian akhir sebagai bukti penelusuran konteks.

---

## 4. Sinkronisasi dengan Git Rollback

Ketika sistem mengalami *atomic rollback* di Git, basis data vektor wajib disinkronkan:
1. Identifikasi daftar commit Git yang dibatalkan.
2. Hapus seluruh vektor yang memiliki `commit_hash` terkait dari indeks vector DB.
3. Jalankan pemindaian ulang (*re-index*) terhadap berkas yang aktif pada status commit target.
