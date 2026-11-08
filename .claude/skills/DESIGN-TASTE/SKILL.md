---
name: DESIGN-TASTE
description: Standar art direction frontend anti-AI-slop berbasis riset 247 situs kurasi galeri. Menghilangkan elemen generik bawaan AI dan menegakkan aturan desain berbasis keputusan tegas untuk landing page dan layar aplikasi.
---

# PANDUAN STANDAR ART DIRECTION FRONTEND: DESIGN-TASTE

Modul ini mengadopsi prinsip desain anti-slop dari riset 247 situs galeri terbaik (Awwwards dan One Page Love). Tujuannya adalah mengeliminasi tata letak generik bawaan kecerdasan buatan dan menggantinya dengan keputusan desain yang berkarakter, terukur, dan bermartabat.

---

## 1. Aturan Baku Anti-AI-Slop (House Rules)

Aturan ini wajib ditegakkan pada setiap perancangan antarmuka web, landing page, maupun prototipe aplikasi:

| Elemen Terlarang | Alasan Penolakan | Solusi Pengganti yang Benar |
| :--- | :--- | :--- |
| **Headline > 2 Baris** | Melemahkan fokus dan ritme visual | Batasi headline maksimal 2 baris di seluruh lebar layar (desktop, tablet, mobile). Pangkas kata, lebarkan kontainer. |
| **Eyebrows & Pill Badges** | Ciri klise template AI generik | Masukkan konteks langsung ke dalam judul atau kalimat pembuka pertama. Hapus badge kecil di atas judul. |
| **Monospace di Luar Kode** | Terbaca seperti kostum teknis palsu | Gunakan font teks standar. Gunakan angka tabular (`tabular-nums`) hanya jika menyelaraskan baris angka. |
| **Penomoran Indeks (01/02/03)** | Hiasan visual artifisial tanpa fungsi | Tunjukkan urutan melalui posisi, skala ukuran, atau alur narasi. Gunakan tag semantik `<ol>` jika urutan krusial. |
| **Garis Pembatas Tipis (Hairline)** | Mengotori ruang dan memecah kesatuan | Gunakan jarak spasi (*whitespace*), transisi nada warna latar belakang (*tone step*), atau kontras skala. |
| **Gradien Latar & Teks** | Mengaburkan keterbacaan (*readability*) | Gunakan warna solid datar (*flat solid colour*) atau fotografi nyata berlisensi terbuka. |
| **Bayangan Statis & Glows** | Efek murahan yang membebani antarmuka | Gunakan perbedaan kontras antar-permukaan. Bayangan hanya diizinkan untuk elemen melayang nyata (menu dropdown, modal). |
| **Assistant Palette** | Klise visual asisten AI (krem-oranye-ungu) | Gunakan palet berbobot: satu warna dasar (ground), satu warna tinta (ink), dan satu warna aksen terarah. |
| **Label Huruf Kapital Renik** | Menurunkan keterbacaan pada layar kecil | Gunakan *sentence case* pada ukuran teks yang nyaman dibaca (minimal 14-16px). |
| **Kartu Ikon Seragam (Icon Cards)** | Pola paling umum dari landing page medioker | Gunakan tata letak asimetris yang bermakna sesuai substansi konten nyata, bukan deretan 3 kotak berikon. |
| **Glassmorphism / Blur Panel** | Menurunkan kontras dan performa rendering | Gunakan panel warna solid dengan batas permukaan tegas. |
| **Emoji & Vektor Hiasan Tanpa Makna** | Menghilangkan wibawa profesional produk | Gunakan foto arsip otentik, diagram fungsional, atau biarkan tipografi bekerja mandiri. |
| **Kata Aksen Bergaya Khusus di Judul** | Memecah kesatuan kalimat secara canggung | Pertahankan satu jenis huruf dan satu warna solid pada seluruh kalimat judul. |
| **Lebih dari 2 Jenis Huruf (Font)** | Menimbulkan kekacauan tipografis | Batasi maksimal dua keluarga huruf (satu display, satu teks), idealnya satu keluarga huruf terintegrasi. |

---

## 2. Hukum Baku Tipografi, Spasi, dan Warna

### 2.1 Hirarki Tipografi
- Skala Kontras: Rasio antara ukuran judul utama terhadap teks tubuh minimal 4:1 pada desktop.
- Display Type: Huruf display dirapatkan (*tracking* -0.02 hingga -0.05em) dengan *line-height* ketat (0.85 hingga 1.05).
- Teks Tubuh: Ukuran 16 hingga 20px dengan *line-height* 1.45 hingga 1.6, panjang baris 45 hingga 75 karakter per baris.
- Batasan Skala: Maksimal 5 tingkatan ukuran teks dalam satu halaman penuh. Rata kiri sebagai standar; hindari perataan tengah kecuali untuk satu elemen fokus tunggal.

### 2.2 Tata Ruang & Bingkai (The Frame)
- Margin Luar Simetris: Pasangan margin kiri dan kanan wajib identik di setiap resolusi layar (16 hingga 32px pada mobile; terpusat pada container desktop).
- Larangan Bidang Kosong Berat Sebelah: Jika teks berada di paruh kiri, paruh kanan wajib diimbangi dengan visual, data, atau daftar pendukung.
- Jarak Antar-Bagian: Pemisah antarseksi pada desktop berkisar antara 120 hingga 240px agar setiap pesan memiliki ruang bernapas yang cukup.

### 2.3 Prinsip Warna
- Aturan 60-30-10 Sederhana: 1 warna dasar dominan, 1 warna tinta kontras tinggi, dan 1 warna aksen untuk elemen interaktif (tombol/tautan utama).
- Kontras Maksimal: Seluruh teks bacaan wajib menggunakan tinta penuh, bukan abu-abu tipis yang memudar.

---

## 3. Tata Letak Layar Aplikasi & Dashboard (App Screens)

Ketika merancang layar kerja (dashboard, admin panel, antarmuka analitik, pengaturan):
1. **Kejujuran Data**: Gunakan angka nyata yang saling mengait logis, bukan angka acak *lorem ipsum*.
2. **Ketenangan Panel**: Hindari kartu berwarna-warni; gunakan batas permukaan bernada netral (*subtle surface tones*).
3. **Penyelarasan Tabular**: Seluruh tabel data keuangan dan metrik wajib menggunakan font *monospace* angka atau `font-variant-numeric: tabular-nums`.
4. **Alokasi Warna untuk Status**: Warna hanya dikeluarkan untuk menandai status operasional (sukses, peringatan, kegagalan) atau tren data, bukan untuk dekorasi bingkai.
5. **Responsivitas Fungsional**: Pada layar ponsel, bilah navigasi kompleks wajib melipat rapi tanpa mengorbankan akses menu kerja utama.
