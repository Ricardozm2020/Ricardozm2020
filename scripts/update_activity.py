"""Draw the public contribution calendar and a 30-day isometric skyline, in dark and light."""
import json
import math
import os
import re
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

from theme import CARD_RADIUS, DISPLAY_WEIGHT, FONT_MONO, FONT_SANS, THEMES

USERNAME = "Ricardozm2020"
ASSETS = Path(__file__).resolve().parents[1] / "assets"
CALENDAR_URL = f"https://github.com/users/{USERNAME}/contributions"
USER_AGENT = f"{USERNAME}-profile"


class ContributionCalendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.labels = {}
        self.current_tip = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "data-date" in attrs:
            self.days[attrs["id"]] = (date.fromisoformat(attrs["data-date"]), int(attrs["data-level"]))
        if tag == "tool-tip":
            self.current_tip = attrs.get("for")
            self.labels[self.current_tip] = ""

    def handle_data(self, text):
        if self.current_tip is not None:
            self.labels[self.current_tip] += text

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.current_tip = None

    def records(self):
        records = {}
        if not self.days:
            raise ValueError("GitHub returned no calendar dates")
        for key, (day, level) in self.days.items():
            text = self.labels[key].strip()
            count = re.match(r"^(No|[\d,]+) contributions? on ", text)
            if not count:
                raise ValueError(f"Unrecognized contribution count for {day}: {text!r}")
            value = count[1]
            records[day] = (0 if value == "No" else int(value.replace(",", "")), level)
        return dict(sorted(records.items()))


def fetch_contribution_records(url=CALENDAR_URL):
    """Fetch public calendar records, reusing a local cache file when CONTRIB_CACHE is set."""
    cache_env = os.environ.get("CONTRIB_CACHE")
    cache_path = Path(cache_env) if cache_env else None
    if cache_path and cache_path.is_file():
        raw = json.loads(cache_path.read_text(encoding="utf-8"))
        return {date.fromisoformat(day): (count, level) for day, (count, level) in raw.items()}

    request = Request(url, headers={"Accept-Language": "en-US", "User-Agent": USER_AGENT})
    parser = ContributionCalendar()
    with urlopen(request, timeout=30) as response:
        parser.feed(response.read().decode())
    records = parser.records()

    if cache_path:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        serialized = {day.isoformat(): [count, level] for day, (count, level) in records.items()}
        cache_path.write_text(json.dumps(serialized), encoding="utf-8")
    return records


def calendar_svg(days, t):
    pitch, left, top = 12, 29, 69
    first, last = min(days), max(days)
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    cells, months, active = [], [], []
    for day, (count, level) in days.items():
        week, weekday = divmod((day - sunday).days, 7)
        x, y = left + week * pitch, top + weekday * pitch
        if day.day == 1:
            months.append(f'<text class="month" x="{x}" y="58">{day:%m}</text>')
        cell_id = f'd{day:%Y%m%d}'
        cells.append(f'<rect id="{cell_id}" x="{x}" y="{y}" width="9" height="9" rx="2" fill="{t["levels"][level]}"/>')
        if count:
            active.append((cell_id, x + 4.5, y + 4.5))

    # Orthogonal segments visit active dates in calendar order, then return below the grid.
    route = [(left - 12, top + 40)]
    distance = [0.0]

    def visit(x, y):
        previous_x, previous_y = route[-1]
        length = abs(x - previous_x) + abs(y - previous_y)
        if length:
            route.append((x, y))
            distance.append(distance[-1] + length)

    meals = []
    for cell_id, x, y in active:
        visit(x, route[-1][1])
        visit(x, y)
        meals.append((cell_id, distance[-1]))
    end_x = left + ((last - sunday).days // 7 + 1) * pitch
    visit(end_x, route[-1][1])
    visit(end_x, top + 90)
    visit(route[0][0], top + 90)
    visit(*route[0])

    frames = []
    for (x, y), length in zip(route, distance):
        frames.append(f'{100 * length / distance[-1]:.5f}%{{transform:translate({x}px,{y}px)}}')
    duration = max(12, distance[-1] / 90)
    motion = [f'@keyframes crawl{{{"".join(frames)}}}',
              f'.segment{{animation:crawl {duration:.2f}s linear infinite}}']
    for cell_id, length in meals:
        hit = 100 * length / distance[-1]
        motion.append(f'@keyframes eat-{cell_id}{{0%,{max(0,hit-.05):.5f}%{{opacity:1}}'
                      f'{hit:.5f}%,98%{{opacity:.2}}100%{{opacity:1}}}}'
                      f'#{cell_id}{{animation:eat-{cell_id} {duration:.2f}s linear infinite}}')
    snake = []
    for i in reversed(range(5)):
        radius = 4.6 - i * .42
        color = t["snake"][i]
        eyes = f'<circle cx="1" cy="-1.2" r="1" fill="{t["eye"]}"/>' if i == 0 else ""
        snake.append(f'<g class="segment" style="animation-delay:{i * .085:.3f}s" opacity="{1-i*.08:.2f}">'
                     f'<circle r="{radius:.2f}" fill="{color}"/>{eyes}</g>')

    vb_w, vb_h = end_x + 29, 174
    out_w = 960
    out_h = round(out_w * vb_h / vb_w)

    return f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" width="{out_w}" height="{out_h}" viewBox="0 0 {vb_w} {vb_h}" role="img" aria-labelledby="title">
<title id="title">Public contribution calendar, {first} to {last}. {sum(v[0] for v in days.values())} contributions.</title>
<defs><clipPath id="cal-clip"><rect x="1" y="1" width="{vb_w - 2}" height="{vb_h - 2}" rx="{CARD_RADIUS - 0.5}"/></clipPath></defs>
<style>
.kicker{{font:500 10.5px {FONT_MONO};letter-spacing:1.6px;fill:{t["ink_subtle"]}}}
.range{{font:500 10.5px {FONT_MONO};letter-spacing:0.8px;fill:{t["ink_muted"]}}}
.month{{font:500 10px {FONT_MONO};fill:{t["ink_subtle"]}}}
.segment{{transform:translate({route[0][0]}px,{route[0][1]}px)}}
@media(prefers-reduced-motion:no-preference){{{"".join(motion)}}}
@media(prefers-reduced-motion:reduce){{.segment{{display:none}}}}
:root:target .segment{{display:none}}
:root:target *{{animation:none!important}}
</style>
<rect x="0.5" y="0.5" width="{vb_w - 1}" height="{vb_h - 1}" rx="{CARD_RADIUS}" fill="{t["surface"]}" stroke="{t["hairline"]}"/>
<g clip-path="url(#cal-clip)">
<line x1="1" y1="38.5" x2="{vb_w - 1}" y2="38.5" stroke="{t["hairline"]}"/>
<text class="kicker" x="26" y="24">CONTRIBUTION LEDGER</text>
<text class="range" x="{vb_w - 26}" y="24" text-anchor="end">{first:%Y.%m} — {last:%Y.%m}</text>
{"".join(months)}
{"".join(cells)}
{"".join(snake)}
</g>
</svg>
'''


def trailing_window(days, length=30):
    """Return the exact trailing `length`-day sliding window ending on the latest date."""
    end = max(days)
    start = end - timedelta(days=length - 1)
    return {
        start + timedelta(days=offset): days.get(start + timedelta(days=offset), (0, 0))
        for offset in range(length)
    }


def skyline_svg(window, t):
    ordered = sorted(window)
    first, last = ordered[0], ordered[-1]
    peak = max((count for count, _ in window.values()), default=0)
    cols = 6
    blocks = []

    # Arrange 30 days into a complete 6x5 isometric matrix. Paint back-to-front.
    tiles = [(idx % cols, idx // cols, day) for idx, day in enumerate(ordered)]
    for col, row, day in sorted(tiles, key=lambda item: (item[0] + item[1], item[0])):
        count, level = window[day]
        x = 158 + (col - row) * 22
        y = 88 + (col + row) * 11
        h = 5 + (47 * math.log1p(count) / math.log1p(peak) if count and peak else 0)
        roof = y - h
        fill = t["levels"][level] if count else t["idle"][0]
        west, east = t["walls"] if count else t["idle"][1:]
        blocks.append(f'<g><path fill="{west}" d="M{x-20} {roof:.1f}l20 10v{h:.1f}l-20 -10Z"/>'
                      f'<path fill="{east}" d="M{x} {roof+10:.1f}l20 -10v{h:.1f}l-20 10Z"/>'
                      f'<path fill="{fill}" d="M{x} {roof-10:.1f}l20 10-20 10-20 -10Z"/></g>')
        if count:
            blocks.append(f'<circle class="beacon" cx="{x}" cy="{roof-3:.1f}" r="2.6" fill="{t["beacon"]}" '
                          f'style="animation-delay:-{day.day % 3}s"/>')

    total = sum(c for c, _ in window.values())
    n_active = sum(c > 0 for c, _ in window.values())
    vb_w, vb_h = 680, 220
    out_w = 960
    out_h = round(out_w * vb_h / vb_w)

    return f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" width="{out_w}" height="{out_h}" viewBox="0 0 {vb_w} {vb_h}" role="img" aria-labelledby="title">
<title id="title">Last 30 days ({first} to {last}): {total} contributions on {n_active} active days, peak {peak} in one day.</title>
<defs><clipPath id="sky-clip"><rect x="1" y="1" width="{vb_w - 2}" height="{vb_h - 2}" rx="{CARD_RADIUS - 0.5}"/></clipPath></defs>
<style>
@keyframes glint{{from{{opacity:.45;transform:translateY(0)}}to{{opacity:1;transform:translateY(-3.5px)}}}}
@media(prefers-reduced-motion:no-preference){{.beacon{{animation:glint 2.4s ease-in-out infinite alternate}}}}
:root:target *{{animation:none!important}}
</style>
<rect x="0.5" y="0.5" width="{vb_w - 1}" height="{vb_h - 1}" rx="{CARD_RADIUS}" fill="{t["surface"]}" stroke="{t["hairline"]}"/>
<g clip-path="url(#sky-clip)">
{"".join(blocks)}
<line x1="336.5" y1="30" x2="336.5" y2="190" stroke="{t["hairline"]}"/>
<g transform="translate(366 0)">
<text y="58" font-family="{FONT_MONO}" font-size="11" font-weight="500" letter-spacing="1.8" fill="{t["ink_subtle"]}">LAST 30 DAYS</text>
<text y="106" font-family="{FONT_SANS}" font-size="30" font-weight="{DISPLAY_WEIGHT}" letter-spacing="-1" fill="{t["ink"]}">{first:%b %d} — {last:%b %d}</text>
<text y="145" font-family="{FONT_SANS}" font-size="21" font-weight="600" fill="{t["accent"]}">{total:,} contribution{"s" if total != 1 else ""}</text>
<text y="174" font-family="{FONT_MONO}" font-size="13" fill="{t["ink_muted"]}">{n_active} active day{"s" if n_active != 1 else ""} · peak {peak}</text>
</g>
</g>
</svg>
'''


if __name__ == "__main__":
    records = fetch_contribution_records()
    window = trailing_window(records, length=30)
    for name, theme in THEMES.items():
        (ASSETS / f"calendar-{name}.svg").write_text(calendar_svg(records, theme), encoding="utf-8")
        (ASSETS / f"skyline-{name}.svg").write_text(skyline_svg(window, theme), encoding="utf-8")
    print(f"{min(records)} to {max(records)}: {sum(n for n, _ in records.values())} public-calendar contributions")
