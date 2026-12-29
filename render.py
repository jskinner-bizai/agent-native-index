#!/usr/bin/env python3
"""Rebuild README.md from the snapshots in data/. Standard library only."""

import datetime
import json
import pathlib

HERE = pathlib.Path(__file__).parent
OPEN, TAKEN = 1000, 10000


def k(n: int) -> str:
    return f"{n:,}"


def link(r: dict) -> str:
    return f"[{r['repo']}](https://github.com/{r['repo']})"


def main() -> None:
    snaps = [json.loads(f.read_text(encoding="utf-8")) for f in sorted((HERE / "data").glob("*.json"))]
    now = snaps[-1]
    day = datetime.date.fromisoformat(now["date"])
    # Compare with the snapshot closest to a week ago.
    old = min((s for s in snaps[:-1]), default=None,
              key=lambda s: abs((day - datetime.date.fromisoformat(s["date"])).days - 7))
    was = {r["repo"]: r["stars"] for c in old["categories"] for r in c["projects"]} if old else {}
    gap = (day - datetime.date.fromisoformat(old["date"])).days if old else 0
    days = f"{gap} day{'' if gap == 1 else 's'}"

    def lead(c):
        return c["projects"][0]["stars"] if c["projects"] else 0

    def gain(r):
        return f"{r['stars'] - was[r['repo']]:+,}" if r["repo"] in was else ""

    cats = sorted(now["categories"], key=lead)
    groups = [("Open", f"nothing past {k(OPEN)} stars", [c for c in cats if lead(c) < OPEN]),
              ("Early", f"a leader between {k(OPEN)} and {k(TAKEN)}", [c for c in cats if OPEN <= lead(c) < TAKEN]),
              ("Taken", f"a leader past {k(TAKEN)}", [c for c in cats if lead(c) >= TAKEN])]
    out = [
        "# Agent-native index", "",
        "Which kinds of professional software already have an open-source version that AI agents can drive, and which are still "
        "wide open. Updated every week.", "",
        f"**{day:%B} {day.day}, {day.year}:** {len(cats)} categories. {len(groups[0][2])} open, {len(groups[1][2])} early, "
        f"{len(groups[2][2])} taken.", ""]
    for name, means, rows in groups:
        out += [f"## {name}: {means}", "", "| Category | People use | Leading agent-native project | Stars |"
                + (f" {days} |" if old else ""), "|---|---|---|---:|" + ("---:|" if old else "")]
        for c in rows:
            r = c["projects"][0] if c["projects"] else None
            out.append(f"| {c['name']} | {c['people_use']} | {link(r) if r else 'none found'} | {k(r['stars']) if r else ''} |"
                       + (f" {gain(r) if r else ''} |" if old else ""))
        out.append("")
    if old:
        movers = sorted({r["repo"]: r for c in cats for r in c["projects"] if r["repo"] in was}.values(),
                        key=lambda r: was[r["repo"]] - r["stars"])[:10]
        out += [f"## Fastest growing over {days}", "", "| Project | Stars | Gained |", "|---|---:|---:|"]
        out += [f"| {link(r)} | {k(r['stars'])} | {gain(r)} |" for r in movers] + [""]
    out += ["## Every project counted", ""]
    for c in sorted(cats, key=lambda c: c["name"]):
        out += [f"<details><summary><b>{c['name']}</b> ({len(c['projects'])})</summary>", ""]
        out += [f"- {link(r)}, {k(r['stars'])} stars. {r['about'].replace('<', '&lt;')}" for r in c["projects"]] or ["Nothing yet."]
        out += ["", "</details>", ""]
    out += [(HERE / "ABOUT.md").read_text(encoding="utf-8").strip(), ""]
    (HERE / "README.md").write_text("\n".join(out), encoding="utf-8")
    print("README.md:", ", ".join(f"{len(g[2])} {g[0].lower()}" for g in groups))


if __name__ == "__main__":
    main()
