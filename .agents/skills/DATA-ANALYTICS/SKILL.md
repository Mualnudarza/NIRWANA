---
name: DATA-ANALYTICS
description: Standar penyusunan kamus KPI/BI, statistik deskriptif dan inferensial, serta konvensi kueri analitik SQL.
---

# PANDUAN OPERASIONAL SKILL DATA-ANALYTICS

Modul ini memandu agen ANALIS dalam mengolah data analitis, menyusun kamus metrik keputusan bisnis (Business Intelligence), merumuskan formula analitik, dan menulis kueri SQL yang efisien.

---

## 1. Penyusunan Kamus KPI & Metrik Keputusan

Setiap definisi KPI dalam proyek wajib mencakup atribut terstandarisasi:

1. **Nama Metrik**: Istilah baku yang mudah dipahami pemangku kepentingan bisnis.
2. **Deskripsi & Tujuan**: Makna metrik dalam konteks pencapaian strategi.
3. **Formula Matematis**: Rumus perhitungan yang pasti tanpa ambigu.
4. **Frekuensi & Satuan**: Harian/mingguan/bulanan; persentase, nominal rupiah, atau rasio desimal.
5. **Sumber Data & Tabel Terkait**: Skema dan nama tabel basis data rujukan.
6. **Pemilik Metrik (Owner)**: Peran atau divisi penanggung jawab performa metrik.

---

## 2. Standar Penulisan Kueri Analitik SQL

Kueri analitis wajib mematuhi kaidah keterbacaan dan performa:

- **Penggunaan Kapitalisasi**: Seluruh kata kunci SQL (SELECT, FROM, WHERE, JOIN, GROUP BY, ORDER BY, CASE) wajib huruf kapital.
- **Common Table Expressions (CTE)**: Gunakan klausa `WITH` untuk sub-kueri kompleks guna menjaga keterbacaan logika pipeline data daripada nested query.
- **Aliasing Eksplisit**: Setiap kolom hasil perhitungan wajib diberi alias deskriptif yang jelas.
- **Optimasi Pemindaian**: Batasi penggunaan `SELECT *`; sebutkan kolom yang benar-benar dibutuhkan secara eksplisit.
- **Pencegahan Nilai Null**: Gunakan fungsi `COALESCE` atau penanganan kasus bersyarat untuk menghindari error kalkulasi matematis.

---

## 3. Protokol Statistik & Pelaporan

- Statistik deskriptif wajib menyajikan nilai sentral (mean/median) serta variabilitas (standar deviasi, rentang kuartil) saat data memiliki sebaran miring (skewed).
- Pisahkan secara tegas antara korelasi numerik dan kesimpulan kausalitas.
- Seluruh tabel pelaporan disajikan dalam tabel Markdown atau dipersiapkan untuk diekspor ke buku kerja Excel melalui agen PENYUSUN.
