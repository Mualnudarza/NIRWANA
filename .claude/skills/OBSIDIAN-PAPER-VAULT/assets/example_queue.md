# PAPER_QUEUE.md — example

Progress tracker for batch note-writing. Lives in the vault so a large backlog survives
across sessions. Markers: [DONE] done · [IN-PROGRESS] in progress · [PENDING] pending · [SKIPPED] skipped.

**Batch size**: 5 subagents × 5–6 papers. Update this file after each batch, before starting
the next.

## Status

| | Papers |
|---|---|
| [DONE] Completed | 12 |
| [IN-PROGRESS] In progress | 5 |
| [PENDING] Pending | 8 |
| [SKIPPED] Skipped | 2 |
| **Total** | **27** |

## Batch 1 — Clinical reasoning ([DONE] done 2026-01-18)

| | Source text | Note |
|---|---|---|
| [DONE] | `triage_reader_study.txt` | `Synthetic triage reader study.md` |
| [DONE] | `cost_aware_agent.txt` | `Cost-aware diagnostic agent.md` |
| [DONE] | `simulated_clinic_bench.txt` | `Simulated clinic benchmark.md` |
| [SKIPPED] | `triage_reader_study_supplement.txt` | supplement to row 1 — no separate note |

## Batch 2 — Evaluation methodology ([IN-PROGRESS] running)

| | Source text | Note |
|---|---|---|
| [IN-PROGRESS] | `rubric_agreement.txt` | `Rubric agreement across raters.md` |
| [PENDING] | `judge_calibration.txt` | `LLM-as-judge calibration.md` |
| [PENDING] | `benchmark_contamination.txt` | `Benchmark contamination.md` |

## Batch 3 — Deployment ([PENDING] pending)

| | Source text | Note |
|---|---|---|
| [PENDING] | `silent_trial.txt` | `Silent-mode deployment trial.md` |
| [SKIPPED] | `slides_overview.txt` | slide deck, not a paper |

## Concept extraction log

- 2026-01-20: 12 notes reached → extracted `Sequential decision-making`,
  `LLM co-pilot in medicine`, `Uncertainty and hallucination` (all Seedling, awaiting the reader's edits)
- Next pass at ~20 notes

## Notes

- `benchmark_contamination.pdf` is a scan; extraction is thin. Re-extract with more pages or
  check the source before writing the note.
