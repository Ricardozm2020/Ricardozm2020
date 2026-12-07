"""Render the dual-theme editorial masthead SVGs from shared Atelier Ledger tokens."""
from pathlib import Path

from theme import CARD_RADIUS, FONT_MONO, FONT_SANS, FONT_SERIF, THEMES

ASSETS = Path(__file__).resolve().parents[1] / "assets"

ROLES = [
    ("Applied AI Engineer", True, "-1.0s"),
    ("Personal Agent Builder", False, "-9.0s"),
    ("Agent Infrastructure", False, "-5.0s"),
]


def masthead_svg(t):
    roles_markup = []
    for title, is_first, delay in ROLES:
        cls = "role first" if is_first else "role"
        roles_markup.append(
            f'    <g class="{cls}" style="--delay:{delay};--letters:{len(title)}">'
            f'<text x="74" y="175">{title}</text></g>'
        )

    # Center of the right-panel architectural boundary diagram
    cx, cy = 758, 146

    return f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" width="960" height="248" viewBox="0 0 960 248" role="img" aria-labelledby="title">
  <title id="title">Min Zhou · Applied AI Engineer · Personal Agent Builder · Agent Infrastructure</title>
  <defs>
    <clipPath id="card-clip">
      <rect x="1" y="1" width="958" height="246" rx="{CARD_RADIUS - 0.5}"/>
    </clipPath>
    <pattern id="draft-grid" width="22" height="22" patternUnits="userSpaceOnUse">
      <circle cx="11" cy="11" r="0.9" fill="{t["grid_dot"]}"/>
    </pattern>
  </defs>
  <style>
    .role {{ visibility: hidden; }}
    .first {{ visibility: visible; }}
    @keyframes slot {{
      0%, 33.32% {{ visibility: visible; }}
      33.33%, 100% {{ visibility: hidden; }}
    }}
    @keyframes type {{
      0%, 100% {{ clip-path: inset(-20% 100% -20% 0) fill-box; }}
      25%, 94% {{ clip-path: inset(-20% 0 -20% 0) fill-box; }}
    }}
    @keyframes orbit {{
      from {{ transform: rotate(0deg); }}
      to {{ transform: rotate(360deg); }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.45; }}
      50% {{ opacity: 1; }}
    }}
    @media (prefers-reduced-motion: no-preference) {{
      .role {{ animation: slot 12s steps(1, end) var(--delay) infinite; }}
      .role text {{ animation: type 4s steps(var(--letters), end) -1.0s infinite; }}
      .orbit-arm {{ transform-origin: {cx}px {cy}px; animation: orbit 20s linear infinite; }}
      .pip {{ animation: pulse 3.2s ease-in-out infinite; }}
    }}
    :root:target * {{ animation: none !important; }}
  </style>

  <rect x="0.5" y="0.5" width="959" height="247" rx="{CARD_RADIUS}" fill="{t["surface"]}" stroke="{t["hairline"]}"/>

  <g clip-path="url(#card-clip)">
    <!-- Right-panel drafting dot field -->
    <rect x="556" y="45" width="403" height="202" fill="url(#draft-grid)" opacity="0.65"/>

    <!-- Structural editorial hairlines -->
    <line x1="1" y1="44.5" x2="959" y2="44.5" stroke="{t["hairline"]}"/>
    <line x1="556.5" y1="45" x2="556.5" y2="247" stroke="{t["hairline"]}"/>

    <!-- Top uppercase mono index bar -->
    <circle class="pip" cx="44" cy="23" r="3" fill="{t["seal"]}"/>
    <text x="57" y="27" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.7" fill="{t["ink_subtle"]}">INDEPENDENT BUILDER · AGENT SYSTEMS</text>
    <text x="918" y="27" text-anchor="end" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.5" fill="{t["ink_subtle"]}">PERSONAL AGENTS / INFRA</text>

    <!-- Left editorial typography column -->
    <text x="42" y="128" font-family="{FONT_SERIF}" font-size="68" font-weight="400" letter-spacing="-1.8" fill="{t["ink"]}">Min Zhou</text>
    <line x1="44" y1="169" x2="64" y2="169" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round"/>
    <g font-family="{FONT_MONO}" font-size="19" font-weight="500" fill="{t["accent"]}">
{chr(10).join(roles_markup)}
    </g>
    <text x="44" y="216" font-family="{FONT_SANS}" font-size="13.5" fill="{t["ink_muted"]}">Memory · Context Gateways · Local-First Systems</text>

    <!-- Right architectural context-gateway motif -->
    <g fill="none">
      <!-- Subtle drafting crosshairs -->
      <line x1="{cx - 122}" y1="{cy}" x2="{cx + 122}" y2="{cy}" stroke="{t["hairline"]}" stroke-dasharray="2 5"/>
      <line x1="{cx}" y1="{cy - 86}" x2="{cx}" y2="{cy + 86}" stroke="{t["hairline"]}" stroke-dasharray="2 5"/>

      <!-- Outer drafting ring and middle boundary ring -->
      <circle cx="{cx}" cy="{cy}" r="72" stroke="{t["hairline_strong"]}" stroke-width="1" stroke-dasharray="3 5"/>
      <circle cx="{cx}" cy="{cy}" r="48" stroke="{t["hairline"]}" stroke-width="1"/>

      <!-- Selective context-gateway arc (mineral sage) -->
      <path d="M {cx - 34:.1f} {cy - 34:.1f} A 48 48 0 1 1 {cx - 46:.1f} {cy + 14:.1f}" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round"/>

      <!-- Orthogonal/radial delegation leaders -->
      <path d="M {cx + 34} {cy - 34} L {cx + 68} {cy - 54} L {cx + 98} {cy - 54}" stroke="{t["hairline_strong"]}" stroke-width="1.1"/>
      <path d="M {cx + 46} {cy + 14} L {cx + 82} {cy + 36} L {cx + 104} {cy + 36}" stroke="{t["hairline_strong"]}" stroke-width="1.1"/>
      <path d="M {cx - 34} {cy - 34} L {cx - 72} {cy - 52} L {cx - 96} {cy - 52}" stroke="{t["hairline_strong"]}" stroke-width="1.1"/>

      <!-- Local boundary stop vector (secrets stay inside) -->
      <path d="M {cx - 41} {cy + 25} L {cx - 66} {cy + 40}" stroke="{t["seal"]}" stroke-width="1.2" stroke-dasharray="3 3"/>
      <line x1="{cx - 71}" y1="{cy + 33}" x2="{cx - 61}" y2="{cy + 47}" stroke="{t["seal"]}" stroke-width="1.6" stroke-linecap="round"/>

      <!-- Inner personal-memory core -->
      <circle cx="{cx}" cy="{cy}" r="22" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.2"/>
      <circle cx="{cx}" cy="{cy}" r="6.5" fill="{t["accent"]}"/>
      <circle cx="{cx}" cy="{cy}" r="2.2" fill="{t["surface"]}"/>

      <!-- Peripheral agent nodes -->
      <circle cx="{cx + 104}" cy="{cy - 54}" r="5.5" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="1.3"/>
      <circle cx="{cx + 104}" cy="{cy - 54}" r="1.8" fill="{t["accent"]}"/>

      <rect x="{cx + 104}" y="{cy + 30.5}" width="11" height="11" rx="2.5" fill="{t["surface"]}" stroke="{t["ink_muted"]}" stroke-width="1.2"/>

      <rect x="{cx - 107}" y="{cy - 57.5}" width="11" height="11" rx="2.5" fill="{t["surface"]}" stroke="{t["ink_muted"]}" stroke-width="1.2"/>
      <circle cx="{cx - 101.5}" cy="{cy - 52}" r="1.8" fill="{t["ink_muted"]}"/>
    </g>

    <!-- Quiet orbiting seal bead -->
    <g class="orbit-arm">
      <circle cx="{cx + 72}" cy="{cy}" r="3.2" fill="{t["seal"]}"/>
    </g>

    <!-- Micro architectural plate label -->
    <text x="940" y="233" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" letter-spacing="1.4" fill="{t["ink_subtle"]}">FIG. 01 · CONTEXT BOUNDARY</text>
  </g>
</svg>
'''


def write_mastheads():
    for name, theme in THEMES.items():
        (ASSETS / f"masthead-{name}.svg").write_text(masthead_svg(theme), encoding="utf-8")


if __name__ == "__main__":
    write_mastheads()
    print("Generated assets/masthead-light.svg and assets/masthead-dark.svg")
