"""Shared Atelier Ledger design tokens for all profile SVG generators."""

FONT_SERIF = "Georgia,'Times New Roman',serif"
FONT_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
FONT_MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

CARD_RADIUS = 12

# Muted editorial language colors: recognizable yet quiet on warm paper and charcoal.
LANGUAGE_COLORS = {
    "Python": "#3f6b8e",
    "Go": "#2e8c96",
    "TypeScript": "#3b6ca8",
    "JavaScript": "#b59a3a",
    "Rust": "#b56c4b",
    "Shell": "#5e8c52",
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
        "canvas": "#f9f8f4",
        "surface": "#f3f1ea",
        "surface_strong": "#e7e4da",
        "hairline": "#dcd8cc",
        "hairline_strong": "#c4bfb0",
        "ink": "#161614",
        "ink_muted": "#57554f",
        "ink_subtle": "#858279",
        "accent": "#2d5a4c",
        "accent_soft": "#dce8e3",
        "seal": "#b85d3b",
        # Five-step mineral pine-sage heatmap ramp
        "levels": ["#e7e4da", "#c4d7ce", "#8fb8a8", "#4f8774", "#234d40"],
        # Snake: sienna seal head fading through warm clay into muted sage
        "snake": ["#b85d3b", "#c97a54", "#8e836e", "#5b8576", "#3d6b5c"],
        "eye": "#f9f8f4",
        # Isometric plinth shading: (top, west wall, east wall)
        "idle": ("#ebe8df", "#dcd7cb", "#cdc7b9"),
        "walls": ("#5c8777", "#355d4f"),
        "beacon": "#b85d3b",
        "grid_dot": "#cfcabd",
    },
    "dark": {
        "canvas": "#141412",
        "surface": "#1b1a17",
        "surface_strong": "#272521",
        "hairline": "#33312b",
        "hairline_strong": "#4a473f",
        "ink": "#f3f0e7",
        "ink_muted": "#a8a397",
        "ink_subtle": "#78746a",
        "accent": "#7db8a4",
        "accent_soft": "#22342e",
        "seal": "#d98a63",
        # Five-step mineral verdigris heatmap ramp
        "levels": ["#262420", "#263c35", "#365d50", "#548f7b", "#8ac9b4"],
        # Snake: warm persimmon head fading into celadon-sage tail
        "snake": ["#d98a63", "#c47d5a", "#8f8574", "#669c89", "#467565"],
        "eye": "#1b1a17",
        # Isometric plinth shading: (top, west wall, east wall)
        "idle": ("#2a2824", "#21201c", "#191815"),
        "walls": ("#457363", "#2b4d41"),
        "beacon": "#d98a63",
        "grid_dot": "#3a3832",
    },
}
