"""Write recent public activity into README.md between the ACTIVITY markers."""
import json, os, re, urllib.request

USER = os.environ.get("GH_USER", "jeyaprathapp")
START, END = "<!--ACTIVITY:START-->", "<!--ACTIVITY:END-->"


def describe(event):
    repo = event["repo"]["name"]
    link = f"[`{repo}`](https://github.com/{repo})"
    kind, data = event["type"], event.get("payload", {})
    if kind == "PushEvent":
        return f"⚡ Pushed to {link}"
    if kind == "CreateEvent":
        return f"✨ Created a {data.get('ref_type', 'ref')} in {link}"
    if kind == "PullRequestEvent":
        return f"🔀 {data.get('action', 'updated').title()} a pull request in {link}"
    if kind == "IssuesEvent":
        return f"🐞 {data.get('action', 'updated').title()} an issue in {link}"
    if kind == "ReleaseEvent":
        return f"🚀 Published a release in {link}"
    if kind == "WatchEvent":
        return f"⭐ Starred {link}"
    if kind == "ForkEvent":
        return f"🍴 Forked {link}"
    return None


def build_lines(events, limit=5):
    lines = []
    for event in events:
        if event["repo"]["name"].lower() == f"{USER}/{USER}".lower():
            continue
        line = describe(event)
        if line:
            line = f"- {line} · {event['created_at'][:10]}"
            if line not in lines:
                lines.append(line)
        if len(lines) == limit:
            break
    return lines or ["- No recent public activity yet."]


def main():
    headers = {"User-Agent": USER, "Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    url = f"https://api.github.com/users/{USER}/events/public?per_page=100"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=30) as response:
        events = json.load(response)
    with open("README.md", encoding="utf-8") as handle:
        readme = handle.read()
    if START not in readme or END not in readme:
        raise SystemExit("ACTIVITY markers are missing from README.md")
    block = START + "\n" + "\n".join(build_lines(events)) + "\n" + END
    updated = re.sub(f"{START}.*?{END}", lambda _: block, readme, flags=re.S)
    with open("README.md", "w", encoding="utf-8") as handle:
        handle.write(updated)


if __name__ == "__main__":
    main()
