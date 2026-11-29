---
disable-model-invocation: true
name: "WEB-ARTIFACTS-BUILDER"
description: Membangun prototipe aplikasi web interaktif satu berkas menggunakan React, Tailwind CSS, Lucide icons, dan pola komponen shadcn/ui.
---

# SKILL: WEB ARTIFACTS BUILDER (REACT + TAILWIND + SHADCN)

## Tujuan
Membuat prototipe antarmuka web yang hidup, responsif, dan interaktif langsung di dalam Claude Artifacts atau berkas statis siap pakai.

## Prinsip Desain & Arsitektur
1. **Single-File Component**:
   - Seluruh logika state, styling Tailwind, dan elemen UI berada dalam satu berkas mandiri.
   - Gunakan `export default function App() { ... }`.
2. **State Management Lokal**:
   - Gunakan `useState`, `useReducer`, dan `useMemo`. Dilarang menggunakan `localStorage`/`sessionStorage` yang memicu kegagalan sandbox.
3. **Pola Desain Modern**:
   - Terapkan estetika modern, kontras tajam, tipografi bersih, dan palet warna selaras (hindari warna abu-abu generik default).
   - Manfaatkan ikon dari `lucide-react`.
4. **Interaktivitas Nyata**:
   - Berikan dummy data realistis, filter fungsional, modal dialog interaktif, dan animasi transisi halus.
