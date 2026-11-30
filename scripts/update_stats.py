"""Draw the GitHub activity and language cards from public data, in dark and light."""
import json
import os
from datetime import timedelta
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

from update_activity import CALENDAR_URL, ContributionCalendar

USERNAME = "Ricardozm2020"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
# Markup is left out so the card reflects the languages the code is written in.
IGNORED_LANGUAGES = {"HTML", "CSS", "SCSS", "Less"}
LANGUAGE_COLORS = {
    "Python": "#3572A5", "TypeScript": "#3178c6", "JavaScript": "#f1e05a", "Rust": "#dea584",
    "Go": "#00ADD8", "Shell": "#89e051", "Java": "#b07219", "Kotlin": "#A97BFF", "Swift": "#F05138",
    "C": "#555555", "C++": "#f34b7d", "C#": "#178600", "Vue": "#41b883", "Svelte": "#ff3e00",
    "Jupyter Notebook": "#DA5B0B", "Dockerfile": "#384d54", "Lua": "#000080", "Ruby": "#701516",
}
THEMES = {
    "dark": dict(bg="#201d35", border="#443e61", title="#c5b4ff", text="#f2eeff",
                 muted="#bfb7d6", accent="#84dfd5", big="#f7eee3", track="#312f4a"),
    "light": dict(bg="#f7f5fc", border="#e1dcf1", title="#6d5bb8", text="#2b2540",
                  muted="#6d6688", accent="#1f8f86", big="#2b2540", track="#e4e0f0"),
}
FONT = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


def get_json(url):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": f"{USERNAME}-profile"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def contribution_days():
    request = Request(CALENDAR_URL, headers={"Accept-Language": "en-US", "User-Agent": f"{USERNAME}-profile"})
    parser = ContributionCalendar()
    with urlopen(request, timeout=30) as response:
        parser.feed(response.read().decode())
    return {day: count for day, (count, _) in parser.records().items()}


def public_repos():
    repos = get_json(f"https://api.github.com/users/{USERNAME}/repos?per_page=100&type=owner")
    return [repo for repo in repos if not repo["fork"] and not repo["archived"]]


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
    rows = [
        ("Active days", f"{sum(1 for n in days.values() if n)}"),
        ("Longest streak", f"{longest} day{'s' if longest != 1 else ''}"),
        ("Current streak", f"{current} day{'s' if current != 1 else ''}"),
        ("Public repos", f"{len(repos)}"),
    ]
    stars = sum(repo["stargazers_count"] for repo in repos)
    if stars:
        rows[-1] = ("Stars earned", f"{stars}")
    return sum(days.values()), rows


ICONS = {
    "Active days": '<rect x="-6" y="-6" width="12" height="12" rx="2.5" fill="none" stroke-width="1.8"/>'
                   '<path d="M-6-2h12" stroke-width="1.8"/>',
    "Longest streak": '<path d="M0-7c1 4 6 5 6 9a6 6 0 0 1-12 0c0-2 1-3 2-4 0 2 1 3 2 3 0-3 1-6 2-8Z" '
                      'fill="none" stroke-width="1.7" stroke-linejoin="round"/>',
    "Current streak": '<path d="M1-7-5 1h5l-1 6 6-8H0Z" fill="none" stroke-width="1.7" stroke-linejoin="round"/>',
    "Public repos": '<path d="M-5-6h9a1 1 0 0 1 1 1v11H-4a1.5 1.5 0 0 1 0-3h9M-5-6v10" '
                    'fill="none" stroke-width="1.7" stroke-linejoin="round"/>',
    "Stars earned": '<path d="m0-7 2 4.5 5 .5-3.8 3.3L4.4 6 0 3.5-4.4 6l1.2-4.7L-7-2l5-.5Z" '
                    'fill="none" stroke-width="1.6" stroke-linejoin="round"/>',
}


def stats_svg(total, rows, t):
    items = []
    for i, (label, value) in enumerate(rows):
        y = 70 + i * 31
        items.append(f'<g transform="translate(262 {y})" stroke="{t["accent"]}">{ICONS[label]}</g>'
                     f'<text x="280" y="{y + 5}" fill="{t["muted"]}" font-size="14">{label}</text>'
                     f'<text x="469" y="{y + 5}" fill="{t["text"]}" font-size="14" font-weight="bold" '
                     f'text-anchor="end">{value}</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="495" height="195" viewBox="0 0 495 195" role="img" aria-labelledby="title">
<title id="title">GitHub activity: {total} contributions in the past year. {". ".join(f"{a}: {b}" for a, b in rows)}.</title>
<g font-family="{FONT}">
<rect x=".5" y=".5" width="494" height="194" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="26" y="38" fill="{t["title"]}" font-size="17" font-weight="bold">GitHub Activity</text>
<text x="26" y="118" fill="{t["big"]}" font-size="54" letter-spacing="-3">{total:,}</text>
<text x="28" y="146" fill="{t["accent"]}" font-size="14">contributions</text>
<text x="28" y="166" fill="{t["muted"]}" font-size="13">in the past year</text>
<path d="M236 58V172" stroke="{t["border"]}"/>
{"".join(items)}
</g>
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
        bar.append(f'<rect x="{x:.2f}" y="56" width="{w:.2f}" height="10" '
                   f'fill="{LANGUAGE_COLORS.get(name, t["muted"])}"/>')
        x += w
    legend = []
    for i, (name, size) in enumerate(ranked):
        col, row = divmod(i, 3)
        lx, ly = 26 + col * 182, 100 + row * 30
        legend.append(f'<circle cx="{lx + 5}" cy="{ly - 5}" r="5" fill="{LANGUAGE_COLORS.get(name, t["muted"])}"/>'
                      f'<text x="{lx + 18}" y="{ly}" fill="{t["text"]}" font-size="14">{escape(name)}</text>'
                      f'<text x="{lx + 170}" y="{ly}" fill="{t["muted"]}" font-size="13" text-anchor="end">'
                      f'{100 * size / total:.1f}%</text>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="405" height="195" viewBox="0 0 405 195" role="img" aria-labelledby="title">
<title id="title">Languages in public repositories: {", ".join(f"{n} {100 * s / total:.0f}%" for n, s in ranked)}.</title>
<defs><clipPath id="bar"><rect x="26" y="56" width="{width}" height="10" rx="5"/></clipPath></defs>
<g font-family="{FONT}">
<rect x=".5" y=".5" width="404" height="194" rx="12" fill="{t["bg"]}" stroke="{t["border"]}"/>
<text x="26" y="38" fill="{t["title"]}" font-size="17" font-weight="bold">Languages in Public Repos</text>
<rect x="26" y="56" width="{width}" height="10" rx="5" fill="{t["track"]}"/>
<g clip-path="url(#bar)">{"".join(bar)}</g>
{"".join(legend)}
</g>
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
    print(f"{total} contributions in the past year across {len(repos)} public repositories")
