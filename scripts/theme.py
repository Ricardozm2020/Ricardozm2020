"""Shared Vermilion Seal design tokens for all profile SVG generators."""

FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

# Large names, totals and dates are set in FONT_SANS at this weight.
DISPLAY_WEIGHT = 300

CARD_RADIUS = 6

# Muted language colors, used only by the language card.
LANGUAGE_COLORS = {
    "Python": "#417965",
    "Go": "#2e8c96",
    "TypeScript": "#62899e",
    "JavaScript": "#b59a3a",
    "Rust": "#b68a5b",
    "Shell": "#91afa1",
    "Java": "#9c6b3b",
    "Kotlin": "#7a63a8",
    "Swift": "#c45d45",
    "C": "#66645e",
    "C++": "#a84e6d",
    "C#": "#427a4b",
    "Vue": "#478f71",
    "Svelte": "#c45a3b",
    "Jupyter Notebook": "#b86b35",
    "Dockerfile": "#4a6470",
    "Lua": "#45538a",
    "Ruby": "#944248",
    "Makefile": "#6f7a52",
}

THEMES = {
    "light": {
        "canvas": "#ffffff",
        "surface": "#f6f6f6",
        "surface_strong": "#e8e8e8",
        "hairline": "#dcdcdc",
        "ink": "#1a1a1a",
        "ink_muted": "#525252",
        "ink_subtle": "#696969",
        "accent": "#c8371b",
        # Five-step neutral activity ramp, quiet to busy
        "levels": ["#e8e8e8", "#cfcfcf", "#9b9b9b", "#5c5c5c", "#2b2b2b"],
        # Snake: vermilion head, neutral tail
        "snake": ["#c8371b", "#3d3d3d", "#5c5c5c", "#7d7d7d", "#9b9b9b"],
        "eye": "#ffffff",
        # Isometric blocks: idle is (top, west wall, east wall)
        "idle": ("#ececec", "#dedede", "#d0d0d0"),
        "walls": ("#6b6b6b", "#3d3d3d"),
        "beacon": "#c8371b",
    },
    "dark": {
        "canvas": "#0d1117",
        "surface": "#15191f",
        "surface_strong": "#22272e",
        "hairline": "#30363d",
        "ink": "#f0f1f3",
        "ink_muted": "#b5bac1",
        "ink_subtle": "#9399a2",
        "accent": "#ff7f61",
        # Five-step neutral activity ramp, quiet to busy
        "levels": ["#22272e", "#3a4048", "#656c76", "#9aa1ab", "#e2e5e9"],
        # Snake: vermilion head, neutral tail
        "snake": ["#ff7f61", "#c4c9d0", "#9aa1ab", "#7d8590", "#656c76"],
        "eye": "#0d1117",
        # Isometric blocks: idle is (top, west wall, east wall)
        "idle": ("#242a32", "#1c2128", "#171b21"),
        "walls": ("#767d88", "#4d545e"),
        "beacon": "#ff7f61",
    },
}
