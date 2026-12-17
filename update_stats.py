"""Build the profile telemetry SVG from public GitHub REST API data."""
import datetime
import json
import os
import urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get("GH_USER", "jeyaprathapp")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"


def api_get(url):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": f"{USER}-profile-stats",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if TOKEN:
        headers["Authorization"] = f"Bearer {TOKEN}"
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def fetch_profile():
    return api_get(f"{API}/users/{USER}")


def fetch_repositories():
    repos, page = [], 1
    while True:
        batch = api_get(
            f"{API}/users/{USER}/repos?type=owner&sort=updated&per_page=100&page={page}"
        )
        if not batch:
            break
        repos.extend(repo for repo in batch if not repo.get("fork", False))
        if len(batch) < 100:
            break
        page += 1
    return repos


def fetch_languages(repos):
    sizes, colors = {}, {}
    for repo in repos:
        url = repo.get("languages_url")
        if not url:
            continue
        for name, size in api_get(url).items():
            sizes[name] = sizes.get(name, 0) + size
            colors.setdefault(name, "#7f8db0")
    return sizes, colors


def render(profile, repos, sizes, colors):
    stars = sum(repo.get("stargazers_count", 0) for repo in repos)
    forks = sum(repo.get("forks_count", 0) for repo in repos)
    cards = [
        ("PUBLIC REPOS", len(repos)),
        ("STARS", stars),
        ("FORKS", forks),
        ("FOLLOWERS", profile.get("followers", 0)),
    ]
    total = sum(sizes.values()) or 1
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 340" width="700" height="340" '
        'font-family="ui-monospace,Menlo,Consolas,monospace">',
        '<rect x="1" y="1" width="698" height="338" rx="14" fill="#070b17" stroke="#a855f7" stroke-width="2"/>',
    ]

    def text(x, y, value, size, color):
        out.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}">'
            f'{escape(str(value))}</text>'
        )

    text(24, 36, "> GITHUB_TELEMETRY", 20, "#22e4ff")
    for i, (label, value) in enumerate(cards):
        x = 24 + i * 165
        out.append(
            f'<rect x="{x}" y="54" width="155" height="76" rx="8" '
            'fill="#0d1326" stroke="#3b82f6"/>'
        )
        text(x + 12, 92, value, 30, "#e6f1ff")
        text(x + 12, 118, label, 12, "#7f8db0")

    text(24, 164, "LANGUAGES BY CODE SIZE", 14, "#ff3ea5")
    top = sorted(sizes.items(), key=lambda item: -item[1])[:6]
    if not top:
        text(24, 200, "No language data in public repositories yet.", 14, "#7f8db0")
    for i, (name, size) in enumerate(top):
        y = 190 + i * 22
        share = size / total
        text(24, y, name[:18], 13, "#e6f1ff")
        out.append(
            f'<rect x="200" y="{y - 10}" width="{max(3, share * 390):.1f}" '
            f'height="10" rx="4" fill="{colors[name]}"/>'
        )
        text(610, y, f"{share:.1%}", 13, "#7f8db0")

    text(24, 326, f"Updated {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d} UTC", 11, "#7f8db0")
    out.append("</svg>")
    return "\n".join(out)


def main():
    profile = fetch_profile()
    repos = fetch_repositories()
    sizes, colors = fetch_languages(repos)
    os.makedirs("github-metrics", exist_ok=True)
    with open("github-metrics/overview.svg", "w", encoding="utf-8") as handle:
        handle.write(render(profile, repos, sizes, colors))


if __name__ == "__main__":
    main()
