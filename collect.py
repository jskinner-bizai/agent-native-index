#!/usr/bin/env python3
"""Take a snapshot: for each software category, the GitHub projects that agents can drive.

    python collect.py            adds data/<UTC time>.json and rewrites queue.json

Only projects someone has reviewed (reviewed.json) are counted. Raw search results include spam, look-alike
downloads and plain mismatches, so anything new goes to queue.json until a person or an agent has looked at it.
Reviewed projects whose licence, description, name or archived state changed go to the queue too.

Uses GitHub's public API. Set GITHUB_TOKEN to raise the rate limit. Standard library only.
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
API = "https://api.github.com/"
STAMP = "%Y-%m-%dT%H%M%SZ"
#: The project has to say it is for agents, in its name, description or topics.
AGENTS = re.compile(r"\b(ai[- ]agents?|agents?|agentic|agent[- ]native|mcp|claude|codex|gemini cli|llms?|agent skills?|skills?)\b", re.I)
#: Lists and courses are about tools, not tools.
NOT_TOOLS = re.compile(r"\b(awesome|curated list|course|tutorial|learn|roadmap|interview|jailbreak|captcha)\b", re.I)
FLOOR, ACTIVE_DAYS, QUEUE = 25, 120, 8


def get(path: str, token: str | None) -> dict | None:
    """One API call. None means GitHub says there is nothing there."""
    req = urllib.request.Request(API + path, headers={"Accept": "application/vnd.github+json", "User-Agent": "agent-native-index"})
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                time.sleep(2.2 if token else 6.5)  # search allows 30 calls a minute, or 10 without a token
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (404, 410, 422, 451):
                return None
            if e.code not in (403, 429, 502, 503) or wait is None:
                raise
            time.sleep(wait)
    return None


def search(query: str, token: str | None) -> tuple[list[dict], bool]:
    """Results, and whether GitHub finished the search. It can time out and return only part of the answer."""
    path = "search/repositories?" + urllib.parse.urlencode({"q": query, "sort": "stars", "per_page": 30})
    found: dict[int, dict] = {}
    for _ in range(3):
        page = get(path, token)
        if page is None:
            break
        found.update({r["id"]: r for r in page["items"]})
        if not page.get("incomplete_results"):
            return list(found.values()), True
    return list(found.values()), False


def lookup(repo: str, known_id: int | None, token: str | None) -> dict | None:
    """Ask for one project directly. The numeric id still works after a rename."""
    try:
        return get(f"repositories/{known_id}" if known_id else f"repos/{repo}", token)
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"{repo}: {e}", file=sys.stderr)
        return None


def row(r: dict) -> dict:
    return {"repo": r["full_name"], "id": r["id"], "stars": r["stargazers_count"], "forks": r["forks_count"],
            "created": r["created_at"][:10], "pushed": r["pushed_at"][:10], "license": (r["license"] or {}).get("spdx_id"),
            "archived": r["archived"], "about": " ".join((r["description"] or "").split())}


def snapshots(folder: pathlib.Path) -> list[dict]:
    """Every snapshot, oldest first. The file name holds the capture time."""
    out = []
    for f in sorted(folder.glob("*.json")):
        at = datetime.datetime.strptime(f.stem, STAMP).replace(tzinfo=datetime.timezone.utc)
        out.append({**json.loads(f.read_text(encoding="utf-8")), "at": at})
    return out


def changes(seen: dict, now: dict, name: str) -> list[str]:
    """What is different from the version that was reviewed."""
    out = ["archived"] if now["archived"] else []
    if now["repo"].lower() != name.lower():
        out.append(f"renamed to {now['repo']}")
    if "license" in seen and seen["license"] != now["license"]:
        out.append(f"license was {seen['license']}, now {now['license']}")
    if "about" in seen and seen["about"] != now["about"]:
        out.append("description changed")
    return out


def main() -> int:
    token, now = os.environ.get("GITHUB_TOKEN"), datetime.datetime.now(datetime.timezone.utc)
    reviewed = json.loads((HERE / "reviewed.json").read_text(encoding="utf-8"))
    projects, yes, no = reviewed["projects"], reviewed["yes"], reviewed["no"]
    wanted = sorted({r for v in yes.values() for r in v})
    last = {}  # the last known row for each project, and the day it was seen
    for s in snapshots(HERE / "data"):
        for r in (r for c in s["categories"] for r in c["projects"]):
            last[r["repo"].lower()] = {**r, "stale_since": r.get("stale_since") or f"{s['at']:%Y-%m-%d}"}

    found: dict[str, dict] = {}
    for i in range(0, len(wanted), 15):
        for r in search(" ".join(f"repo:{x}" for x in wanted[i:i + 15]), token)[0]:
            found[r["full_name"].lower()] = r
    facts, missing = {}, []
    for name in wanted:
        r, known = found.get(name.lower()), projects[name].get("id")
        if r is None or (known and r["id"] != known):  # not in the results, or someone else now has the name
            r = lookup(name, known, token)
        if r:
            seen = projects[name].get("seen") or last.get(name.lower(), {})
            facts[name] = {**row(r), "changed": changes(seen, row(r), name), "repo": name}
            if r["full_name"].lower() != name.lower():
                facts[name]["moved_to"] = r["full_name"]
        else:
            missing.append(name)
            if name.lower() in last:
                facts[name] = {**last[name.lower()], "changed": ["not found"]}
    if len(missing) > len(wanted) // 5:
        print(f"{len(missing)} of {len(wanted)} reviewed projects did not come back; not writing a bad snapshot", file=sys.stderr)
        return 1
    for c, names in yes.items():
        for name in names:
            if name not in facts and projects[name]["license_class"] == "open":
                print(f"{name} is missing and was never recorded, so the leader of {c} is not known", file=sys.stderr)
                return 1

    snap = {"taken": now.isoformat(timespec="seconds"), "missing": missing, "incomplete": [], "categories": [],
            "trigger": "schedule" if os.environ.get("GITHUB_EVENT_NAME") == "schedule" else "manual"}
    queue = {}
    recent = f"in:name,description,topics pushed:>{now.date() - datetime.timedelta(days=ACTIVE_DAYS)} stars:>={FLOOR}"
    for c in json.loads((HERE / "categories.json").read_text(encoding="utf-8")):
        want, new = re.compile(c["match"], re.I), {}
        # Decisions are per category: a project settled in one can still be a candidate in another.
        settled = {r.lower() for r in [*yes.get(c["name"], []), *no.get(c["name"], {})]}
        for q in c["queries"]:
            results, complete = search(f"{q} {recent}", token)
            if not complete:
                snap["incomplete"].append(q)
            for r in results:
                text = f"{r['name'].replace('-', ' ')} {r['description'] or ''}"
                agents = c.get("agents_optional") or AGENTS.search(text + " " + " ".join(r.get("topics") or []))
                if (r["full_name"].lower() not in settled and want.search(text) and agents and not NOT_TOOLS.search(text)
                        and not r["archived"] and not r["fork"]):
                    new[r["full_name"]] = {"why": "new", **row(r)}
        rows = sorted((facts[r] for r in yes.get(c["name"], []) if r in facts), key=lambda r: -r["stars"])
        snap["categories"].append({"name": c["name"], "people_use": c["people_use"], "projects": rows})
        again = [{"why": "; ".join(r["changed"]), **{k: v for k, v in r.items() if k != "changed"}} for r in rows if r["changed"]]
        queue[c["name"]] = again + sorted(new.values(), key=lambda r: -r["stars"])[:QUEUE]
        print(f"{c['name']:34} {len(rows):2} reviewed, {len(again):2} changed, {len(new):3} new", flush=True)

    out = HERE / "data" / f"{now.strftime(STAMP)}.json"
    out.parent.mkdir(exist_ok=True)
    with out.open("x", encoding="utf-8") as f:  # "x" refuses to touch a file that is already there
        f.write(json.dumps(snap, indent=1, ensure_ascii=False) + "\n")
    (HERE / "queue.json").write_text(json.dumps(queue, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(out.name, f"({snap['trigger']})")
    if missing:
        print("not found:", ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
