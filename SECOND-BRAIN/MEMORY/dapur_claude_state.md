---
name: dapur_claude_state
description: "Status operasional, metrik arsitektur, dan ringkasan ekosistem Claude Cowork MUALNURDARZA"
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.333Z
---

# STATUS OPERASIONAL EKOSISTEM MUALNURDARZA

Dokumen ringkasan status kanonikal lingkungan operasional Claude Cowork dan Claude Code CLI pada vault `MUALNURDARZA` per November 2026.

## 1. Lapisan Lingkungan (Runtime Layers)
- **Host GUI**: Windows 11 Home Single Language (Build 10.0.26200), Claude Desktop App & Claude Code CLI.
- **Model Context Protocol (MCP)**: 13 server terdaftar di `ARCHITECTURE/MCP-REGISTRY.md` (`workspace`, `cowork`, `scheduled-tasks`, `session_info`, `plugins`, `exa`, `canva`, `excalidraw-app-demo`, `mermaid-chart`, `gridcraft`, `gridcraft-live`, `wordcraft`, `wordcraft-live`; ditambah `rea` berstatus `CONFIGURED`).
- **Sandbox VM**: Linux MicroVM Ubuntu 22.04.5 LTS dengan ID sesi dinamis `/sessions/<session-id>/mnt/MUALNURDARZA/`.

## 2. Struktur Agen (10 Agen MUALNURDARZA)
- **Pusat / Single Front Door**: `ORKESTRATOR` (Chief of Staff & Quality Gate).
- **Direktorat I (Bisnis & Pengetahuan - Karpathy BA)**: `ANALIS`, `KURATOR`.
- **Direktorat II (Teknologi & Rekayasa - Karpathy Tech)**: `PEREKAYASA`, `PERANCANG`.
- **Direktorat III (Mutu & Keamanan - Karpathy Tech)**: `AUDITOR`, `PENGUJI`.
- **Direktorat IV (Konten & Media - Karpathy BA)**: `PENYUSUN`, `VISUALISATOR`, `SUTRADARA`.

## 3. Isolasi Akses & Junction Runtime
- **Vault-Only Isolation (ADR-004)**: Agen di dalam `MUALNURDARZA` dilarang membaca atau menulis jalur eksternal di luar `E:\WORKSPACE\MUALNURDARZA` kecuali jalur eksternal disebutkan eksplisit oleh pengguna dalam sesi aktif (`SCRIPTS/VAULT-ISOLATION-HOOK.py`).
- **Junction CLI Terpisah**: `C:\Users\DARWANZA\.claude` mengarah ke `E:\WORKSPACE\.system-claude\CLI`, dengan junction selektif untuk `agents` dan `skills/*` dari vault.
- **Staging Deliverables**: Luaran tanpa folder tujuan spesifik disimpan ke `DELIVERABLES/TEMPORARY/`.
- **Keamanan Skill**: Modul `SKILL-INSPECTOR` memakai NVIDIA SkillSpector v2.12.0 di `TOOLS/SKILL-SPECTOR/`.

## 4. Otomasi Berkala (Scheduled Tasks)
- **Task**: `daily-vault-sync` (`0 0 * * *`, 00:00 WIB).
- **Engine**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` (mode report-only + triage 3 tingkat, menulis laporan ke `SECOND-BRAIN/LOGS/SYNC-YYYYMMDD.md`).

**Why:** Menyediakan satu acuan ringkas status operasional vault tanpa bergantung pada ID sesi statis atau jalur proyek eksternal.
**How to apply:** Rujuk `ARCHITECTURE/RUNTIME-INVENTORY.md`, `ARCHITECTURE/SKILL-REGISTRY.md`, dan `ARCHITECTURE/MCP-REGISTRY.md` untuk data inventaris terbaru.
