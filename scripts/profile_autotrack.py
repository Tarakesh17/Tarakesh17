#!/usr/bin/env python3
"""Rewrite the profile README project table from the GitHub API.

Only repos that pass the quality filter are published, so the profile never shows a
placeholder description. Everything skipped is reported with the `gh repo edit` command
that would make it eligible — fix the repo, not the table.

    python3 profile_autotrack.py --user Tarakesh17 --readme README.md
    python3 profile_autotrack.py --user Tarakesh17 --readme README.md --check

Exit: 0 written or already current, 1 stale under --check, 2 error.

The table is bounded by these markers, which must already exist in the README:

    <!-- RECENT_PROJECTS:START -->
    <!-- RECENT_PROJECTS:END -->

No timestamp is written into the block on purpose: a synced-at line changes every run and
forces a bot commit every time the cron fires.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

START = "<!-- RECENT_PROJECTS:START -->"
END = "<!-- RECENT_PROJECTS:END -->"

# Descriptions that mean "not written yet". Publishing these is worse than an empty row.
PLACEHOLDER = re.compile(
    r"^(g{2,}|g+|test(ing)?|new repo|my repo|upload|untitled|todo|wip|stuff|project|dummy|"
    r"sample|go through.*|check.*|see repo|x{2,}|\.+|-$)$",
    re.IGNORECASE,
)

MAX_DESC = 96


def api(url: str, token: str | None) -> list[dict]:
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    req.add_header("User-Agent", "profile-autotrack")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def clean(text: str) -> str:
    """One line, pipe-safe, cut on a word boundary so the table never ends mid-word."""
    text = re.sub(r"\s+", " ", text or "").strip().replace("|", "/")
    if len(text) > MAX_DESC:
        cut = text[:MAX_DESC].rsplit(" ", 1)[0].rstrip(" ,;:-.")
        text = cut + "…"
    return text


def why_skip(repo: dict, me: str, cutoff: datetime) -> str | None:
    name = repo["name"]
    desc = (repo.get("description") or "").strip()
    if name.lower() == me.lower():
        return "the profile repo itself"
    if repo.get("fork"):
        return "fork"
    if repo.get("archived"):
        return "archived"
    if not desc:
        return "no description"
    if PLACEHOLDER.match(desc) or len(desc) < 8 or desc.lower() == name.lower().replace("-", " "):
        return f'placeholder description ("{desc}")'
    pushed = datetime.fromisoformat(repo["pushed_at"].replace("Z", "+00:00"))
    if pushed < cutoff:
        return "nothing pushed in the window"
    return None


def render(repos: list[dict]) -> str:
    if not repos:
        return "_No described repositories in the window — write a description and this fills in._"
    rows = [
        "| Project | What it does | Stack | Last push |",
        "|---|---|---|---|",
    ]
    for r in repos:
        lang = r.get("language") or "—"
        pushed = datetime.fromisoformat(r["pushed_at"].replace("Z", "+00:00"))
        rows.append(
            f'| [{r["name"]}]({r["html_url"]}) | {clean(r["description"])} '
            f"| `{lang}` | {pushed.strftime('%b %Y')} |"
        )
    return "\n".join(rows)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--user", required=True, help="GitHub username (the profile repo is skipped)")
    ap.add_argument("--readme", default="README.md")
    ap.add_argument("--limit", type=int, default=6, help="rows to publish (default 6)")
    ap.add_argument("--days", type=int, default=400, help="ignore repos idle longer than this")
    ap.add_argument("--check", action="store_true", help="exit 1 if the table is stale")
    args = ap.parse_args()

    try:
        with open(args.readme, encoding="utf-8") as fh:
            original = fh.read()
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    if START not in original or END not in original:
        print(f"error: {args.readme} has no {START} / {END} block", file=sys.stderr)
        return 2

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    try:
        repos = api(
            f"https://api.github.com/users/{args.user}/repos?sort=pushed&per_page=100", token
        )
    except (urllib.error.URLError, ValueError) as exc:
        print(f"error: GitHub API: {exc}", file=sys.stderr)
        return 2

    cutoff = datetime.now(timezone.utc) - timedelta(days=args.days)
    kept, skipped, extra = [], [], 0
    for repo in repos:
        reason = why_skip(repo, args.user, cutoff)
        if reason:
            skipped.append((repo["name"], reason))
        elif len(kept) < args.limit:
            kept.append(repo)
        else:
            extra += 1

    table = render(kept)
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    updated = pattern.sub(f"{START}\n{table}\n{END}", original, count=1)

    if updated == original:
        print(f"current: {len(kept)} published, {len(skipped)} skipped, {extra} beyond --limit")
        return 0
    if args.check:
        print(f"stale: would publish {len(kept)}, skip {len(skipped)}, {extra} beyond --limit")
        return 1
    with open(args.readme, "w", encoding="utf-8") as fh:
        fh.write(updated)
    print(f"wrote {args.readme}: {len(kept)} published, {len(skipped)} skipped, {extra} beyond --limit")

    for name, reason in skipped:
        if reason in {"the profile repo itself", "fork", "archived"}:
            continue
        print(f'  skip {name}: {reason}\n    gh repo edit {args.user}/{name} --description "..."')
    return 0


if __name__ == "__main__":
    sys.exit(main())
