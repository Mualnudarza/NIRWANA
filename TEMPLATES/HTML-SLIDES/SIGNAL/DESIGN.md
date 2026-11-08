# DESIGN SYSTEM: SIGNAL

An institutional briefing deck designed for boardrooms, investment committees, and executive councils. Balances academic authority with modern clarity.

---

## 1. Core Philosophy

- **Dual-Surface Balance**: Moves fluently between deep naval dusk (`#1C2644`) for high-gravity thematic framing and warm parchment cream (`#F0ECE3`) for detailed analytical reading.
- **The Golden Ratio of Restraint**: Antique gold (`#C8A870`) is used sparingly—only for primary signals, directional callouts, and active tab indicators.
- **Editorial Legibility**: Combines the timeless gravitas of modern book serif typography with the crisp precision of contemporary geometric interfaces.

---

## 2. Color Palette & Token Definitions

### Dark Navy Surface (The Deep Signal)
- `--bg-navy`: `#1C2644` (Deep Atlantic navy).
- `--navy-surface`: `#243356` (Elevated card container on navy).
- `--navy-border`: `rgba(200, 168, 112, 0.2)` (Faint gold border line).
- `--navy-text`: `#F0ECE3` (Primary cream text).
- `--navy-muted`: `#8E9BB5` (Muted slate commentary).

### Light Cream Surface (The Editorial Reading)
- `--bg-cream`: `#F0ECE3` (Warm archival cream).
- `--cream-surface`: `#FFFFFF` (Pure white card containers).
- `--cream-border`: `rgba(28, 38, 68, 0.12)` (Subtle navy borders).
- `--cream-text`: `#1C2644` (Primary navy text).
- `--cream-muted`: `#687690` (Muted body text).

### Accent Tokens
- `--c-gold`: `#C8A870` (Antique brushed gold accent).
- `--c-gold-bright`: `#DFC085` (Illuminated gold for hover states).
- `--c-gold-faint`: `rgba(200, 168, 112, 0.12)` (Gold background wash for badges).

---

## 3. Typographic System

### Font Stacks
- **Serif Display & Headings**: `'Source Serif 4', Georgia, serif` (Weights 400, 600, 700. Authoritative, literary, balanced rhythm).
- **Interface & Body Sans**: `'DM Sans', system-ui, sans-serif` (Weights 400, 500, 700. Clean, contemporary legibility).
- **Financial & Technical Mono**: `'IBM Plex Mono', monospace` (For figures, tickers, dates, and slide identifiers).

### Scale Hierarchy
- **Executive Title**: Clamp(2.8rem, 4.8vw, 4.2rem), Source Serif 4, `font-weight: 600`.
- **Slide Heading**: Clamp(1.8rem, 2.8vw, 2.6rem), Source Serif 4.
- **Category Supertitle**: 13px DM Sans, uppercase, `letter-spacing: 0.18em`, `--c-gold`.
- **Primary Body**: Clamp(0.95rem, 1.2vw, 1.15rem), DM Sans, `line-height: 1.65`.
- **Data Callouts**: 48px - 64px Source Serif 4 or IBM Plex Mono.

---

## 4. Key Architectural Components

1. **Surface Transition Engine**: Slides seamlessly shift between navy and cream palettes to reset audience focus across major narrative sections.
2. **Executive Summary Matrix**: Multi-card comparative grids with gold category tags and bulleted analytical evidence.
3. **Institutional Quote Blocks**: Large serif statements anchored by antique gold quotation flourishes.
4. **Data Comparison Tables**: Two-tone striped tables with monospace numerical alignment.
5. **Colophon & Signoff**: Dignified closing layout with full metadata, confidentiality notices, and contact channels.

---

## 5. Technical Specifications

- **Model**: Fluid viewport architecture (`100vw` / `100vh`) with responsive scaling.
- **Navigation**: Built-in keyboard navigation (Arrow keys, Spacebar) with visual progress bar and slide counter.
- **Usage Context**: Board meetings, investor updates, strategic committee reports, and institutional white paper presentations.
