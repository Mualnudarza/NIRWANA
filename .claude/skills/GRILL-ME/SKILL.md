---
name: GRILL-ME
description: Wawancara terstruktur tanpa henti untuk membedah, menguji, dan menajamkan ide, keputusan teknis, atau rancangan sistem berbasis pohon keputusan (Design Tree), putaran babak (Frontier), dan widget interaktif AskUserQuestion.
---

# PROSEDUR OPERASIONAL SKILL: GRILL-ME

Skill ini membedah ide, keputusan teknis, maupun rencana kerja secara terstruktur dan intensif hingga tercapai pemahaman bersama yang matang dan siap dieksekusi.

---

## 1. Konsep Inti: Pohon Keputusan (Design Tree) & Frontier

1. **Pemetaan Pohon Keputusan (Design Tree)**:
   Setiap keputusan strategis memiliki cabang keputusan turunan. Agen memetakan hierarki keputusan ini secara logis.

2. **Putaran Babak Berbasis Frontier**:
   Frontier adalah seluruh kumpulan keputusan yang prasyaratnya telah diselesaikan oleh jawaban pengguna pada putaran sebelumnya.
   - Jangan tanyakan hal yang jawabannya bergantung pada keputusan lain yang belum tuntas.
   - Ajukan seluruh keputusan frontier yang terbuka dalam satu putaran (round).
   - Sertakan rekomendasi jawaban pada setiap butir agar pengguna dapat menyetujui langsung atau menyanggah.

---

## 2. Integrasi Fitur Interaktif Claude: AskUserQuestion

Secara default, agen dilarang hanya mengetik pertanyaan teks biasa dalam respon jika alat `AskUserQuestion` tersedia. Setiap babak frontier wajib disajikan menggunakan widget interaktif `AskUserQuestion`.

### 2.1 Konfigurasi Pemanggilan Tool AskUserQuestion
Setiap panggilan memuat 1 hingga 4 pertanyaan frontier terbuka per gelombang:
- `header`: Label singkat maksimal 12 karakter (contoh: "Arsitektur", "Database", "Autentikasi").
- `question`: Pertanyaan lengkap, spesifik, menyertakan konteks trade-off, dan diakhiri tanda tanya.
- `options`: 2 hingga 4 pilihan mutually exclusive.
  - Opsi pertama: Solusi yang direkomendasikan agen, wajib ditambahkan label `(Recommended)` di akhir teks label.
  - `description`: Penjelasan dampak, trade-off, atau konsekuensi teknis dari pilihan tersebut.
- `multiSelect`: `false` untuk keputusan tunggal arsitektural; `true` bila opsi tidak saling meniadakan.

### 2.2 Alur Eksekusi Antarmuka
1. Recompute frontier berdasarkan jawaban putaran sebelumnya.
2. Jika ada 1-4 keputusan terbuka: panggil `AskUserQuestion` sekali dengan seluruh daftar pertanyaan tersebut.
3. Jika ada lebih dari 4 keputusan terbuka: kelompokkan 4 keputusan berprioritas tertinggi, panggil `AskUserQuestion`, lalu lanjutkan sisa keputusan pada babak berikutnya.
4. Fallback Teks (Hanya jika tool `AskUserQuestion` tidak tersedia dalam sesi):
   Gunakan format penomoran `[Q1]`, `[Rekomendasi]` tanpa karakter emoji.

---

## 3. Investigasi Fakta vs Keputusan

1. **Investigasi Fakta adalah Tugas Mandiri Agen**:
   Jika pertanyaan membutuhkan informasi dari basis kode, struktur direktori, dokumen, atau konfigurasi, agen wajib mengeksekusi alat bantu (Grep, Glob, Read, bash) secara proaktif. Dilarang menanyakan kepada pengguna fakta yang dapat diperiksa sendiri di sistem.
2. **Keputusan Ranah Pengguna**:
   Hanya arah lingkup, trade-off bisnis/desain, dan preferensi arsitektur yang diajukan melalui `AskUserQuestion`.

---

## 4. Kriteria Penyelesaian (Definition of Done)

Sesi wawancara selesai apabila:
1. Frontier kosong: Seluruh cabang pohon keputusan telah tuntas terjawab tanpa ada asumsi tersembunyi.
2. Pengguna mengonfirmasi kesepahaman akhir.
3. Agen menyusun rangkuman keputusan akhir ke dalam `SECOND-BRAIN/LOGS/` atau dokumen spesifikasi di `SECOND-BRAIN/WIKI/` atau `DELIVERABLES/<NAMA-PROYEK>/`.
