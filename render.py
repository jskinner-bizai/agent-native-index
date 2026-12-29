#!/usr/bin/env python3
"""Rebuild README.md from the newest snapshot in data/ and the decisions in reviewed.json. Standard library only."""

import html
import json
import pathlib
import re
import sys

from collect import snapshots

HERE = pathlib.Path(__file__).parent
LOW, HIGH = 1000, 10000
TIERS = [("Under 1k", f"the leading project has fewer than {LOW:,} stars"),
         ("1k to 10k", f"the leading project has {LOW:,} to {HIGH - 1:,} stars"),
         ("10k and up", f"the leading project has {HIGH:,} stars or more")]


def tier(stars: int) -> int:
    return 0 if stars < LOW else 1 if stars < HIGH else 2


def k(n: int) -> str:
    return f"{n:,}"


def esc(text: str) -> str:
    """Anything fetched from GitHub is shown as plain text, never as Markdown, HTML, math or a link."""
    text = re.sub(r"[\u200e\u200f\u202a-\u202e\u2066-\u2069]", "", " ".join(text.split()))
    text = re.sub(r"([\\`*_\[\]|~@!#])", r"\\\1", html.escape(text, quote=False))
    return text.replace("$", "&#36;").replace("://", "\\://").replace("www.", "www\\.")


def short(text: str, size: int = 160) -> str:
    if len(text) <= size:
        return text
    cut = text[:size]
    return (cut.rsplit(" ", 1)[0] if " " in cut[size // 2:] else cut).rstrip(" ,;:.") + "..."


def link(r: dict) -> str:
    return f"[{esc(r['repo'])}](https://github.com/{r.get('moved_to') or r['repo']})"


def stars(r: dict) -> str:
    return k(r["stars"]) + (f" (last seen {r['stale_since']})" if r.get("stale_since") else "")


def kind(p: dict) -> str:
    return p["kind"].replace("-", " ") + (f", needs {p['needs']}" if p.get("needs") else "")


def flags(r: dict) -> str:
    notes = ["archived"] if r.get("archived") else []
    notes += ["license changed, being checked again"] if any(c.startswith("license") for c in r.get("changed", [])) else []
    return f" ({', '.join(notes)})" if notes else ""


def week(snaps: list[dict]) -> tuple[dict, dict] | None:
    """The newest scheduled snapshot and the scheduled one about seven days before it. Manual ones are never compared."""
    planned = [s for s in snaps if s.get("trigger") == "schedule"]
    days = [((planned[-1]["at"] - s["at"]).total_seconds() / 86400, s) for s in planned]
    near = [(abs(d - 7), i) for i, (d, _) in enumerate(days) if 6 <= d <= 8]
    return (planned[-1], days[min(near)[1]][1]) if near else None


def rows(snap: dict) -> dict[str, dict]:
    return {r["repo"].lower(): r for c in snap["categories"] for r in c["projects"]}


def main() -> int:
    snaps = snapshots(HERE / "data")
    if not snaps:
        print("no snapshot yet, run collect.py first", file=sys.stderr)
        return 1
    now, facts, pair = snaps[-1], rows(snaps[-1]), week(snaps)
    reviewed = json.loads((HERE / "reviewed.json").read_text(encoding="utf-8"))
    projects = reviewed["projects"]
    gains = {}
    if pair:
        new, old = rows(pair[0]), rows(pair[1])
        gains = {n: r["stars"] - old[n]["stars"] for n, r in new.items()
                 if n in old and not r.get("stale_since") and not old[n].get("stale_since")}
        through = f"{pair[0]['at']:%b} {pair[0]['at'].day}"

    cats, counted, waiting, closed = [], {}, [], {}
    for c in json.loads((HERE / "categories.json").read_text(encoding="utf-8")):
        names = reviewed["yes"].get(c["name"], [])
        is_open = [n for n in names if projects[n]["license_class"] == "open"]
        waiting += [n for n in is_open if n.lower() not in facts]
        for n in names:
            if n not in is_open:
                closed.setdefault(n, []).append(c["name"])
        found = sorted(((n, facts[n.lower()]) for n in is_open if n.lower() in facts), key=lambda x: -x[1]["stars"])
        counted.update(found)
        cats.append({**c, "found": found, "lead": found[0][1]["stars"] if found else 0})
    cats.sort(key=lambda c: c["lead"])
    groups = [[c for c in cats if tier(c["lead"]) == i] for i in range(3)]

    def gain(name):
        return f"{gains[name.lower()]:+,}" if name.lower() in gains else ""

    before, after = (HERE / "ABOUT.md").read_text(encoding="utf-8").strip().split("<!-- tables -->")
    out = [
        "# Agent-native index", "",
        f"Open-source projects that an AI agent can use to do the work of {len(cats)} kinds of professional software, from CAD to "
        "bookkeeping. Each table shows the most-starred project per category. Refreshed every week.", "",
        f"**{now['at']:%B} {now['at'].day}, {now['at'].year}:** {len(cats)} categories, {len(counted)} projects counted. The leader has "
        f"under 1k stars in {len(groups[0])} categories, 1k to 10k in {len(groups[1])}, and 10k or more in {len(groups[2])}.", ""]
    stale = [r for r in counted.values() if r.get("stale_since")]
    if stale:
        out += [f"**Old numbers:** {len(stale)} project{'s' if len(stale) > 1 else ''} could not be fetched this time. The last known "
                "count is shown with its date: " + ", ".join(link(r) for r in stale) + ".", ""]
    if now.get("incomplete"):
        out += [f"GitHub returned only part of the results for {len(now['incomplete'])} of the discovery searches, so the review "
                "queue may be short.", ""]
    out += [before.strip(), ""]
    for (name, means), group in zip(TIERS, groups):
        out += [f"## {name}", "", f"{means[0].upper()}{means[1:]}.", "", "| Category | People use | Most-starred project | Kind | Stars |"
                + (f" Week to {through} |" if pair else ""), "|---|---|---|---|---:|" + ("---:|" if pair else "")]
        for c in group:
            n, r = c["found"][0] if c["found"] else (None, None)
            line = f"{link(r)}{flags(r)} | {kind(projects[n])} | {stars(r)} |" if r else "none counted yet | | |"
            out.append(f"| {c['name']} | {c['people_use']} | {line}" + (f" {gain(n) if n else ''} |" if pair else ""))
        out.append("")
    movers = sorted(((gains[n.lower()], n) for n in counted if gains.get(n.lower(), 0) > 0), key=lambda x: (-x[0], x[1]))[:10]
    if movers:
        out += [f"## Fastest growing, week to {through}", "", "| Project | Stars | Gained |", "|---|---:|---:|"]
        out += [f"| {link(counted[n])} | {stars(counted[n])} | +{k(g)} |" for g, n in movers] + [""]
    out += ["## Every project counted", ""]
    for c in sorted(cats, key=lambda c: c["name"].lower()):
        out += [f"<details><summary><b>{c['name']}</b> ({len(c['found'])})</summary>", ""]
        for n, r in c["found"]:
            p, what = projects[n], kind(projects[n])
            via = "" if p["kind"] == "skill" and p["via"] in ("skill", "skills") else f" Agents use its {p['via']}."
            out.append(f"- {link(r)}{flags(r)}, {stars(r)} stars. {what[0].upper()}{what[1:]}.{via}"
                       + (f' "{esc(short(r["about"]))}"' if r["about"] else ""))
        out += [] if c["found"] else ["Nothing counted yet."]
        out += ["", c["note"]] if c.get("note") else []
        out += ["", "</details>", ""]
    if closed:
        out += ["## Source available, not counted", "", "These fit a category, but the license on the part you would run limits who can use "
                "it or what for, or its source is not published. They are not in the tables or the totals.", ""]
        for n, where in sorted(closed.items(), key=lambda x: -facts.get(x[0].lower(), {"stars": 0})["stars"]):
            r = facts.get(n.lower())
            out.append(f"- {link(r or {'repo': n})}" + (f", {stars(r)} stars" if r else "")
                       + f" ({', '.join(where)}). {projects[n]['license_reason']}")
        out.append("")
    if waiting:
        out += ["Accepted since the last snapshot, so not counted until the next one: "
                + ", ".join(link({"repo": n}) for n in waiting) + ".", ""]
    out += [after.strip(), ""]
    (HERE / "README.md").write_text("\n".join(out), encoding="utf-8")
    print("README.md:", ", ".join(f"{len(g)} {t[0]}" for g, t in zip(groups, TIERS)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
