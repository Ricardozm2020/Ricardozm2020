"""Show up to three external public repositories, ranked by the author's merged PRs."""
import json
import os
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path
from time import sleep, time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

USERNAME = "Ricardozm2020"
README = Path(__file__).resolve().parents[1] / "README.md"
START = "<!-- top-contributions:start -->"
END = "<!-- top-contributions:end -->"
SEARCH_URL = "https://api.github.com/search/issues"


def search_headers():
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USERNAME}-profile",
    }
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    return headers


def merged_pull_requests(start, end):
    stamp = "%Y-%m-%dT%H:%M:%SZ"
    query = (f"is:public is:pr is:merged author:{USERNAME} -user:{USERNAME} "
             f"created:{start:{stamp}}..{end:{stamp}}")
    page = 1
    while True:
        params = urlencode(dict(q=query, sort="created", order="asc", per_page=100, page=page))
        request = Request(f"{SEARCH_URL}?{params}", headers=search_headers())
        with urlopen(request, timeout=30) as response:
            result = json.load(response)
            remaining = response.headers.get("X-RateLimit-Remaining")
            reset = response.headers.get("X-RateLimit-Reset")
        if result["incomplete_results"]:
            raise RuntimeError("GitHub returned incomplete contribution search results")
        if remaining == "0" and reset:
            sleep(max(0, int(reset) + 1 - time()))
        # GitHub Search exposes at most 1,000 results per query. Split busy time ranges.
        if result["total_count"] > 1000:
            if start == end:
                raise RuntimeError("GitHub search limit exceeded for a single creation timestamp")
            middle = start + timedelta(seconds=int((end - start).total_seconds()) // 2)
            yield from merged_pull_requests(start, middle)
            yield from merged_pull_requests(middle + timedelta(seconds=1), end)
            return
        yield from result["items"]
        if page * 100 >= result["total_count"]:
            return
        page += 1


def contribution_section(pull_requests):
    by_repo = defaultdict(list)
    for pr in pull_requests:
        name = pr["repository_url"].removeprefix("https://api.github.com/repos/")
        by_repo[name].append(pr)

    if not by_repo:
        return ""

    lines = ["### Top Contributions", ""]
    for name in sorted(by_repo, key=lambda name: (-len(by_repo[name]), name.casefold()))[:3]:
        prs = by_repo[name]
        latest = max(prs, key=lambda pr: pr["pull_request"]["merged_at"])
        count = len(prs)
        label = "merged PR" if count == 1 else "merged PRs"
        lines.append(f"- **[{name}](https://github.com/{name})** · {count} {label} · "
                     f"[Latest PR #{latest['number']}]({latest['html_url']})")
    return "\n".join(lines)


def update_readme(readme, section):
    before, marked = readme.split(START)
    _, after = marked.split(END)
    block = f"\n\n{section}\n\n" if section else "\n"
    return f"{before}{START}{block}{END}{after}"


if __name__ == "__main__":
    start = datetime(2008, 1, 1, tzinfo=timezone.utc)
    end = datetime.now(timezone.utc).replace(microsecond=0)
    section = contribution_section(merged_pull_requests(start, end))
    README.write_text(update_readme(README.read_text(encoding="utf-8"), section), encoding="utf-8")
