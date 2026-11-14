---
name: vault_restructuring_v2_state
description: "Status arsitektur MUALNURDARZA V2, pemisahan WORKFLOWS vs ARCHITECTURE, standar WIKI RAG, dan isolasi ADR-004"
metadata:
  node_type: memory
  type: project
  originSessionId: 15b5f235-8803-4919-9483-8792cbceeaa5
  modified: 2026-11-11T00:00:38.892Z
---

Status Arsitektur MUALNURDARZA V2 (ADR-001 s.d. ADR-004):
1. **Direktori `ARCHITECTURE/`**: Menampung 9 berkas kanonikal (`ARSITEKTUR-SISTEM.md`, `RUNTIME-INVENTORY.md`, `AGENT-CATALOG.md`, `SKILL-REGISTRY.md`, `MCP-REGISTRY.md`, `SECURITY-GOVERNANCE.md`, `VAULT-GOVERNANCE.md`, `AUTOMATION-REGISTRY.md`, `ARCHITECTURE-DECISIONS.md`).
2. **Direktori `WORKFLOWS/`**: Menampung 10 SOP operasional 10 Agen (`ATURAN-WIKILINKS.md`, `DUAL-FRAMEWORK-KARPATHY.md`, `KERANGKA-JELAS.md`, `KERANGKA-SPESIFIKASI-AI-CODING.md`, `PEMROSESAN-SECOND-BRAIN.md`, `PIPELINE-RAG.md`, `PROTOKOL-ROLLBACK.md`, `SOP-PEMODELAN-BPMN.md`, `SOP-SPESIFIKASI-SISTEM.md`, `TATA-KELOLA-SISTEM.md`).
3. **Direktori `SECOND-BRAIN/WIKI/`**: Bersih dari stub otomatis kosong; catatan permanen wajib mengikuti `TEMPLATES/TEMPLATE-CATATAN-WIKI-RAG.md`.
4. **Otomasi & Isolasi**: `SCRIPTS/SINKRONISASI-VAULT-HARIAN.py` berjalan dalam mode report-only (`SYNC-YYYYMMDD.md`), dan `SCRIPTS/VAULT-ISOLATION-HOOK.py` menegakkan batas baca/tulis khusus `E:\WORKSPACE\MUALNURDARZA`.

**Why:** Menegakkan pemisahan tegas antara cetak biru sistem (`ARCHITECTURE/`) dan prosedur kerja (`WORKFLOWS/`), menjaga integritas WIKI, dan menutup kebocoran lintas folder.
**How to apply:** Rujuk `ARCHITECTURE/` untuk spesifikasi registri dan `WORKFLOWS/` untuk prosedur kerja operasional.
