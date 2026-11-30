"""Draw the public contribution calendar and a close-up of its latest active month, in dark and light."""
import calendar
import math
import re
from datetime import date, timedelta
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen

ASSETS = Path(__file__).resolve().parents[1] / "assets"
CALENDAR_URL = "https://github.com/users/Ricardozm2020/contributions"
THEMES = {
    "dark": dict(
        levels=["#312f4a", "#7767b4", "#a58ae5", "#66ccc8", "#acf2dc"],
        snake=["#fff1d8", "#ffcf99", "#f5a6a8", "#d491c8", "#9d81b7"], eye="#282036",
        panel="#1c192e", card="#201d35", label="#bfb7d6", heading="#f2efff",
        idle=("#494260", "#322d45", "#26263c"), walls=("#655291", "#3f416c"),
        beacon="#fff1ca", rule="#47415e",
        kicker="#cabbed", month="#f7eee3", total="#a5e7dc", days="#c7badf"),
    "light": dict(
        levels=["#ebe8f4", "#cbbff2", "#a08ae6", "#6f58cc", "#3f2f96"],
        snake=["#ffb36b", "#f08a6c", "#e0697f", "#b85a9e", "#7f55b0"], eye="#fffaf2",
        panel="#f7f5fc", card="#f7f5fc", label="#6d6688", heading="#2b2540",
        idle=("#e4e0f0", "#d3cde6", "#c2bbda"), walls=("#8b78d6", "#6551b8"),
        beacon="#f08a6c", rule="#dcd6ec",
        kicker="#6d5bb8", month="#2b2540", total="#1f8f86", days="#6d6688"),
}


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


def calendar_svg(days, t):
    pitch, left, top = 12, 29, 61
    first, last = min(days), max(days)
    sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    cells, months, active = [], [], []
    for day, (count, level) in days.items():
        week, weekday = divmod((day - sunday).days, 7)
        x, y = left + week * pitch, top + weekday * pitch
        if day.day == 1:
            months.append(f'<text x="{x}" y="50">{day:%m}</text>')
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
    visit(end_x, top + 89)
    visit(route[0][0], top + 89)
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
                      f'{hit:.5f}%,98%{{opacity:.18}}100%{{opacity:1}}}}'
                      f'#{cell_id}{{animation:eat-{cell_id} {duration:.2f}s linear infinite}}')
    snake = []
    for i in reversed(range(5)):
        radius = 4.9 - i * .43
        color = t["snake"][i]
        eyes = f'<circle cx="1" cy="-1.3" r="1" fill="{t["eye"]}"/>' if i == 0 else ""
        snake.append(f'<g class="segment" style="animation-delay:{i * .085:.3f}s" opacity="{1-i*.07:.2f}">'
                     f'<circle r="{radius:.2f}" fill="{color}"/>{eyes}</g>')
    return f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" width="960" viewBox="0 0 {end_x+29} 161" role="img" aria-labelledby="title">
<title id="title">Public contribution calendar, {first} to {last}. {sum(v[0] for v in days.values())} contributions.</title>
<style>
text{{font:17px ui-monospace,Menlo,monospace;fill:{t["label"]}}} .segment{{transform:translate({route[0][0]}px,{route[0][1]}px)}}
@media(prefers-reduced-motion:no-preference){{{"".join(motion)}}}
@media(prefers-reduced-motion:reduce){{.segment{{display:none}}}}
:root:target .segment{{display:none}}
:root:target *{{animation:none!important}}
</style>
<rect width="100%" height="100%" rx="12" fill="{t["panel"]}"/>
<text x="{left}" y="26" style="fill:{t['heading']};font-weight:bold">GITHUB / {first:%Y.%m} — {last:%Y.%m}</text>
{"".join(months)}
{"".join(cells)}
{"".join(snake)}
</svg>
'''


def focus_month(days):
    active = [day for day, (count, _) in days.items() if count]
    focus = max(active) if active else max(days)
    return {day: value for day, value in days.items() if (day.year, day.month) == (focus.year, focus.month)}


def skyline_svg(month, t):
    focus = max(month)
    month_start = focus.replace(day=1)
    offset = (month_start.weekday() + 1) % 7
    peak = max(count for count, _ in month.values())
    blocks = []
    # Project week and weekday onto a diamond. Paint distant tiles first.
    for day in sorted(month, key=lambda d: sum(divmod(offset + d.day - 1, 7))):
        count, level = month[day]
        week, weekday = divmod(offset + day.day - 1, 7)
        x = 183 + (week - weekday) * 22
        y = 80 + (week + weekday) * 10
        h = 5 + (48 * math.log1p(count) / math.log1p(peak) if count else 0)
        roof = y - h
        fill = t["levels"][level] if count else t["idle"][0]
        west, east = t["walls"] if count else t["idle"][1:]
        blocks.append(f'<g><path fill="{west}" d="M{x-20} {roof:.1f}l20 9v{h:.1f}l-20 -9Z"/>'
                      f'<path fill="{east}" d="M{x} {roof+9:.1f}l20 -9v{h:.1f}l-20 9Z"/>'
                      f'<path fill="{fill}" d="M{x} {roof-9:.1f}l20 9-20 9-20 -9Z"/></g>')
        if count:
            blocks.append(f'<circle class="beacon" cx="{x}" cy="{roof-3:.1f}" r="3" fill="{t["beacon"]}" '
                          f'style="animation-delay:-{day.day % 3}s"/>')
    total = sum(c for c, _ in month.values())
    n_active = sum(c > 0 for c, _ in month.values())
    return f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" width="960" viewBox="0 0 680 214" role="img" aria-labelledby="title">
<title id="title">{calendar.month_name[focus.month]} {focus.year}: {total} contributions on {n_active} active days. Each tile is one day.</title>
<style>
text{{font-family:ui-monospace,Menlo,monospace}}
@keyframes glint{{from{{opacity:.45;transform:translateY(0)}}to{{opacity:1;transform:translateY(-4px)}}}}
@media(prefers-reduced-motion:no-preference){{.beacon{{animation:glint 2s ease-in-out infinite alternate}}}}
:root:target *{{animation:none!important}}
</style>
<rect width="680" height="214" rx="12" fill="{t["card"]}"/>
{"".join(blocks)}
<path d="M340 43V173" stroke="{t["rule"]}"/>
<g transform="translate(366 0)">
<text y="56" font-size="13" letter-spacing="2" fill="{t["kicker"]}">MONTH IN FOCUS</text>
<text y="110" font-size="49" letter-spacing="-3" fill="{t["month"]}">{focus:%Y.%m}</text>
<text y="148" font-size="25" fill="{t["total"]}">{total} contribution{"s" if total != 1 else ""}</text>
<text y="179" font-size="22" fill="{t["days"]}">{n_active} active day{"s" if n_active != 1 else ""}</text>
</g>
</svg>
'''


if __name__ == "__main__":
    request = Request(CALENDAR_URL, headers={"Accept-Language": "en-US", "User-Agent": "Zhou-Min-profile"})
    parser = ContributionCalendar()
    with urlopen(request, timeout=30) as response:
        parser.feed(response.read().decode())
    records = parser.records()
    month = focus_month(records)
    for name, theme in THEMES.items():
        (ASSETS / f"calendar-{name}.svg").write_text(calendar_svg(records, theme), encoding="utf-8")
        (ASSETS / f"skyline-{name}.svg").write_text(skyline_svg(month, theme), encoding="utf-8")
    print(f"{min(records)} to {max(records)}: {sum(n for n, _ in records.values())} public-calendar contributions")
