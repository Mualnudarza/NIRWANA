---
name: "BPD-PROPOSAL-WRITER"
description: Penyusunan Brainstorming Proposal Document (BPD) resmi versi 2.0 berbasis markdown terstruktur (Bab 1 Latar Belakang & Tujuan, Bab 2 Ruang Lingkup & Solusi, Bab 3 Evaluasi Inisiatif, OKR, dan RACI).
---

# SKILL: BRAINSTORMING PROPOSAL DOCUMENT (BPD) WRITER

## 1. Tujuan Skill
Menyusun proposal inisiatif bisnis atau proyek baru secara cepat, ringkas, dan jelas menggunakan standar resmi **Brainstorming Proposal Document (BPD) v2.0**.
**Format Luaran Utama**: File Markdown (.md) terstruktur rapi. Format Word (.docx) hanya dibuat apabila pengguna secara eksplisit meminta versi dokumen docx.

---

## 2. Aturan Format & Prinsip Penulisan
1. **Bahasa Formal yang Membumi**: Bahasa profesional, to-the-point, tanpa istilah tinggi/rumit yang tidak perlu.
2. **Tanpa Emoticon/Emoji**: Dilarang menggunakan emoji atau emoticon apa pun dalam judul, tabel, maupun isi naskah.
3. **Link Hygiene**:
   - Jika dokumen ditujukan sebagai dokumen kerja internal, tautan wikilink internal dapat disertakan.
   - Jika dokumen berstatus "siap tempel", "naskah final", atau "baseline", bersihkan seluruh tanda kurung siku ganda (gunakan teks polos biasa).
4. **Pemisahan Masalah dan Solusi**: Bagian masalah (Sub-bab 1.2) tidak boleh langsung memuat solusi. Solusi dijabarkan terpisah pada Sub-bab 2.2.
5. **Kriteria Keberhasilan Berbasis OKR**: Sub-bab 3.3 wajib menggunakan format tabel Objective dan Key Results dengan metrik terukur.

---

## 3. Struktur Baku Markdown BPD

Setiap berkas BPD wajib mengikuti template markdown persis di bawah ini:

```markdown
# Brainstorming Proposal Document
## [Nama Inisiatif / Projek]

| Parameter | Keterangan |
|---|---|
| Versi | [Contoh: 1.0] |
| Tanggal | [DD Bulan YYYY] |
| Dibuat Oleh | [Nama Pembuat, Jabatan] |
| Jenis Dokumen | Brainstorming Proposal Document |
| Project Director | [Nama Penanggung Jawab Proyek / Sponsor] |
| Target Audiens | [Contoh: Manajemen, Tim Operasional, Tim IT] |

---

### BAB 1: Latar Belakang & Tujuan Inisiatif

#### 1.1 Latar Belakang & Konteks
[Jelaskan kondisi saat ini yang mendorong perlunya inisiatif. Cantumkan data, fakta lapangan, hasil evaluasi, atau masukan pemangku kepentingan. Jelaskan keterkaitannya dengan sasaran organisasi.]

#### 1.2 Pernyataan Masalah
[Jelaskan masalah utama secara spesifik atau peluang yang ingin dimanfaatkan. Uraikan dampak konkret jika masalah tidak diselesaikan (operasional, finansial, layanan, atau kepatuhan). Jangan mencantumkan solusi di bagian ini.]

#### 1.3 Tujuan
[Jelaskan target hasil yang ingin dicapai melalui inisiatif ini. Rumuskan tujuan yang spesifik, realistis, dan berjangka waktu jelas.]

#### 1.4 Stakeholder
| Pihak Berkepentingan | Peran & Tanggung Jawab |
|---|---|
| [Unit / Jabatan 1] | [Peran dalam inisiatif] |
| [Unit / Jabatan 2] | [Peran dalam inisiatif] |
| [Project Director] | [Pemberi arahan dan persetujuan akhir] |

#### 1.5 RACI Matrix (Opsional / Jika Relevan)
| Aktivitas Utama | [Pihak 1] | [Pihak 2] | [Pihak 3] | Project Director |
|---|:---:|:---:|:---:|:---:|
| Penyusunan usulan inisiatif | R | C | I | A |
| Analisis kebutuhan & proses | R | C | C | A |
| Perumusan solusi | R | C | C | A |
| Review dan persetujuan | I | C | C | A |
| Pelaksanaan / Implementasi | R | C | C | A |
| Evaluasi hasil | R | C | I | A |

*(Keterangan: R = Responsible, A = Accountable, C = Consulted, I = Informed)*

---

### BAB 2: Ruang Lingkup & Solusi yang Diusulkan

#### 2.1 Ruang Lingkup
- **Dalam Ruang Lingkup (In-Scope)**:
  - [Proses / modul / unit / aktivitas yang masuk cakupan proyek]
  - [Aktivitas operasional yang dikembangkan]
- **Di Luar Ruang Lingkup (Out-of-Scope)**:
  - [Aspek yang secara tegas tidak termasuk dalam inisiatif ini]
  - [Pengembangan fase lanjutan yang belum dijalankan sekarang]

#### 2.2 Solusi yang Diusulkan
[Jelaskan pendekatan solusi untuk mengatasi masalah di Sub-bab 1.2 (perubahan proses kerja, sistem aplikasi, kebijakan baru, atau penataan prosedur). Jelaskan alasan mengapa pendekatan ini dipilih dibanding alternatif lain.]

#### 2.3 Estimasi Sumber Daya dan Anggaran (Opsional)
**A. Kebutuhan Sumber Daya:**
| Jenis Sumber Daya | Estimasi Kebutuhan | Keterangan |
|---|---|---|
| Penanggung Jawab Internal | [Jumlah orang] | [Divisi / Unit terkait] |
| Pelaksana Teknis / Mitra | [Jumlah tim/vendor] | [Spesialisasi yang dibutuhkan] |
| Durasi Pelaksanaan Awal | [Waktu dalam minggu/bulan] | [Target penyelesaian tahap inisiasi] |

**B. Estimasi Anggaran Awal:**
| No | Komponen Biaya | Jumlah / Frekuensi | Satuan | Estimasi Biaya Satuan | Total Estimasi |
|:---:|---|:---:|:---:|---|---|
| 1 | [Komponen Biaya 1] | [Angka] | [Paket/Sesi/Bulan] | Rp [Nominal] | Rp [Nominal] |
| 2 | [Komponen Biaya 2] | [Angka] | [Paket/Sesi/Bulan] | Rp [Nominal] | Rp [Nominal] |
| **Total** | **Estimasi Anggaran** | | | | **Rp [Total Nominal]** |

---

### BAB 3: Evaluasi Inisiatif

#### 3.1 Risiko dan Mitigasi
| Potensi Risiko | Rencana Mitigasi Awal |
|---|---|
| [Risiko adaptasi proses atau penolakan pengguna] | [Sosialisasi bertahap, pendampingan, dan panduan kerja] |
| [Keterbatasan kapasitas waktu sumber daya] | [Penetapan prioritas tugas dan monitoring berkala] |
| [Perubahan kebutuhan di tengah pengerjaan] | [Mekanisme tinjauan berkala dan persetujuan tertulis] |

#### 3.2 Manfaat yang Diharapkan
- **Manfaat Operasional**: [Peningkatan efisiensi waktu, eliminasi proses ganda, otomatisasi tugas manual]
- **Manfaat Finansial / Efisiensi Biaya**: [Pengurangan pemborosan sumber daya atau biaya operasional]
- **Manfaat Kualitas & Kepatuhan**: [Peningkatan akurasi data dan kepatuhan standar organisasi]

#### 3.3 Kriteria Keberhasilan Awal (Pendekatan OKR)
| Objective (Sasaran Utama) | Key Results (Indikator Ketercapaian Terukur) |
|---|---|
| [Contoh: Peningkatan efisiensi alur kerja] | Waktu proses pengajuan berkurang minimal 40% dari kondisi awal. |
| [Contoh: Peningkatan efisiensi alur kerja] | 100% permintaan diproses sesuai batas waktu standar layanan (SLA). |
| [Contoh: Peningkatan kualitas data] | Tingkat kesalahan pencatatan data turun hingga di bawah 5%. |
| [Contoh: Adopsi solusi baru] | Minimal 80% staf aktif menerapkan alur baru dalam 3 bulan pertama. |
| [Contoh: Kepuasan pengguna] | Nilai evaluasi kepuasan pengguna mencapai minimal 4 dari skala 5. |

#### 3.4 Lampiran Pendukung (Opsional)
- [Daftar referensi data, tautan diagram alur proses bisnis BPMN, atau catatan studi awal].
```
