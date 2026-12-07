---
version: "1.0"
name: Atelier Ledger — Personal Design System
author: Min Zhou (@Ricardozm2020)
inspiration: "Editorial research-journal aesthetic inspired by Anthropic's quiet paper-and-ink grammar, differentiated through limestone rag paper, mineral pine-sage ink, a restrained sienna seal accent, and architectural drafting linework."
description: "A calm, tactile editorial engineering design language. Built on warm limestone paper in light mode and warm studio charcoal in dark mode, with zero drop shadows, 1px architectural hairlines, serif display authority, uppercase mono index labels, and restrained mineral-sage and sienna-seal accents."

colors:
  light:
    canvas: "#f9f8f4"
    surface: "#f3f1ea"
    surface-strong: "#e7e4da"
    hairline: "#dcd8cc"
    hairline-strong: "#c4bfb0"
    ink: "#161614"
    ink-muted: "#57554f"
    ink-subtle: "#858279"
    accent: "#2d5a4c"
    accent-soft: "#dce8e3"
    seal: "#b85d3b"
    heatmap-0: "#e7e4da"
    heatmap-1: "#c4d7ce"
    heatmap-2: "#8fb8a8"
    heatmap-3: "#4f8774"
    heatmap-4: "#234d40"
  dark:
    canvas: "#141412"
    surface: "#1b1a17"
    surface-strong: "#272521"
    hairline: "#33312b"
    hairline-strong: "#4a473f"
    ink: "#f3f0e7"
    ink-muted: "#a8a397"
    ink-subtle: "#78746a"
    accent: "#7db8a4"
    accent-soft: "#22342e"
    seal: "#d98a63"
    heatmap-0: "#262420"
    heatmap-1: "#263c35"
    heatmap-2: "#365d50"
    heatmap-3: "#548f7b"
    heatmap-4: "#8ac9b4"

typography:
  display-serif:
    fontFamily: "Georgia, 'Times New Roman', serif"
    fontWeight: 400
    letterSpacing: "-0.025em"
    usage: "Masthead name, hero numerals, editorial section statements, and feature dates"
  ui-sans:
    fontFamily: "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
    fontWeight: 400
    usage: "Body prose, card row labels, project summaries, and interactive controls"
  label-mono:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontWeight: 500
    letterSpacing: "0.14em"
    textTransform: uppercase
    usage: "Quiet index kickers, card titles, axis labels, and metadata headers"
  data-mono:
    fontFamily: "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
    fontWeight: 500
    usage: "Tabular numeric values, percentages, date ranges, and technical tags"

rounded:
  cell: "2px"
  bar: "4px"
  control: "8px"
  card: "12px"
  pill: "9999px"

stroke:
  hairline: "1px"
  icon: "1.5px"
  accent-arc: "1.75px"
---

# Atelier Ledger — Design System

## 1. Design Philosophy

**Atelier Ledger** is a quiet, tactile design language for personal software, technical writing, and open-source artifacts. It borrows the printed-journal composure of editorial research labs—warm archival paper, zero drop shadows, generous whitespace, hairline rules, and serif/mono typographic tension—while establishing a distinct personal voice:

- **Limestone rag over yellow oat:** Light surfaces lean slightly drier and cleaner (`#f9f8f4` / `#f3f1ea`) than yellow-ivory paper, pairing naturally with technical diagrams and code blocks.
- **Warm studio charcoal over cold slate:** Dark surfaces (`#141412` / `#1b1a17`) reject blue-black tech clichés and sit comfortably inside dark host surfaces such as GitHub (`#0d1117`).
- **Two restrained printmaker inks:** More than 95% of any surface remains neutral paper and ink. Color enters sparingly through **Mineral Pine-Sage** (`#2d5a4c` light / `#7db8a4` dark) for active signal and data ramps, and a tiny **Sienna Seal** (`#b85d3b` light / `#d98a63` dark) reserved for punctuation—a single status pip, active beacon, or leading cursor.
- **Architectural linework over collage or neon:** Graphic motifs use fine drafting grids, precision concentric arcs, and isometric paper-block models rather than glowing gradients or cluttered badges.

## 2. Color System

### Neutral Surfaces & Ink

| Token | Light | Dark | Role |
|---|---|---|---|
| `canvas` | `#f9f8f4` | `#141412` | Page background / outer frame |
| `surface` | `#f3f1ea` | `#1b1a17` | Primary card fill |
| `surface-strong` | `#e7e4da` | `#272521` | Progress tracks, idle tiles, subtle pills |
| `hairline` | `#dcd8cc` | `#33312b` | 1px card outlines and internal dividers |
| `hairline-strong` | `#c4bfb0` | `#4a473f` | Emphasized structural rules and drafting rings |
| `ink` | `#161614` | `#f3f0e7` | Display serif headings, hero metrics, primary text |
| `ink-muted` | `#57554f` | `#a8a397` | Row labels, descriptions, secondary copy |
| `ink-subtle` | `#858279` | `#78746a` | Uppercase mono kickers, calendar ticks, units |

### Signature Accents & Activity Ramp

| Token | Light | Dark | Role |
|---|---|---|---|
| `accent` | `#2d5a4c` | `#7db8a4` | Primary semantic accent, icons, active highlights |
| `accent-soft` | `#dce8e3` | `#22342e` | Subtle tinted backing for accent chips/halos |
| `seal` | `#b85d3b` | `#d98a63` | Micro-punctuation (<1% area): live dot, beacon, snake head |
| `heatmap-0..4` | `#e7e4da` → `#234d40` | `#262420` → `#8ac9b4` | Five-step mineral-sage activity choropleth |

### Editorial Language Palette (Muted)

Code-language indicators remain immediately recognizable while toned down to harmonize with warm paper and charcoal (no harsh saturated primaries):

- Python `#3f6b8e` · Go `#2e8c96` · TypeScript `#3b6ca8` · JavaScript `#b59a3a` · Rust `#b56c4b` · Shell `#5e8c52` · Swift `#c45d45` · C++ `#a84e6d`

## 3. Typography

- **Display Serif (`Georgia, 'Times New Roman', serif`)**: Used at regular weight (`400`) with tight tracking (`-0.025em`) for the masthead name, hero totals (`549`), and spotlight date ranges (`Nov 08 — Dec 07`). Avoid bolding large display serifs.
- **UI Sans (`-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif`)**: Clean, neutral legibility for metric row labels, short descriptions, and controls.
- **Uppercase Index Mono (`ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`)**: Always uppercase (`10.5px–11.5px`, tracking `1.4px–1.8px`) for card kickers (`GITHUB ACTIVITY`, `LANGUAGES · PUBLIC REPOS`, `CONTRIBUTION LEDGER`, `LAST 30 DAYS`).
- **Tabular Data Mono**: Used for aligned figures, percentages, and technical tags.

## 4. Elevation, Geometry & Motion

- **Zero drop shadows:** Separation relies exclusively on tonal stepping (`canvas` → `surface` → `surface-strong`) and `1px` `hairline` strokes (`x="0.5" y="0.5"` crisp pixel alignment in SVGs).
- **Consistent radii:** Every standalone card uses `rx="12"` (including the masthead). Segmented bars use `rx="4"`; heatmap cells use `rx="2"`.
- **Restrained motion:** Motion is quiet, slow, and architectural (gentle orbital pulse, smooth crawling snake, subtle beacon breathing). Every animated SVG must honor `@media (prefers-reduced-motion: reduce)` and provide a `:root:target` `#still` static fallback.

## 5. SVG Authoring Rules (GitHub Compatibility)

1. Always declare explicit `width`, `height`, and matching `viewBox` on root `<svg>`.
2. Wrap clipped background motifs in `<clipPath>` matching the outer `rx="12"` frame so strokes never bleed outside the card in strict viewers.
3. Rely strictly on cross-platform system font stacks—GitHub strips external font requests inside `<img>` SVGs.
4. Provide both `*-light.svg` and `*-dark.svg` variants consumed via `<picture><source media="(prefers-color-scheme: dark)">`, plus `role="img"` and descriptive `<title>` elements.

## 6. Do's and Don'ts

### Do
- Keep 95%+ of visual area in warm neutral paper/charcoal and sumi/parchment ink.
- Pair regular-weight serif display moments with uppercase tracked mono kickers.
- Separate card columns and headers with `1px` hairlines (`#dcd8cc` / `#33312b`).
- Use `seal` (`#b85d3b` / `#d98a63`) strictly as a tiny focal point, never as a background fill.

### Don't
- Don't add drop shadows, neon glows, or multi-stop purple/cyan gradients.
- Don't mix rounded cards with sharp-cornered masthead banners.
- Don't set index kickers in lowercase or decorate headings with emoji walls.
- Don't introduce extra brand hues beyond `accent`, `seal`, and muted language dots.
