# DESIGN SYSTEM: NEO-GRID-BOLD

An uncompromising editorial neo-brutalist presentation deck built upon an explicit 12x8 CSS grid frame, high-voltage neon accents, and heavy grotesque typography.

---

## 1. Core Philosophy

- **Structural Transparency**: The underlying grid is not hidden—it is celebrated. Heavy black structural borders (`2px` to `3px`), visible cell intersections, and modular block containment define every slide.
- **Electric Energy**: Pure high-voltage fluorescent yellow (`#E6FF3D`) cuts through deep ink black and stark chalk white, commanding immediate attention during high-stakes product keynotes.
- **Aggressive Typography**: All-caps geometric grotesk titles set tightly, paired with technical monospace labels and metadata badges.

---

## 2. Color Palette & Token Definitions

### Base Surfaces
- `--c-bg`: `#0A0A0A` (Deep void black backdrop).
- `--c-surface`: `#141414` (Dark card container surface).
- `--c-white`: `#FFFFFF` (Pure chalk white for primary typography and inverted panels).
- `--c-card-light`: `#F5F5F5` (High-contrast light panel surface).

### Accent Tokens
- `--c-volt`: `#E6FF3D` (Electric neon chartreuse / volt. High-visibility badge and accent token).
- `--c-border`: `#262626` (Subtle structural grid borders).
- `--c-border-strong`: `#0A0A0A` (Heavy structural borders on light panels).

### Typography Colors
- `--c-text-primary`: `#FFFFFF` (Heading and primary text on dark surfaces).
- `--c-text-secondary`: `#888888` (Muted paragraph text and secondary annotations).
- `--c-text-dark`: `#0A0A0A` (Dark text on light panels).

---

## 3. Typographic System

### Font Stacks
- **Headline / Display**: `'Space Grotesk', system-ui, sans-serif` (Weights 600, 700. Tight tracking, punchy uppercase impact).
- **Body Sans**: `'Inter', system-ui, sans-serif` (Weights 400, 500. Balanced technical clarity).
- **Code / Mono**: `'JetBrains Mono', 'Space Mono', monospace` (For system status, numbers, timestamps, and tags).

### Scale & Weight
- **Keynote Title**: Clamp(3.5rem, 6.5vw, 5.5rem), Space Grotesk 700 uppercase, `letter-spacing: -0.04em`.
- **Card Header**: 24px - 32px Space Grotesk 700.
- **Technical Meta**: 12px - 14px JetBrains Mono uppercase, tracked at `0.1em`.
- **Stat Value**: 72px - 96px Space Grotesk 700, rendered in `--c-volt`.

---

## 4. Layout & Grid Anatomy

- **The 12x8 Fixed Canvas**: Fixed 1920x1080 stage utilizing CSS Grid:
  ```css
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  grid-template-rows: repeat(8, 1fr);
  gap: 12px;
  padding: 40px;
  ```
- **Modular Blocks**: Content lives inside distinct grid cells (`grid-column: span 4;`, `grid-row: span 6;`).
- **Accent Badges**: Inset pill badges with black text on volt yellow backgrounds.
- **Data Ticker**: Running horizontal metrics and status streams along grid boundaries.

---

## 5. Technical Specifications

- **Runtime**: `<deck-stage>` web component (`./deck-stage.js`).
- **Target Audience**: Developer conferences, engineering readouts, breakthrough product launches, and venture keynotes.
- **Responsiveness**: Scale-to-fit letterboxed canvas preserving exact 1920x1080 visual proportions on any display.
