# Vermilion Seal

The visual system for this profile: neutral ink on GitHub's own background, one vermilion mark, and large light type. It should read like a business card with a seal on it.

The values in use live in [`scripts/theme.py`](scripts/theme.py). Change a colour there and in the table below in the same commit.

## Principles

1. **One colour.** Everything is black, white or grey except vermilion, which marks what to look at first.
2. **Size before weight.** Large text is light. Hierarchy comes from scale and space.
3. **Sit on the page.** The canvas matches GitHub in both themes, so the masthead has no frame.
4. **Independent of the work.** Project banners keep their own branding. This system does not borrow from them.

## Colour

| Token | Light | Dark | Use |
|---|---|---|---|
| `canvas` | `#ffffff` | `#0d1117` | GitHub page background, masthead fill |
| `surface` | `#f6f6f6` | `#15191f` | Card fill |
| `surface_strong` | `#e8e8e8` | `#22272e` | Empty tracks |
| `hairline` | `#dcdcdc` | `#30363d` | Card outlines and dividers |
| `ink` | `#1a1a1a` | `#f0f1f3` | Name, dates, totals |
| `ink_muted` | `#525252` | `#b5bac1` | Supporting text, knot outline |
| `ink_subtle` | `#696969` | `#9399a2` | Small labels |
| `accent` | `#c8371b` | `#ff7f61` | The vermilion mark |

- **Vermilion** is for the role label, the “AI fit” step in the how-I-work figure, the contribution total, the pulse travelling through the knot, the beacons on active days, the snake’s head and the activity card icons. Never use it as a background or for body text.
- **Activity** uses a five-step neutral ramp (`levels`). In light mode busier days are darker, in dark mode they are lighter.
- **Contrast:** all text tokens keep at least 4.5:1 against both `canvas` and `surface`.
- **Language colours** are the only exception to the one-colour rule, and only inside the language card.

## Type

SVGs shown as images on GitHub cannot load web fonts, so both families are system stacks.

| Role | Family | Weight | Use |
|---|---|---|---|
| Display | Sans | 300 | Name, dates, large totals. Tight tracking |
| Text | Sans | 400 | Roles, topics, row labels |
| Emphasis | Sans | 600 | The contribution total in vermilion |
| Label | Mono | 400–500 | Uppercase, wide tracking, one short line |
| Data | Mono | 400–600 | Counts, percentages, date ranges |

- Use weight 300 only at display sizes. Small light text is hard to read.
- No serif faces.

## Shape and motion

- Cards have a 6px radius and a 1px hairline. No shadows, gradients or glows.
- The trefoil knot is the personal mark. It appears once, in the masthead.
- Motion is slow and carries only the accent. Every animated image has a still version for `prefers-reduced-motion`.

## SVG rules

1. Set `width`, `height` and a matching `viewBox` on the root element.
2. Ship light and dark files and switch them with `<picture>`.
3. The masthead and the how-I-work figure also have a small layout for screens up to 600px wide.
4. Give every README image useful `alt` text.
