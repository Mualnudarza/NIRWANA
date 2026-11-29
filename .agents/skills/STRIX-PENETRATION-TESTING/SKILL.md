---
disable-model-invocation: true
name: "STRIX-PENETRATION-TESTING"
description: Audit dan uji penetrasi keamanan dinamis (penetration testing) aplikasi web, API, atau basis kode menggunakan Strix AI Agent di atas Docker dengan validasi eksploitasi nyata (PoC).
---

# STRIX PENETRATION TESTING — Autonomous AI Security Audit

Gunakan skill ini ketika pengguna meminta untuk menguji keamanan aplikasi web, melakukan pentest, mengaudit celah kerentanan kode, atau memeriksa kepatuhan standar OWASP Top 10 (seperti SQL Injection, Broken Access Control, IDOR, SSRF, JWT forgery, dan kebocoran otentikasi) menggunakan Strix.

---

## 1. Lokasi Eksekusi & Biner Resmi

Gunakan jalur proyek eksternal yang disebutkan secara eksplisit oleh pengguna pada sesi aktif untuk mengakses biner mandiri Strix (`<PATH-STRIX-LAB>\strix.exe`) beserta direktori laporan kerjanya (`<PATH-STRIX-LAB>\`).

Dilarang mengakses direktori eksternal di luar `E:\WORKSPACE\MUALNURDARZA` tanpa penyebutan eksplisit oleh pengguna.

---

## 2. Prasyarat Sistem

1. **Docker Desktop Aktif**: Mesin Docker harus berjalan di latar belakang (status Engine running).
2. **Kunci API AI (LLM)**: Variabel lingkungan `STRIX_LLM` dan `LLM_API_KEY` (atau `LLM_API_BASE` jika menggunakan custom proxy) harus sudah diatur di sesi terminal atau ditanyakan kepada pengguna jika belum ada.

---

## 3. Alur Perintah Pemindaian (Headless Mode)

Agen WAJIB selalu menggunakan opsi `-n` (*non-interactive/headless*) agar proses tidak terhenti pada antarmuka teks interaktif (TUI), serta menyertakan batas anggaran biaya token (`--max-budget`).

### A. Audit Aplikasi Lokal / Basis Kode (White-Box Testing)
```powershell
cd <PATH-STRIX-LAB>
.\strix.exe -n --target <PATH-TARGET> -m <quick|standard|deep> --max-budget <USD>
```
Contoh pemindaian cepat terhadap target proyek yang disebutkan eksplisit oleh pengguna:
```powershell
.\strix.exe -n --target <PATH-TARGET-PROYEK> -m quick --max-budget 0.50
```

### B. Audit Terarah dengan Instruksi Spesifik
Jika ingin fokus pada kelemahan tertentu (misalnya hak akses data atau otentikasi):
```powershell
.\strix.exe -n --target <PATH-TARGET> -m standard --max-budget 1.00 --instruction "Focus on authentication bypass, token forgery, and broken access control"
```

---

## 4. Struktur Berkas Hasil Audit

Strix menyimpan hasil pemindaian di dalam subfolder berstempel waktu di:
`<PATH-STRIX-LAB>\strix_runs\<NAMA-RUN>\`

Berkas utama yang wajib dibaca oleh agen:
1. `penetration_test_report.md`: Laporan eksekutif naratif menyeluruh.
2. `vulnerabilities/*.md`: Laporan terurai per temuan celah keamanan lengkap dengan bukti konsep (PoC) dan langkah perbaikan.
3. `vulnerabilities.csv`: Ringkasan tabel tingkat risiko, kategori OWASP, dan status eksploitasi.
4. `run.json`: Metadata pemindaian, status penyelesaian, dan biaya token yang terpakai.

---

## 5. Sintesis & Pelaporan ke Pengguna

Setelah pemindaian selesai:
1. Baca berkas `penetration_test_report.md`.
2. Kelompokkan temuan berdasarkan tingkat keparahan (*Critical, High, Medium, Low*).
3. Jelaskan dampak bisnis dan risiko operasional secara membumi.
4. Berikan panduan perbaikan kode konkret (*remediation code*) untuk menutup celah tersebut.
