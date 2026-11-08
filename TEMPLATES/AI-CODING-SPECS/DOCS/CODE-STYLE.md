# CODE STYLE AND CONVENTIONS

Dokumen Penanggung Jawab: PEREKAYASA (Direktorat II: Teknologi & Rekayasa)
Target Pembaca AI: Claude Code, Cursor, Codex, dan seluruh instans agen koding.

---

## 01 General Principles
1. **Kejelasan di Atas Kepintaran (Clarity Over Cleverness)**: Tulis kode yang mudah dibaca oleh pengembang lain dan model bahasa. Hindari sintaks tersembunyi yang sulit dilacak.
2. **Kering Ringkas (YAGNI & DRY Terukur)**: Jangan membangun lapisan abstraksi untuk fungsionalitas yang belum diminta. Hindari factory kompleks jika fungsi sederhana sudah mencukupi.
3. **Ketik Ketat (Strict Typing)**: Seluruh berkas wajib menggunakan TypeScript murni tanpa penggunaan tipe `any`. Jika tipe dinamis diperlukan, gunakan `unknown` disertai *type narrowing*.

## 02 Naming Conventions
- **Berkas Komponen React:** PascalCase, contoh: `UserProfileCard.tsx`, `NavigationHeader.tsx`.
- **Berkas Utilitas & Hooks:** camelCase, diawali kata penjelas atau `use`, contoh: `formatCurrency.ts`, `useDebounce.ts`.
- **Berkas Konfigurasi & Spesifikasi:** UPPERCASE atau kebab-case sesuai konvensi platform, contoh: `CLAUDE.md`, `tailwind.config.ts`.
- **Variabel & Fungsi:** camelCase, nama deskriptif tanpa singkatan arbitrer, contoh: `fetchTransactionHistory()`, `isActiveUser`.
- **Konstanta Global / Enum:** UPPER_SNAKE_CASE, contoh: `MAX_RETRY_COUNT`, `DEFAULT_PAGE_SIZE`.
- **Tipe & Antarmuka (Interface):** PascalCase, dilarang menggunakan awalan `I` (contoh salah: `IUser`, contoh benar: `UserAccount`, `TransactionPayload`).

## 03 React & Component Guidelines
- Gunakan komponen fungsional (*functional components*) secara eksklusif. Komponen berbasis kelas dilarang keras.
- Wajib mengekstrak prop antarmuka ke dalam `interface` atau `type` terpisah di atas definisi komponen.
- Hindari *prop drilling* lebih dari 2 tingkat; manfaatkan komposisi komponen atau state management lokal.
- Setiap komponen yang menangani data asinkron wajib memiliki representasi eksplisit untuk 4 status:
  1. Status Awal (Idle)
  2. Status Memuat (Loading / Skeleton)
  3. Status Kosong (Empty State dengan instruksi jelas)
  4. Status Kesalahan (Error State dengan aksi pemulihan)

## 04 Import Ordering
Urutan blok impor wajib dipisahkan dengan satu baris kosong:
1. Pustaka inti eksternal (contoh: `react`, `next`, pustaka npm fundamental).
2. Komponen antarmuka lokal (contoh: `@/components/ui/*`).
3. Utilitas, konfigurasi, dan hooks (contoh: `@/lib/*`, `@/hooks/*`).
4. Tipe TypeScript (contoh: `import type { UserProfile } from "@/types"`).

## 05 Linting and Formatting
- Indentasi: 2 spasi (bukan tab).
- Titik koma (Semicolons): Wajib digunakan di akhir pernyataan.
- Tanda Petik: Petik ganda (`"..."`) untuk JSX atribut, petik ganda atau tunggal konsisten untuk string TypeScript.
- Pembatasan Panjang Baris: Maksimal 100-120 karakter per baris.
