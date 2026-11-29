---
disable-model-invocation: true
name: "REELMIMIC-DIRECTOR"
description: Panduan orkestrasi lini produksi video animasi 2D, analisis dekonstruksi video acuan, perancangan storyboard, dan pengawasan multi-agent ReelMimic untuk agen SUTRADARA.
---

# REELMIMIC DIRECTOR — AI Creative Animation & Video Production Standards

Gunakan skill ini ketika merancang, mengorkestrasikan, atau mengawasi proses pembuatan video animasi 2D baru berbasis video acuan menggunakan sistem ReelMimic.

---

## 1. Aturan Penempatan Berkas & Batasan Sistem

- **Aplikasi & Runtime (Eksternal)**:
  Seluruh kode ReelMimic, dependensi npm/Python, cache rendering Chrome headless, dan berkas proyek video (`projects/`) berada di direktori proyek eksternal di luar Vault (hanya diakses apabila jalur disebutkan secara eksplisit oleh pengguna dalam sesi aktif).
- **Dokumentasi di Vault (`MUALNURDARZA`)**:
  Di dalam Vault, disimpan dokumen naskah arahan, storyboard tertulis (`STORYBOARD.md`), ringkasan gaya (`STYLE.md`), dan `README.md` di `DELIVERABLES/<NAMA-PROYEK>/` (atau `DELIVERABLES/TEMPORARY/`).

---

## 2. Empat Fase Produksi SUTRADARA

1. **Fase 1: Analisis & Dekonstruksi Acuan (Reference Breakdown)**
   - Jalankan ekstraksi via `analyze.py` untuk mengukur durasi shot, BPM musik, pergerakan kamera, dan palet warna.
   - Jangan menyalin karakter atau rekaman asli; pelajari struktur ritme dan estetikanya.
2. **Fase 2: Perancangan Pra-Produksi (Pre-Production Plan)**
   - Susun naskah shot-by-shot, pembagian waktu, dan tentukan mesin gambar 2D (vector, watercolor, crayon, pixel, paper-cutout, whiteboard, atau anime-cel).
   - Pastikan rencana dipresentasikan dan disetujui pengguna sebelum produksi dimulai.
3. **Fase 3: Pengawasan Lini Produksi Multi-Agent (Production Line)**
   - Bagi pekerjaan ke agen pembuat secara paralel (1-4 shot per agen).
   - Setiap adegan selesai wajib diperiksa oleh agen penilai independen (`AUDITOR`).
   - Setiap perbaikan wajib menyertakan tangkapan layar perbandingan sebelum dan sesudah.
4. **Fase 4: Review Akhir & Ekspor (Post-Production Quality Check)**
   - Periksa kesinambungan transisi, tempo, dan teks narasi.
   - Lakukan ekspor final format MP4 via FFmpeg.
