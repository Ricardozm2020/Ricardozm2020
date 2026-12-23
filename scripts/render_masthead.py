"""Generate the responsive trefoil masthead for the GitHub profile."""
from math import sin, cos, tau
from pathlib import Path

from theme import DISPLAY_WEIGHT, FONT_MONO, FONT_SANS, THEMES

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def knot():
    # Layer opaque cross sections by depth to preserve the over/under crossings.
    rings = []
    for i in range(108):
        t = tau*i/108
        x = 57*(sin(t)+2*sin(2*t))
        y = 51*(cos(t)-2*cos(2*t))
        z = -sin(3*t)
        rings.append((z, f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{34+z*5:.1f}" '
                         f'style="animation-delay:{i/6-18:.2f}s"/>'))
    return '\n'.join(r for _, r in sorted(rings))


def masthead_svg(t, small, still):
    width, height = (500, 225) if small else (960, 255)
    transform = 'translate(406 79) scale(.385)' if small else 'translate(812 120) scale(.59)'
    size = 65 if small else 95
    label = 'APPLIED AI ENGINEER'
    roles = 'Personal Agent Builder · Agent Infrastructure'
    topics = 'Memory · Context Gateways · Local-First Systems'
    motion = '' if still else f"""
    @media (prefers-reduced-motion:no-preference) {{
      circle {{ animation:pass 18s linear infinite }}
      @keyframes pass {{ 0%,16%,100% {{ fill:{t['canvas']} }} 8% {{ fill:{t['accent']} }} }}
    }}"""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
  <style>
    circle {{ fill:{t['canvas']};stroke:{t['ink_muted']};stroke-width:1.9 }}{motion}
  </style>
  <g transform="{transform} rotate(22)">{knot()}</g>
  <text x="3" y="{36 if small else 38}" font-family="{FONT_MONO}" font-size="16" letter-spacing="1.8" fill="{t['accent']}">{label}</text>
  <text x="0" y="{119 if small else 142}" font-family="{FONT_SANS}" font-size="{size}" font-weight="{DISPLAY_WEIGHT}" letter-spacing="-.045em" fill="{t['ink']}">Min Zhou</text>
  <g font-family="{FONT_SANS}">
    <text x="3" y="{172 if small else 192}" font-size="{21 if small else 26}" fill="{t['ink']}">{roles}</text>
    <text x="3" y="{205 if small else 229}" font-size="{18 if small else 21}" fill="{t['ink_muted']}">{topics}</text>
  </g>
</svg>
"""


if __name__ == '__main__':
    for mode, theme in THEMES.items():
        for small in (False, True):
            for still in (False, True):
                suffix = ('-small' if small else '') + ('-still' if still else '')
                path = ASSETS / f'masthead-{mode}{suffix}.svg'
                path.write_text(masthead_svg(theme, small, still))
