"""Draw the GitHub activity and language cards from public data, in dark and light."""
import json
import os
from datetime import timedelta
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

from theme import CARD_RADIUS, DISPLAY_WEIGHT, FONT_MONO, FONT_SANS, LANGUAGE_COLORS, THEMES
from update_activity import USERNAME, USER_AGENT, fetch_contribution_records

ASSETS = Path(__file__).resolve().parents[1] / "assets"
# Markup is left out so the card reflects the languages the code is written in.
IGNORED_LANGUAGES = {"HTML", "CSS", "SCSS", "Less"}
MIN_STARS_TO_SHOW = 20
MIN_CURRENT_STREAK = 2


def get_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER_AGENT}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def contribution_days():
    return {day: count for day, (count, _) in fetch_contribution_records().items()}


def public_repos():
    """Return owned, non-fork, non-archived public project repos (excluding the profile repo)."""
    repos = get_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    return [
        repo for repo in repos
        if not repo["fork"]
        and not repo["archived"]
        and repo["name"].casefold() != USERNAME.casefold()
    ]


def language_bytes(repos):
    totals = {}
    for repo in repos:
        for name, size in get_json(repo["languages_url"]).items():
            if name not in IGNORED_LANGUAGES:
                totals[name] = totals.get(name, 0) + size
    return totals


def streaks(days):
    longest = run = 0
    for day in sorted(days):
        run = run + 1 if days[day] else 0
        longest = max(longest, run)
    today = max(days)
    # Today still counts as part of the streak until it ends without a contribution.
    day = today if days[today] else today - timedelta(days=1)
    current = 0
    while days.get(day):
        current += 1
        day -= timedelta(days=1)
    return longest, current


def summary(days, repos):
    longest, current = streaks(days)
    today = max(days)
    last_30 = sum(count for day, count in days.items() if day > today - timedelta(days=30))
    peak_day = max(days.values(), default=0)
    stars = sum(repo["stargazers_count"] for repo in repos)

    third_row = (
        ("Current streak", f"{current} days")
        if current >= MIN_CURRENT_STREAK
        else ("Last 30 days", f"{last_30:,}")
    )
    fourth_row = (
        ("Stars earned", f"{stars:,}")
        if stars >= MIN_STARS_TO_SHOW
        else ("Peak day", f"{peak_day:,}")
    )
    rows = [
        ("Active days", f"{sum(1 for n in days.values() if n)}"),
        ("Longest streak", f"{longest} day{'s' if longest != 1 else ''}"),
        third_row,
        fourth_row,
    ]
    return sum(days.values()), rows


ICONS = {
    "Active days": '<rect x="-5.5" y="-5.5" width="11" height="11" rx="2" fill="none" stroke-width="1.5"/>'
                   '<path d="M-5.5-1.5h11" stroke-width="1.5"/>',
    "Longest streak": '<path d="M0-6.5c1 3.6 5.5 4.5 5.5 8.2a5.5 5.5 0 0 1-11 0c0-1.8 1-2.8 1.8-3.6 0 1.8 1 2.7 1.8 2.7 0-2.7 1-5.4 1.9-7.3Z" '
                      'fill="none" stroke-width="1.5" stroke-linejoin="round"/>',
    "Current streak": '<path d="M1-6.5-4.5 1h4.5l-1 5.5 5.5-7.5H0Z" fill="none" stroke-width="1.5" stroke-linejoin="round"/>',
    "Last 30 days": '<circle cx="0" cy="0" r="5.8" fill="none" stroke-width="1.5"/>'
                    '<path d="M0-3.2V0l2.4 1.6" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
    "Peak day": '<path d="M-6 4.5-2-1 1.5 2 6-4.5M3-4.5h3v3" fill="none" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
    "Stars earned": '<path d="m0-6.5 1.8 4.1 4.6.5-3.5 3 1.1 4.4L0 3.2-4 5.5l1.1-4.4-3.5-3 4.6-.5Z" '
                    'fill="none" stroke-width="1.4" stroke-linejoin="round"/>',
}


def stats_svg(total, rows, t):
    items = []
    for i, (label, value) in enumerate(rows):
        y = 75 + i * 30
        items.append(
            f'<g transform="translate(245 {y})" stroke="{t["accent"]}">{ICONS[label]}</g>'
            f'<text x="263" y="{y + 4.5}" font-family="{FONT_SANS}" fill="{t["ink_muted"]}" font-size="13.5">{label}</text>'
            f'<text x="470" y="{y + 4.5}" font-family="{FONT_MONO}" fill="{t["ink"]}" font-size="13.5" font-weight="600" '
            f'text-anchor="end">{value}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-labelledby="title">
<title id="title">GitHub activity: {total} contributions in the past year. {". ".join(f"{a}: {b}" for a, b in rows)}.</title>
<rect x="0.5" y="0.5" width="494" height="194" rx="{CARD_RADIUS}" fill="{t["surface"]}" stroke="{t["hairline"]}"/>
<line x1="1" y1="44.5" x2="494" y2="44.5" stroke="{t["hairline"]}"/>
<text x="26" y="28" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.6" fill="{t["ink_subtle"]}">GITHUB ACTIVITY</text>
<text x="26" y="112" font-family="{FONT_SANS}" font-size="58" font-weight="{DISPLAY_WEIGHT}" letter-spacing="-2" fill="{t["ink"]}">{total:,}</text>
<text x="28" y="151" font-family="{FONT_SANS}" font-size="13.5" font-weight="600" fill="{t["accent"]}">contributions</text>
<text x="28" y="170" font-family="{FONT_SANS}" font-size="12" fill="{t["ink_subtle"]}">in the past year</text>
<line x1="218.5" y1="62" x2="218.5" y2="176" stroke="{t["hairline"]}"/>
{"".join(items)}
</svg>
'''


def languages_svg(sizes, t, limit=6):
    ranked = sorted(sizes.items(), key=lambda item: -item[1])
    total = sum(sizes.values()) or 1
    if len(ranked) > limit:
        ranked = ranked[:limit - 1] + [("Other", sum(size for _, size in ranked[limit - 1:]))]
    bar, x = [], 26.0
    width = 353
    for name, size in ranked:
        w = width * size / total
        bar.append(f'<rect x="{x:.2f}" y="66" width="{w:.2f}" height="8" '
                   f'fill="{LANGUAGE_COLORS.get(name, t["ink_subtle"])}"/>')
        x += w
    legend = []
    for i, (name, size) in enumerate(ranked):
        col, row = divmod(i, 3)
        lx, ly = 26 + col * 184, 105 + row * 30
        legend.append(
            f'<circle cx="{lx + 4.5}" cy="{ly - 4.5}" r="4.2" fill="{LANGUAGE_COLORS.get(name, t["ink_subtle"])}"/>'
            f'<text x="{lx + 16}" y="{ly}" font-family="{FONT_SANS}" fill="{t["ink"]}" font-size="13.5">{escape(name)}</text>'
            f'<text x="{lx + 167}" y="{ly}" font-family="{FONT_MONO}" fill="{t["ink_muted"]}" font-size="12.5" text-anchor="end">'
            f'{100 * size / total:.1f}%</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="405" height="195" viewBox="0 0 405 195" role="img" aria-labelledby="title">
<title id="title">Languages in public repositories: {", ".join(f"{n} {100 * s / total:.0f}%" for n, s in ranked)}.</title>
<defs><clipPath id="bar"><rect x="26" y="66" width="{width}" height="8" rx="4"/></clipPath></defs>
<rect x="0.5" y="0.5" width="404" height="194" rx="{CARD_RADIUS}" fill="{t["surface"]}" stroke="{t["hairline"]}"/>
<line x1="1" y1="44.5" x2="404" y2="44.5" stroke="{t["hairline"]}"/>
<text x="26" y="28" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.6" fill="{t["ink_subtle"]}">LANGUAGES · PUBLIC REPOS</text>
<rect x="26" y="66" width="{width}" height="8" rx="4" fill="{t["surface_strong"]}"/>
<g clip-path="url(#bar)">{"".join(bar)}</g>
{"".join(legend)}
</svg>
'''


def write_cards(days, repos, sizes):
    total, rows = summary(days, repos)
    for name, theme in THEMES.items():
        (ASSETS / f"stats-{name}.svg").write_text(stats_svg(total, rows, theme), encoding="utf-8")
        (ASSETS / f"languages-{name}.svg").write_text(languages_svg(sizes, theme), encoding="utf-8")
    return total


if __name__ == "__main__":
    repos = public_repos()
    total = write_cards(contribution_days(), repos, language_bytes(repos))
    print(f"{total} contributions in the past year across {len(repos)} public project repositories")
