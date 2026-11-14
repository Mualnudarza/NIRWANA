---
name: reference_web_dev_standards
description: Standar pengembangan web statis GitHub Pages dan server-client TALL Stack untuk PEREKAYASA dan PERANCANG
metadata:
  node_type: memory
  type: reference
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:01:26.510Z
---

Standar pengembangan web Direktorat II (`PEREKAYASA` dan `PERANCANG`):
1. **Gerbang Mutlak Pra-Koding**: Wajib melewati wawancara GRILL-ME dan pembekuan spesifikasi The 4 Files Framework dari `TEMPLATES/AI-CODING-SPECS/` sebelum menulis kode.
2. **Web Statis (GitHub Pages / `.github.io`)** — Skill `STATIC-WEB-DEV`:
   - Path URL relatif (`./assets/...`), mobile-first, LCP < 1.2s, form tanpa server, OpenGraph lengkap.
3. **Web Dinamis Server-Client (TALL Stack)** — Skill `TALLSTACK-DEV`:
   - PHP 8.2+ strict typing, Laravel 11/12 MVC + Form Requests, Vite, Livewire v3 (`wire:navigate`, `wire:model.debounce`), Alpine.js untuk UI lokal, Eloquent eager loading anti-N+1, target sentuh mobile >= 44x44px.

Kode sumber fisik proyek web berada di luar vault `MUALNURDARZA` dan hanya diakses apabila jalurnya disebutkan eksplisit oleh pengguna dalam sesi aktif; dokumentasi konseptual diarsipkan di `DELIVERABLES/<NAMA-PROYEK>/`.
