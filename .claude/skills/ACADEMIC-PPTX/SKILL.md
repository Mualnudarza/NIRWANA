---
name: "ACADEMIC-PPTX"
description: "Standardizes content, argument structure, and minimal design for academic, research, conference, and thesis defense presentations in PowerPoint."
---

# Academic Presentations Skill

Panduan khusus perancangan presentasi akademik, riset, tesis, dan konferensi ilmiah menggunakan PowerPoint (.pptx).

## Peran & Integrasi
Skill ini mengatur **konten, struktur argumen, dan standar desain akademik**.
Untuk pembuatan berkas `.pptx` secara teknis, gunakan bersamaan dengan kemampuan skill teknis PowerPoint bawaan (`pptxgenjs`).

## Kapan Menggunakan Skill Ini
- Presentasi konferensi atau makalah ilmiah.
- Ujian sidang skripsi, tesis, atau disertasi (defense).
- Seminar riset, lab meeting, atau kuliah tamu.
- Paparan proposal dana riset/hibah (grant briefing).
- Setiap presentasi di mana audiens mengevaluasi metodologi, data, dan penalaran bukti.

---

## Prinsip Utama Desain Akademik (Communication-First)

1. **Action Titles (Bukan Label Topik)**
   - Setiap judul slide adalah satu kalimat kesimpulan utuh ("so what?"), bukan sekadar label (Contoh: *"Model akurasi meningkat 15% pada data tidak seimbang"*, bukan *"Hasil Evaluasi"*).
   - *Ghost Deck Test*: Rangkaian judul slide saja harus mampu menceritakan keseluruhan argumen secara runtut.

2. **Satu Argumen & Satu Insight per Slide**
   - Jangan masukkan seluruh isi makalah ke dalam slide. Fokus pada klaim yang dapat dibuktikan secara meyakinkan.
   - Satu grafik/tabel data per slide hasil riset, disertai anotasi langsung pada poin temuan kunci.

3. **Tipografi & Tata Letak Minimalis**
   - Latar belakang putih bersih (`#FFFFFF`).
   - Maksimal 3 warna: Utama (Navy `#1F4E79`), Aksen (Biru Sedang `#2E75B6`), Teks (`#2D2D2D`), Kutipan (`#777777`).
   - Satu jenis huruf sans-serif (Arial, Calibri, atau Helvetica).
   - Ukuran font: Judul 24–28 pt (Bold), Subjudul 20–22 pt, Poin Teks minimal 20 pt, Kutipan 12–14 pt.
   - Tanpa ikon dekoratif, tanpa gradasi warna berlebih, tanpa elemen visual tanpa data.

4. **Integritas Akademik & Struktur Penutup**
   - Wajib menyertakan sitasi pada setiap slide yang mengutip data atau literatur.
   - Slide kesimpulan diletakkan di akhir sebelum lampiran (jangan akhiri dengan slide kosong atau sekadar "Terima Kasih"), agar kesimpulan tetap tampil saat sesi tanya jawab (Q&A).

---

## Standar Kode pptxgenjs untuk Gaya Akademik

```javascript
const COLORS = {
  bg:       "FFFFFF",   // Latar putih
  primary:  "1F4E79",   // Navy gelap untuk judul utama
  accent:   "2E75B6",   // Biru medium untuk aksen/header
  body:     "2D2D2D",   // Abu sangat gelap untuk teks
  muted:    "777777",   // Abu-abu untuk sitasi sumber
  highlight:"FFF2CC"    // Kotak sorotan data penting
};

const FONTS = {
  face: "Arial",
  title: 26,
  sectionHeader: 22,
  body: 20,
  label: 16,
  cite: 13
};
```
