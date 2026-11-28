"""Refresh the profile using public GitHub contributions and repositories."""

import html
import json
import os
import re
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import date, timedelta
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

USER = "Mithileshan"
ROOT = Path(__file__).resolve().parents[1]
ICONS = {
    "Python": "python/python-original",
    "TypeScript": "typescript/typescript-original",
    "JavaScript": "javascript/javascript-original",
    "Java": "java/java-original",
    "HTML": "html5/html5-original",
    "CSS": "css3/css3-original",
    "Jupyter Notebook": "jupyter/jupyter-original",
    "Shell": "bash/bash-original",
    "Dockerfile": "docker/docker-original",
    "C++": "cplusplus/cplusplus-original",
    "Go": "go/go-original",
    "Rust": "rust/rust-original",
    "Ruby": "ruby/ruby-original",
    "C#": "csharp/csharp-original",
}
PALETTE = ("#172632", "#164b50", "#20736c", "#2da693", "#63e4c4")


def fetch(url, api=False):
    headers = {"User-Agent": "Mithileshan-profile-refresh"}
    token = os.getenv("GH_TOKEN")
    if api and token:
        headers["Authorization"] = f"Bearer {token}"
    with urlopen(Request(url, headers=headers), timeout=25) as response:
        return response.read().decode()


def api(path):
    return json.loads(fetch("https://api.github.com/" + path, api=True))


def repositories():
    for page in range(1, 11):
        batch = api(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        yield from (repo for repo in batch if not repo["fork"] and repo["name"] != USER)
        if len(batch) < 100:
            return
    raise RuntimeError("Repository pagination exceeded the supported range")


def repo_data(repo):
    try:
        commits = api(f"repos/{repo['full_name']}/commits?author={USER}&per_page=6")
    except HTTPError as error:
        if error.code != 409:
            raise
        commits = []
    languages = api(f"repos/{repo['full_name']}/languages")
    return repo, commits, languages


def contributions():
    source = fetch(f"https://github.com/users/{USER}/contributions")
    tooltips = dict(re.findall(r'<tool-tip[^>]* for="([^"]+)"[^>]*>\s*([^<]+)', source))
    result = []
    for tag in re.findall(r'<td\b[^>]+data-date="[^"]+"[^>]*>', source):
        fields = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        text = html.unescape(tooltips.get(fields["id"], ""))
        count = re.match(r"\s*(No|[\d,]+) contributions? on ", text)
        if not count:
            raise ValueError(f"Missing contribution count for {fields['data-date']}")
        value = count[1]
        result.append((date.fromisoformat(fields["data-date"]), int(fields["data-level"]),
                       0 if value == "No" else int(value.replace(",", ""))))
    if not 365 <= len(result) <= 372:
        raise ValueError("Unexpected contribution calendar length")
    result.sort()
    end = result[-1][0]
    start = end.replace(year=end.year - 1, day=28) if end.month == 2 and end.day == 29 else end.replace(year=end.year - 1)
    return [entry for entry in result if entry[0] > start]


def activity_svg(days):
    total = sum(count for _, _, count in days)
    active = sum(count > 0 for _, _, count in days)
    streak = longest = 0
    for _, _, count in days:
        streak = streak + 1 if count else 0
        longest = max(longest, streak)
    if days[-1][2] == 0:
        for _, _, count in reversed(days[:-1]):
            if not count:
                break
            streak += 1
    start = days[0][0]
    sunday = start - timedelta(days=(start.weekday() + 1) % 7)
    weeks = Counter()
    cells = []
    for day, level, count in days:
        week, weekday = divmod((day - sunday).days, 7)
        weeks[week] += count
        tooltip = f"{day.isoformat()}: {count} contributions"
        cells.append(f'<rect x="{50 + 15 * week}" y="{151 + 15 * weekday}" width="11" height="11" rx="2" fill="{PALETTE[level]}"><title>{tooltip}</title></rect>')
        if day.day == 1:
            cells.append(f'<text x="{50 + 15 * week}" y="142" font-size="11">{day:%b}</text>')
    peak = max(1, max(weeks.values()))
    bars = []
    for week, count in weeks.items():
        height = round(count * 31 / peak)
        bars.append(f'<rect x="{50 + 15 * week}" y="{122 - height}" width="11" height="{max(height, 1)}" rx="1" fill="#2da693" opacity="{0.3 if not height else 0.8}"/>')
    stats = []
    for index, (value, label) in enumerate(((total, "contributions in the last year"),
                                            (active, "active days"),
                                            (streak, "current streak · days"),
                                            (longest, "longest streak · days"))):
        x = 50 + 210 * index
        stats.append(f'<text x="{x}" y="66" fill="#f2f7fa" font-size="27" font-weight="700">{value:,}</text><text x="{x}" y="83" font-size="11">{label}</text>')
    return "\n".join([
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 278" width="900" height="278" role="img" aria-labelledby="title">',
        f'<title id="title">GitHub contribution activity through {days[-1][0]}: {total} contributions, {active} active days</title>',
        '<rect x=".5" y=".5" width="899" height="277" rx="13" fill="#0b1626" stroke="#284054"/>',
        '<g fill="#aec0d0" font-family="system-ui, sans-serif">',
        '<text x="50" y="32" fill="#62dacd" font-size="12" letter-spacing="1.4">GITHUB CONTRIBUTIONS</text>',
        f'<text x="845" y="32" text-anchor="end" font-size="11">Through {days[-1][0]}</text>',
        *stats, *bars, *cells,
        '<text x="50" y="262" font-size="11">Weekly totals above · daily activity below</text>',
        '</g>', '</svg>', '',
    ])


def commit_table(data):
    items = []
    for repo, commits, _ in data:
        for commit in commits:
            when = commit["commit"]["author"]["date"]
            subject = commit["commit"]["message"].splitlines()[0][:100]
            items.append((when, repo["name"], repo["html_url"], commit["html_url"], subject))
    items.sort(reverse=True)
    lines = ["| Project | Commit | Date (UTC) |", "| --- | --- | --- |"]
    for when, name, url, link, subject in items[:6]:
        safe = re.sub(r'([|\[\]`*_~\\])', r'\\\1', html.escape(subject, quote=False))
        lines.append(f"| [{name}]({url}) | [{safe}]({link}) | {when[:10]} |")
    return "\n".join(lines) if items else "No authored default-branch commits available."


def stack(data):
    frequency = Counter()
    volume = Counter()
    for _, _, languages in data:
        frequency.update(languages.keys())
        volume.update(languages)
    top = sorted((name for name in frequency if name in ICONS),
                 key=lambda name: (-frequency[name], -volume[name], name))[:7]
    logos = []
    for name in top:
        slug = ICONS[name]
        logo = f"https://cdn.jsdelivr.net/gh/devicons/devicon@v2.16.0/icons/{slug}.svg"
        logos.append(f'<img src="{logo}" width="37" height="37" alt="{name}" title="{name} · {frequency[name]} public repositories">')
    return "<p>\n  " + "\n  ".join(logos) + "\n</p>\n\n" + " · ".join(top)


def main():
    days = contributions()
    with ThreadPoolExecutor(max_workers=6) as pool:
        data = list(pool.map(repo_data, repositories()))
    readme = ROOT / "README.md"
    content = readme.read_text(encoding="utf-8")
    for key, value in (("recent-commits", commit_table(data)), ("stack", stack(data))):
        pattern = rf"(<!-- {key}:start -->).*?(<!-- {key}:end -->)"
        content, count = re.subn(pattern, lambda match: f"{match[1]}\n\n{value}\n\n{match[2]}",
                                 content, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"Expected one {key} marker pair")
    readme.write_text(content, encoding="utf-8", newline="\n")
    (ROOT / "assets/contribution-calendar.svg").write_text(activity_svg(days), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
