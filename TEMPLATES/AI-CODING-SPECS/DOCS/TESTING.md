# TESTING STRATEGY AND QUALITY ASSURANCE

Dokumen Penanggung Jawab: PENGUJI & AUDITOR (Direktorat III: Mutu & Keamanan)
Target Pembaca AI: Claude Code, Cursor, Codex, dan seluruh instans agen koding.

---

## 01 Testing Strategy & Pyramid
Sistem mengadopsi piramida pengujian terstandarisasi untuk menjamin kestabilan regresi:

```text
       ▲
      / \     End-to-End (E2E) Tests: Alur kritis pengguna (Login, Pembayaran, Checkout)
     /   \    Perkakas: Playwright
    /─────\
   /       \   Integration Tests: Interaksi antar modul, API handler, & mutasi database
  /         \  Perkakas: Vitest, Supertest
 /───────────\
/             \ Unit Tests: Logika bisnis murni, utilitas, fungsi pembantu, skema Zod
/               \ Perkakas: Vitest
─────────────────
```

## 02 Test File Conventions
- **Lokasi Berkas Uji:** Diletakkan berdampingan dengan berkas sumber atau di dalam folder `__tests__/`.
- **Pola Penamaan:**
  - Unit & Integration Tests: `[NamaModul].test.ts` atau `[NamaKomponen].test.tsx`.
  - End-to-End Tests: `[nama-alur].spec.ts` di direktori `e2e/`.
- **Struktur Blok Pengujian:**
  - Gunakan `describe()` untuk mendefinisikan unit/komponen yang diuji.
  - Gunakan pola penamaan `it("should [ekspektasi perilaku] when [kondisi]")`.
  - Terapkan pola AAA (*Arrange, Act, Assert*) secara eksplisit.

## 03 Quality Gate Thresholds
Sebelum suatu tugas koding dianggap selesai secara tuntas, kode harus memenuhi ambang batas berikut:
- **Unit Tests:** 100% fungsi utilitas murni dan skema validasi wajib memiliki cakupan uji.
- **Critical Paths:** 100% alur otentikasi, transaksi keuangan, dan mutasi data sensitif wajib memiliki pengujian integrasi.
- **Build Status:** Perintah `npm run build` dan `npm run test` wajib keluar dengan kode status 0 (tanpa kegagalan uji atau error tipe TypeScript).

## 04 Mocking Standards
- Lakukan mocking pada layanan eksternal jaringan (contoh: panggilan API Stripe, Resend, atau penyimpanan S3) untuk menjaga kecepatan dan determinisme uji lokal.
- Jangan melakukan mocking pada logika bisnis internal yang sedang diuji.
- Bersihkan seluruh state mock pada blok `afterEach()` untuk mencegah kebocoran state antar pengujian.

## 05 Useful Test Commands
```bash
npm run test              # Menjalankan seluruh rangkaian uji unit dan integrasi
npm run test:watch        # Menjalankan uji dalam mode pengawasan perubahan
npm run test:coverage     # Menghasilkan laporan cakupan pengujian (coverage report)
npm run test:e2e          # Menjalankan pengujian end-to-end via Playwright
npm run test:e2e:ui       # Menjalankan pengujian end-to-end dengan UI interaktif
```
