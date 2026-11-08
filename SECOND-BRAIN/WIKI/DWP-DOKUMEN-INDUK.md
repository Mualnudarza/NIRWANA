---
title: DWP — Indeks Standar Dokumen
type: wiki-index
status: extracted-from-draft
source: DRAFT - SK - PENETAPAN STANDAR DOKUMEN TATA KELOLA DWP.docx
---

# DWP — Indeks Standar Dokumen

## Status dan batas penggunaan

Catatan ini merangkum standar dokumen yang tertulis dalam draf Surat Keputusan Direksi tentang Dasaria Workflow Playbook (DWP). Sumber berstatus draf; ringkasan ini bukan keputusan yang telah disahkan dan bukan pengganti dokumen resmi yang telah diregistrasi. Sebelum dijadikan kebijakan operasional atau bahan pelatihan, pemilik proses dan Business Development & Governance (BDG) perlu memvalidasi naskah final, nomor, tanggal, serta kewenangan yang berlaku.

## Peta dokumen

```mermaid
flowchart TD
    DWP["Level 0 — Master DWP"] --> MM["Level 1 — Manual Mutu (MM)"]
    MM --> SOP["Level 2 — SOP"]
    SOP --> TH["Level 3 — Technical Handbook (TH)"]
    KB["Fondasi pengetahuan — Knowledge Base (KB)"] -. "mendampingi dan memberi konteks" .-> MM
    KB -. "mendampingi dan memberi konteks" .-> SOP
    KB -. "mendampingi dan memberi konteks" .-> TH
```

DWP memetakan lanskap proses makro. MM menetapkan kriteria mutu; SOP mengatur alur dan koordinasi; TH memerinci cara teknis menjalankan tugas; KB menjelaskan alasan, konteks, kasus khusus, dan tanya-jawab tanpa menggantikan aturan formal.

## Catatan standar per jenis

- [[DWP-MANUAL-MUTU]] — standar mutu modular: kriteria hasil, toleransi, SLA, dan kriteria lulus/gagal.
- [[DWP-SOP]] — prosedur end-to-end: langkah kronologis, RACI, titik keputusan, koordinasi lintas fungsi.
- [[DWP-TECHNICAL-HANDBOOK]] — instruksi teknis untuk aplikasi/sistem dan perangkat/alat fisik.
- [[DWP-KNOWLEDGE-BASE]] — repositori pengetahuan pendamping: alasan aturan, dampak, edge case, galat, FAQ.

## Tanggung jawab dan pengendalian yang tercantum

Draf menetapkan BDG sebagai perumus arsitektur/standar, pemeriksa tata kelola, pengelola registrasi master, dan penerbit/pengelola repositori pusat. Direktorat pemilik proses bertanggung jawab atas substansi, penerapan, dan pembaruan. Draf juga menyebut PCC dan Project Control Office (PCO) sebagai pengelola master berkas kompetensi dan pengendali kepatuhan disiplin; hubungan peran dan singkatan ini perlu dikonfirmasi.

Alur pengesahan, matriks otorisasi, registrasi nomor, sosialisasi maksimal 14 hari setelah pengesahan, audit minimal sekali per semester, tinjauan dokumen minimal tahunan, pemicu tinjauan, serta catatan perubahan dijelaskan lebih lanjut dalam masing-masing catatan di atas dan harus dicocokkan kembali dengan naskah final.

## Isu validasi draf sebelum dipakai

1. Nomor pada judul draf adalah `032/KPT.SK/BDG/Dasaria/X/2026`, tetapi beberapa lampiran menyebut `SK. 005/011/SK/BDG/Dasaria/X/2026`.
2. Tempat/tanggal penetapan pada blok tanda tangan masih tertulis `Malang, … April 2026`, sementara kode memuat `X/2026`.
3. Penamaan subtipe TH tidak konsisten: naskah utama menggunakan Level 3A/3B, sedangkan beberapa lampiran menggunakan TH 4A/4B; matriks menggunakan TH 3A/3B.
4. Otorisasi akhir TH dan KB berbeda dari alur naratif pengesahan umum. Tetapkan satu matriks final yang mengikat.
5. Draf menyebut empat guidebook pada lampiran, tetapi isi guidebook tersebut bukan bagian yang diekstrak dari berkas ini.
6. Rujukan standar, regulasi, nomor, dan jabatan harus diperiksa oleh pemilik tata kelola sebelum penerbitan.

## Sumber

DRAFT - SK - PENETAPAN STANDAR DOKUMEN TATA KELOLA DWP.docx, diunggah pengguna. Ekstraksi dilakukan dari teks dokumen; metadata dan ketentuan di sini mengikuti isi draf sebagaimana terbaca, bukan verifikasi legal eksternal.

## Terkait

- [[DWP-MANUAL-MUTU]]
- [[DWP-SOP]]
- [[DWP-TECHNICAL-HANDBOOK]]
- [[DWP-KNOWLEDGE-BASE]]
