#!/usr/bin/env python3
"""Take this week's snapshot: for each software category, the GitHub projects that agents can drive.

    python collect.py            writes data/YYYY-MM-DD.json and queue.json

Only projects someone has reviewed (reviewed.json) are counted. Raw search results include spam, look-alike
downloads and plain mismatches, so anything new goes to queue.json until a person or an agent has looked at it.

Uses GitHub's public search. Set GITHUB_TOKEN to raise the rate limit. Standard library only.
"""

import datetime
import json
import os
import pathlib
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).parent
#: The project has to say it is for agents, in its name, description or topics.
AGENTS = re.compile(r"\b(ai[- ]agents?|agents?|agentic|agent[- ]native|mcp|claude|codex|gemini cli|llms?|agent skills?|skills?)\b", re.I)
#: Lists and courses are about tools, not tools.
NOT_TOOLS = re.compile(r"\b(awesome|curated list|course|tutorial|learn|roadmap|interview|jailbreak|captcha)\b", re.I)
FLOOR = 25


def call(query: str, token: str | None, per_page: int = 30) -> list[dict]:
    url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
        {"q": query, "sort": "stars", "per_page": per_page})
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "agent-native-index"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(2.2)  # search allows 30 calls a minute
                return json.load(r)["items"]
        except urllib.error.HTTPError as e:
            if e.code not in (403, 429, 502, 503) or wait is None:
                raise
            time.sleep(wait)
    return []


def row(r: dict) -> dict:
    return {"repo": r["full_name"], "stars": r["stargazers_count"], "forks": r["forks_count"], "created": r["created_at"][:10],
            "pushed": r["pushed_at"][:10], "license": (r["license"] or {}).get("spdx_id"),
            "about": " ".join((r["description"] or "").split())[:160]}


def main() -> int:
    token, today = os.environ.get("GITHUB_TOKEN"), datetime.date.today()
    reviewed = json.loads((HERE / "reviewed.json").read_text(encoding="utf-8"))
    wanted = sorted({r for v in reviewed["yes"].values() for r in v})
    facts: dict[str, dict] = {}
    for i in range(0, len(wanted), 15):
        for r in call(" ".join(f"repo:{x}" for x in wanted[i:i + 15]), token):
            facts[r["full_name"].lower()] = row(r)
    gone = [r for r in wanted if r.lower() not in facts]
    if len(gone) > len(wanted) // 5:
        print(f"{len(gone)} of {len(wanted)} reviewed projects did not come back; not writing a bad snapshot", file=sys.stderr)
        return 1

    known = {r.lower() for r in wanted + reviewed["no"]}
    snap, queue = {"date": today.isoformat(), "missing": gone, "categories": []}, {}
    recent = f"in:name,description,topics pushed:>{today - datetime.timedelta(days=120)} stars:>={FLOOR}"
    for c in json.loads((HERE / "categories.json").read_text(encoding="utf-8")):
        want, new = re.compile(c["match"], re.I), {}
        for q in c["queries"]:
            for r in call(f"{q} {recent}", token):
                text = f"{r['name'].replace('-', ' ')} {r['description'] or ''}"
                agents = c.get("agents_optional") or AGENTS.search(text + " " + " ".join(r.get("topics") or []))
                if (r["full_name"].lower() not in known and want.search(text) and agents and not NOT_TOOLS.search(text)
                        and not r["archived"] and not r["fork"]):
                    new[r["full_name"]] = row(r)
        rows = sorted((facts[r.lower()] for r in reviewed["yes"].get(c["name"], []) if r.lower() in facts),
                      key=lambda r: -r["stars"])
        snap["categories"].append({"name": c["name"], "people_use": c["people_use"], "projects": rows})
        queue[c["name"]] = sorted(new.values(), key=lambda r: -r["stars"])[:8]
        print(f"{c['name']:34} {len(rows):2} counted, {len(new):3} to review", flush=True)
    for path, obj in ((HERE / "data" / f"{snap['date']}.json", snap), (HERE / "queue.json", queue)):
        path.write_text(json.dumps(obj, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if gone:
        print("gone or renamed:", ", ".join(gone))
    return 0


if __name__ == "__main__":
    sys.exit(main())
