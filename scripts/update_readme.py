#!/usr/bin/env python3
"""Regenerate the plugin table in README.md from the GitHub API.

Picks every public, non-archived, non-fork repo of the user that carries the
topic `ojs-plugin`. Supported OJS versions come from `stable-3_X*` branches
and `v3_X_*` release tags, the newest release is the highest version number
(not the most recently published one, since back-ports land after it).
"""

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USER = "RBoelter"
TOPIC = "ojs-plugin"
README = Path(__file__).resolve().parent.parent / "README.md"
START, END = "<!-- plugins:start -->", "<!-- plugins:end -->"

BRANCH_RE = re.compile(r"^stable-3_(\d+)")
TAG_RE = re.compile(r"^v?3_(\d+)_")
VERSION_RE = re.compile(r"^v?(\d+)[._](\d+)[._](\d+)[-._](\d+)$")
# "… for OJS, OMP and OPS 3.1 to 3.5" - the matrix already says that.
APPS_RE = re.compile(r",?\s+for (OJS|OMP|OPS)\b.*$")
APPS = ("ojs", "omp", "ops")


def api(path):
    req = urllib.request.Request(f"https://api.github.com{path}")
    req.add_header("Accept", "application/vnd.github+json")
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def version(tag):
    m = VERSION_RE.match(tag)
    return tuple(int(p) for p in m.groups()) if m else None


def plugin_info(repo):
    name = repo["name"]
    branches = [b["name"] for b in api(f"/repos/{USER}/{name}/branches?per_page=100")]
    releases = [r for r in api(f"/repos/{USER}/{name}/releases?per_page=100")
                if not r["draft"] and not r["prerelease"]]

    minors = {int(m.group(1)) for b in branches if (m := BRANCH_RE.match(b))}
    minors |= {int(m.group(1)) for r in releases if (m := TAG_RE.match(r["tag_name"]))}

    latest = "–"
    versioned = [(version(r["tag_name"]), r) for r in releases if version(r["tag_name"])]
    if versioned:
        v, rel = max(versioned, key=lambda x: x[0])
        latest = f"[{'.'.join(map(str, v))}]({rel['html_url']}) · {rel['published_at'][:7]}"

    desc = re.split(r":|\. ", repo["description"] or "")[0]
    desc = APPS_RE.sub("", desc).rstrip(".").strip()
    apps = ", ".join(a.upper() for a in APPS if a in repo["topics"])
    return {"link": f"[{name}]({repo['html_url']})", "desc": desc, "apps": apps,
            "minors": minors, "latest": latest}


def render():
    repos = [r for r in api(f"/users/{USER}/repos?per_page=100&type=owner")
             if TOPIC in r.get("topics", []) and not r["archived"] and not r["fork"]]
    # Popular plugins first, ties by name so the order is stable between runs.
    repos.sort(key=lambda r: (-r["stargazers_count"], r["name"].lower()))

    plugins = [plugin_info(r) for r in repos]
    columns = sorted(set().union(*(p["minors"] for p in plugins)))

    header = ["Plugin", "What it does", "For", *(f"3.{c}" for c in columns), "Latest"]
    align = [":--", ":--", ":--", *(":-:" for _ in columns), ":--"]
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(align) + " |"]
    for p in plugins:
        cells = ["✓" if c in p["minors"] else "" for c in columns]
        lines.append("| " + " | ".join([p["link"], p["desc"], p["apps"], *cells, p["latest"]]) + " |")
    return "\n".join(lines)


def main():
    text = README.read_text()
    if START not in text or END not in text:
        sys.exit(f"markers {START} / {END} missing in {README}")
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    new = f"{head}{START}\n{render()}\n{END}{tail}"
    if new != text:
        README.write_text(new)
        print("README.md updated")
    else:
        print("README.md unchanged")


if __name__ == "__main__":
    main()
