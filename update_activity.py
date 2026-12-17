"""Update the Recent Activity section in README.md from GitHub Events + recently pushed repos."""

from __future__ import annotations

import json
import os
import re
import urllib.request

USERNAME = "PritamPalit-official"


def _github_get(url: str):
    headers = {
        "User-Agent": "PritamPalit-official-Activity-Updater",
        "Accept": "application/vnd.github+json",
    }
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _fetch_latest_commit(repo_name: str, head_sha: str = "") -> tuple[str, str]:
    """Return (commit_title, date_yyyy_mm_dd) for a repo or specific commit SHA."""
    try:
        if head_sha:
            data = _github_get(f"https://api.github.com/repos/{repo_name}/commits/{head_sha}")
            commit_obj = data.get("commit", {})
        else:
            arr = _github_get(f"https://api.github.com/repos/{repo_name}/commits?per_page=1")
            commit_obj = arr[0].get("commit", {}) if arr else {}
        msg = str(commit_obj.get("message", "")).split("\n")[0].strip()
        if len(msg) > 64:
            msg = msg[:61] + "..."
        date_str = str(commit_obj.get("author", {}).get("date", ""))[:10]
        return msg, date_str
    except Exception:
        return "", ""


def collect_activities(limit: int = 5) -> list[str]:
    entries: list[tuple[str, str, str]] = []  # (sort_ts, repo_name, formatted_line)
    seen_repos: set[str] = set()

    # 1. Most recently pushed repositories (always reflects real-time pushes including new repos)
    try:
        recent_repos = _github_get(f"https://api.github.com/users/{USERNAME}/repos?sort=pushed&per_page=12")
    except Exception as exc:
        print(f"Warning fetching recent repos: {exc}")
        recent_repos = []

    for r in recent_repos:
        repo_name = r["full_name"]
        if repo_name.lower() == f"{USERNAME}/{USERNAME}".lower() or repo_name in seen_repos:
            continue
        pushed_at = str(r.get("pushed_at", ""))
        date_str = pushed_at[:10]
        branch = r.get("default_branch", "main")
        msg, commit_date = _fetch_latest_commit(repo_name)
        shown_date = commit_date or date_str
        repo_url = r["html_url"]
        home = r.get("homepage") or ""
        live_tag = f" · [Live App]({home})" if home else ""
        if msg:
            line = f'- 📝 Pushed *"{msg}"* to [**{r["name"]}**]({repo_url}){live_tag} (`{branch}` · {shown_date})'
        else:
            line = f'- 🚀 Updated [**{r["name"]}**]({repo_url}){live_tag} (`{branch}` · {shown_date})'
        entries.append((pushed_at, repo_name, line))
        seen_repos.add(repo_name)
        if len(entries) >= limit:
            break

    # 2. Fallback to public events if repo list was unavailable
    if len(entries) < limit:
        try:
            events = _github_get(f"https://api.github.com/users/{USERNAME}/events/public?per_page=50")
        except Exception as exc:
            print(f"Warning fetching events: {exc}")
            events = []

        for e in events:
            if len(entries) >= limit:
                break
            repo_name = e["repo"]["name"]
            if repo_name.lower() == f"{USERNAME}/{USERNAME}".lower() or repo_name in seen_repos:
                continue
            repo_url = f"https://github.com/{repo_name}"
            ev_type = e.get("type", "")
            payload = e.get("payload", {})
            created_at = str(e.get("created_at", ""))
            date_str = created_at[:10]
            short = repo_name.split("/")[-1]
            line = ""

            if ev_type == "PushEvent":
                commits = payload.get("commits", [])
                if commits:
                    msg = str(commits[0].get("message", "")).split("\n")[0].strip()[:64]
                else:
                    msg, _ = _fetch_latest_commit(repo_name, str(payload.get("head", "")))
                branch = str(payload.get("ref", "")).replace("refs/heads/", "") or "main"
                if msg:
                    line = f'- 📝 Pushed *"{msg}"* to [**{short}**]({repo_url}) (`{branch}` · {date_str})'
                else:
                    line = f'- 🚀 Pushed update to [**{short}**]({repo_url}) (`{branch}` · {date_str})'
            elif ev_type == "CreateEvent" and payload.get("ref_type") == "repository":
                line = f"- 🎉 Created repository [**{short}**]({repo_url}) ({date_str})"

            if line:
                entries.append((created_at, repo_name, line))
                seen_repos.add(repo_name)

    entries.sort(key=lambda x: x[0], reverse=True)
    formatted = [item[2] for item in entries[:limit]]
    if not formatted:
        formatted.append("- No recent activity found.")
    return formatted


def main() -> None:
    activity_lines = collect_activities(limit=5)
    activity_text = "\n".join(activity_lines)
    readme_path = "README.md"
    if not os.path.exists(readme_path):
        raise FileNotFoundError("README.md not found")

    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()

    pattern = r"(<!--START_SECTION:activity-->)(.*?)(<!--END_SECTION:activity-->)"
    new_content = re.sub(pattern, f"\\1\n{activity_text}\n\\3", content, flags=re.DOTALL)

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Updated Recent Activity:\n" + activity_text)


if __name__ == "__main__":
    main()
