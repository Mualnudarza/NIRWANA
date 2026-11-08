# PROTOKOL ATOMIC ROLLBACK 3 LAPIS (CONTINUOUS IMPROVEMENT)

Dokumen ini memuat standar operasional prosedur pemulihan kondisi sistem (*atomic rollback*) ketika eksperimen agen cerdas, modifikasi kode, atau perubahan pengetahuan menghasilkan kesalahan fatal atau regresi kualitas pada vault `MUALNURDARZA`.

---

## 1. Arsitektur Pemulihan 3 Lapis

Eksperimen AI Agent beroperasi secara dinamis. Untuk menjamin stabilitas tanpa residu data usang (*stale state*), pemulihan dilakukan secara atomik melintasi 3 lapisan sistem:

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Pengguna / ORKESTRATOR
    participant Git as Lapisan 1: Git Filesystem
    participant VDB as Lapisan 2: Basis Data Vektor RAG
    participant Mem as Lapisan 3: Memori Sesi (MEMORY.md)

    Admin->>Git: Periksa status commit dan tag checkpoint
    Admin->>Git: Jalankan git reset --hard <TAG_TARGET> & git clean -fd
    Git-->>Admin: Filesystem pulih ke kondisi stabil murni

    Admin->>VDB: Identifikasi commit hash yang dibatalkan
    Admin->>VDB: Jalankan purge vektor berbasis commit hash terhapus
    VDB-->>Admin: Basis data vektor tersinkronisasi bersih

    Admin->>Mem: Bersihkan entri memori sesi yang invalidated
    Admin->>Mem: Muat ulang indeks MEMORY.md terbaru
    Mem-->>Admin: Konteks sesi bersih dari polusi eksperimen gagal

    Note over Admin,Mem: Sistem kembali ke baseline stabil 100%
```

---

## 2. Prosedur Operasional Eksekusi

### Lapisan 1: Pemulihan Berkas Sistem (Filesystem Rollback)
Tujuan: Mengembalikan seluruh berkas proyek, konfigurasi `.claude/`, dokumen, dan catatan ke titik commit atau tag Git yang terbukti stabil.
Perintah Eksekusi:
```bash
# Periksa status repositori saat ini
git status

# Kembalikan seluruh berkas ke commit/tag target
git reset --hard <TARGET_COMMIT_ATAU_TAG>

# Bersihkan seluruh berkas atau folder tidak terlacak (untracked)
git clean -fd
```

### Lapisan 2: Pembersihan Vektor RAG (Vector Database Purge)
Tujuan: Menghapus representasi semantik dari catatan eksperimen yang telah dibatalkan agar agen tidak lagi mereferensikan informasi yang salah atau telah ditarik kembali.
Langkah Eksekusi:
1. Dapatkan daftar commit yang dibatalkan melalui perbandingan `git rev-list <TARGET_TAG>..HEAD`.
2. Eksekusi skrip purge pada indeks vektor:
   ```sql
   DELETE FROM vector_chunks 
   WHERE commit_hash IN ('<REVERTED_COMMIT_HASHES>');
   ```
3. Verifikasi konsistensi jumlah record vektor terhadap jumlah dokumen fisik di `SECOND-BRAIN/WIKI/`.

### Lapisan 3: Penataan Ulang Memori Sesi (Session Memory Cleanup)
Tujuan: Mencegah agen mengingat asumsi atau aturan sementara yang dibuat selama eksperimen gagal.
Langkah Eksekusi:
1. Periksa berkas `MEMORY.md`.
2. Hapus baris indeks memori yang merujuk pada eksperimen terkait.
3. Hapus berkas memori atomik terkait di direktori memori.
4. Reset daftar tugas (*task list*) aktif.

---

## 3. Disiplin Pembuatan Checkpoint
Setiap kali sebelum memulai pekerjaan berisiko tinggi atau eksperimen arsitektur berskala besar:
1. Pastikan seluruh berkas telah di-commit.
2. Buat tag penanda eksplisit:
   ```bash
   git tag checkpoint-YYYYMMDD-NAMA-EKSPERIMEN
   ```
3. Catat tujuan eksperimen pada `SECOND-BRAIN/LOGS/`.
