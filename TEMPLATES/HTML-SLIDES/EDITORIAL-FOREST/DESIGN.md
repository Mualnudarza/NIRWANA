# DESIGN SYSTEM: EDITORIAL FOREST

A literary, archival presentation template inspired by mid-century quarterly journals, natural history monographs, and private press typography.

---

## 1. Core Philosophy

- **Quiet Authority**: Replaces loud corporate gradients and oversaturated blues with the calm dignity of deep forest greens, unbleached linen, and warm terracotta.
- **Typographic Primacy**: Content is treated as serious prose. Generous margins, historical serif cuts, and classical proportions elevate briefings into monographs.
- **Materiality**: Colors and borders evoke tactile physical media—heavy paper stocks, archival binding, and debossed letterpress rules.

---

## 2. Color Palette & Surface Tokens

### Surfaces
- `--c-dark`: `#1F2E2B` (Deep evergreen pine. Used for cover, impact moments, metrics, and closing).
- `--c-light`: `#F4EFEB` (Woven cream linen. Default high-readability page surface).
- `--c-tan`: `#DDD3C4` (Warm archival parchment. Used for foundational sections and structural cards).
- `--c-tan-light`: `#EBE5DC` (Muted paper tint for inset cards and secondary highlights).

### Accent Tokens
- `--c-accent`: `#A26B56` (Warm terracotta/leather. Primary accent for tags, numerals, and rules).
- `--c-accent-dark`: `#7A4B3A` (Deep sienna for high-contrast subheaders on light surfaces).

### Text Tokens
- `--c-text-dark`: `#1F2E2B` (Body text on light surfaces).
- `--c-text-light`: `#F4EFEB` (Body text on dark surfaces).
- `--c-text-muted-dark`: `#5C6A66` (Muted commentary on light surfaces).
- `--c-text-muted-light`: `#B8C2BF` (Muted commentary on dark surfaces).

---

## 3. Typographic Hierarchy

### Font Families
- **Display**: `'Cinzel', serif` (Roman lapidary capitals, authoritative, restrained).
- **Primary Serif**: `'Cormorant Garamond', Georgia, serif` (Bookish, elegant, high-contrast italics).
- **Functional Sans**: `'Plus Jakarta Sans', system-ui, sans-serif` (Clean, geometric, modern legibility).

### Scale & Tracking
- **Cover Title**: 58px Cinzel, `line-height: 1.15`, `font-weight: 400`.
- **Slide Title**: 42px Cinzel, `line-height: 1.1`, `letter-spacing: 0.05em`.
- **Section Heading**: 44px Cormorant Garamond, `line-height: 1.2`, `font-weight: 600`.
- **Category Super-header**: 14px Plus Jakarta Sans, `letter-spacing: 0.2em`, uppercase, terracotta.
- **Pullquote**: 48px Cormorant Garamond italic, `line-height: 1.35`.
- **Body Prose**: 16px Plus Jakarta Sans, `line-height: 1.8`, `--c-text-muted-dark`.

---

## 4. Layout Archetypes

1. **Cover / Monograph**: Split 50/50 canvas with left-aligned typographic title and right-hand classical archway illustration frame.
2. **Table of Contents**: Minimal numbered editorial list with Roman numerals, uppercase titles, and explanatory summaries.
3. **Split Narrative**: Editorial thesis on left, framed "Guiding Principle" parchment callout card on right.
4. **Three Pillars**: Triptych layout with top terracotta rules, large serif sequence numbers, and tonal footing indicators.
5. **Empirical Evidence**: Dark forest backdrop with thin border cells, 96px serif metrics, and high-readability commentary.
6. **Pullquote**: Generous white space framing an oversized quotation mark and high-contrast editorial italic statement.
7. **Phased Chronology**: 4-column horizontal roadmap connected by an underlying 1px horizon line.
8. **Archival Colophon / Closing**: Framed double-line closure acknowledging contributors and vault location.

---

## 5. Technical Specifications

- **Runtime**: `<deck-stage>` web component custom element (`./deck-stage.js`).
- **Canvas Resolution**: Fixed 1920x1080 CSS canvas auto-scaled to viewport with letterboxing.
- **Export Target**: Print CSS integrated for clean 1-slide-per-page vector PDF generation.
