# DESIGN SYSTEM: MONOCHROME

An archival, typographic deck operating strictly in black ink on aged ivory paper. Built for deep strategic white papers, academic synthesis, and intellectual rigor.

---

## 1. Core Philosophy

- **Zero Chromatic Distraction**: No primary colors, no accent badges, no neon highlights. All hierarchy is communicated through type weight, scale, italics, letter-spacing, and rule weight.
- **Archival Warmth**: Pure black (`#000000`) on harsh white (`#ffffff`) is avoided in favor of dense charcoal black (`#0A0A0A`) against warm, unbleached book paper (`#FAFADF`).
- **Precision Ledger Lines**: Hairline rules (`0.5px` to `1px`) organize tabular and analytical data with the precision of a Swiss ledger or legal gazette.

---

## 2. Color Tokens

### Backgrounds
- `--bg`: `#FAFADF` (Warm unbleached archival paper).
- `--bg-subtle`: `#F0F0D0` (Muted panel tint for card containers).
- `--bg-contrast`: `#111111` (Deep black inversion surface for emphasis slides).

### Ink Tokens
- `--ink`: `#0A0A0A` (Primary charcoal black text and rules).
- `--ink-muted`: `#4A4A4A` (Subordinate paragraphs, secondary data).
- `--ink-faint`: `#8A8A8A` (Hairlines, folios, footnotes).
- `--ink-inverted`: `#FAFADF` (Ivory text when rendered on `--bg-contrast`).

---

## 3. Typographic Hierarchy

### Font Families
- **Geometric Sans**: `'Jost', -apple-system, sans-serif` (Weights 200, 300, 400, 600. Clean, architectural, expansive tracking).
- **Literary Serif**: `'Lora', Georgia, serif` (Weights 400, 500, italic. Bookish, balanced rhythm).
- **Tabular Mono**: `'Space Mono', monospace` (For ledger codes, dates, and metric identifiers).

### Scale & Ratios
- **Display Folio**: Clamp(3.5rem, 6vw, 5.5rem), Jost weight 200, `letter-spacing: -0.03em`.
- **Primary Header**: Clamp(2.2rem, 3.5vw, 3.2rem), Jost weight 300.
- **Section Accent**: Lora Italic weight 400, providing an organic counterpoint to Jost's geometric strictness.
- **Data Callouts**: Large hairline numerals paired with uppercase tracked mono labels.

---

## 4. Key Architectural Components

1. **Cover Folio**: Asymmetrical title placement with catalog classification data in monospace.
2. **Double-Rule Dividers**: Classic editorial framing using parallel 1px lines separated by 3px.
3. **Ledger Tables**: High-density numerical tables with zero vertical rules and subtle horizontal guides.
4. **Archival Citations**: Small footnotes aligned to base margins with precise bibliographic notation.
5. **Inverted Breakouts**: Deep charcoal black full-bleed slides for pivotal strategic turns.

---

## 5. Technical Specifications

- **Model**: Fluid viewport architecture (`100vw` / `100vh`) with responsive typography scaling via CSS `clamp()`.
- **Navigation**: Built-in keyboard event listeners (Arrow keys, Spacebar) with active slide state toggling.
- **Print Optimization**: High-fidelity monochrome output suitable for archival black-and-white laser printing and PDF distribution.
