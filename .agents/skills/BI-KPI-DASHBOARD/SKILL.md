---
name: "BI-KPI-DASHBOARD"
description: Perancangan kerangka Business Intelligence, pemodelan data mart/DW, definisi kamus metrik KPI, dan spesifikasi arsitektur dashboard analitik eksekutif.
---

# SKILL: BUSINESS INTELLIGENCE & KPI DASHBOARD ARCHITECTURE

## Tujuan
Menyusun arsitektur analitik data bisnis, mulai dari standarisasi metrik kunci kinerja (KPI), rancangan dimensi dan fakta, hingga spesifikasi tata letak dashboard manajemen.

## Kerangka Kerja Analitik

### 1. Kamus Metrik & Definisi KPI (Metric Dictionary)
Untuk setiap metrik yang dirancang, wajib mendefinisikan:
- **Nama Metrik**: Istilah baku tanpa ambiguitas (misal: Customer Churn Rate, Gross Profit Margin).
- **Formula Matematis**: Rumus perhitungan eksplisit beserta komponen penyusunnya.
- **Granularitas & Periode**: Harian, Mingguan, Bulanan, YTD (Year-to-Date).
- **Target & Ambang Batas (Threshold)**: Hijau (Optimal), Kuning (Waspada), Merah (Kritis).
- **Data Source**: Tabel sumber atau API asal data.

### 2. Pemodelan Data Analitik (Dimensional Modeling)
- **Fact Tables**: Tabel transaksi/peristiwa bisnis (kuantitas, nilai finansial, durasi waktu).
- **Dimension Tables**: Atribut konteks (Waktu, Pelanggan, Produk, Cabang, Status).
- **Skema Relasi**: Star Schema atau Snowflake Schema.

### 3. Blueprint Visualisasi Dashboard
- **Hierarki Informasi**:
  - Baris 1: Kartu Ringkasan Eksekutif (Scorecard / Big Number KPIs).
  - Baris 2: Tren Historis & Perbandingan Waktu (Time Series, MoM, YoY).
  - Baris 3: Breakdown Dimensi (Analisis per Kategori / Wilayah / Tim).
  - Baris 4: Tabel Detail Transaksi dengan Filter & Drill-down.
- **Rekomendasi Chart**: Hindari chart yang membingungkan; gunakan bar chart, line chart, dan water-fall chart untuk varians.
