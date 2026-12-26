"""Generate the four-step "how I work" figure for the GitHub profile."""
from pathlib import Path

from theme import FONT_MONO, FONT_SANS, THEMES

ASSETS = Path(__file__).resolve().parents[1] / "assets"

# (title, two short lines of detail)
STEPS = [
    ("Business need", ("Start with the people", "who own the process")),
    ("AI fit", ("Split the work between", "model, code and people")),
    ("Live system", ("Build it into products", "already in use")),
    ("Team adoption", ("Train people to work", "with AI themselves")),
]
FOCUS = 1  # The one step marked in vermilion


def marker(t, i, x, y):
    focus = i == FOCUS
    fill = t['accent'] if focus else t['canvas']
    stroke = t['accent'] if focus else t['ink_muted']
    return f'<circle cx="{x}" cy="{y}" r="8" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'


def text(t, i, x, y, title_size, detail_size, details):
    title, _ = STEPS[i]
    lines = ''.join(
        f'<text x="{x}" y="{y + 29 + n*(detail_size + 7)}" font-size="{detail_size}" '
        f'fill="{t["ink_muted"]}">{line}</text>' for n, line in enumerate(details))
    return (f'<text x="{x}" y="{y}" font-size="{title_size}" fill="{t["ink"]}">{title}</text>{lines}')


def approach_svg(t, small):
    parts = []
    if small:
        width, height, top, gap = 500, 350, 62, 82
        parts.append(f'<path d="M11 {top}V{top + 3*gap}" stroke="{t["hairline"]}" stroke-width="2"/>')
        for i, (_, details) in enumerate(STEPS):
            y = top + i*gap
            parts += [marker(t, i, 11, y), text(t, i, 40, y + 8, 23, 18, (' '.join(details),))]
    else:
        width, height, gap = 960, 190, 244
        parts.append(f'<path d="M11 66H{11 + 3*gap}" stroke="{t["hairline"]}" stroke-width="2"/>')
        for i, (_, details) in enumerate(STEPS):
            x = 11 + i*gap
            parts += [marker(t, i, x, 66), text(t, i, x - 8, 114, 25, 19, details)]
    body = '\n    '.join(parts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <text x="3" y="24" font-family="{FONT_MONO}" font-size="16" letter-spacing="1.8" fill="{t['ink_subtle']}">HOW I WORK</text>
  <g font-family="{FONT_SANS}">
    {body}
  </g>
</svg>
"""


if __name__ == '__main__':
    for mode, theme in THEMES.items():
        for small in (False, True):
            suffix = '-small' if small else ''
            (ASSETS / f'approach-{mode}{suffix}.svg').write_text(approach_svg(theme, small))
