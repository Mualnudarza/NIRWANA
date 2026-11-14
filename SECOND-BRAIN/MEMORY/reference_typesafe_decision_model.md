---
name: reference_typesafe_decision_model
description: Rujukan integrasi TypeSafe System One decision model (typed judgments & truth table) pada ORKESTRATOR untuk perutean tugas 10 agen.
metadata:
  node_type: memory
  type: reference
  originSessionId: f68a6f8b-29ef-46d9-9ab8-e08ade9efd73
  modified: 2026-11-03T06:02:34.571Z
---

Integrasi TypeSafe System One model ke agen ORKESTRATOR MUALNURDARZA untuk perutean tugas dan pemilihan agen secara deterministik tanpa tebakan spekulatif.

**Prinsip Utama:**
- "Judgments as inputs, decisions in truth table": Penilaian state didekonstruksi menjadi variabel atomik (Choice, Noul, Score), keputusan akhir dievaluasi melalui truth table.
- Variabel state perutean: `primary_intent`, `is_underspecified`, `needs_historical_rag`, `risk_level`, `output_target`.
- Rujukan implementasi: `.claude/skills/TYPESAFE-AI/SKILL.md`, `.claude/skills/TASK-ROUTER/SKILL.md`, `WORKFLOWS/PROTOKOL-ROUTING-TASK.md`, dan `ARCHITECTURE/SKILL-REGISTRY.md`.
