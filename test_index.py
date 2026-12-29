"""Offline tests: GitHub is replaced by a small fake. Run with: python -m unittest"""

import contextlib
import datetime
import io
import json
import os
import pathlib
import re
import tempfile
import unittest
import urllib.parse
from unittest import mock

import collect
import render

ROOT = pathlib.Path(__file__).parent


def repo(name, stars, n, about="An MCP server for mail and deals", spdx="MIT", **more):
    return {"full_name": name, "name": name.split("/")[1], "id": n, "stargazers_count": stars, "forks_count": 0, "topics": [],
            "created_at": "2026-01-01T00:00:00Z", "pushed_at": "2026-12-01T00:00:00Z", "license": {"spdx_id": spdx} if spdx else None,
            "archived": False, "fork": False, "description": about, **more}


def project(n, license_class="open", **more):
    return {"id": n, "kind": "app", "via": "MCP server", "license_class": license_class, "license_reason": "MIT",
            "seen": {"license": "MIT", "about": "An MCP server for mail and deals"}, **more}


class IndexTest(unittest.TestCase):
    def setUp(self):
        self.dir = pathlib.Path(self.enterContext(tempfile.TemporaryDirectory()))
        (self.dir / "data").mkdir()
        (self.dir / "ABOUT.md").write_text("intro\n<!-- tables -->\nmore", encoding="utf-8")
        self.write("categories.json", [
            {"name": "Mail", "people_use": "Gmail", "queries": ["mail"], "match": r"\bmail"},
            {"name": "Sales", "people_use": "Salesforce", "queries": ["deals"], "match": r"\bdeals"}])
        self.reviewed = {"yes": {"Mail": ["a/mail"], "Sales": ["b/crm", "c/crm"]}, "no": {},
                         "projects": {"a/mail": project(1), "b/crm": project(2), "c/crm": project(3)}}
        self.github = {r["full_name"]: r for r in (repo("a/mail", 500, 1), repo("b/crm", 12000, 2), repo("c/crm", 3000, 3))}
        self.finds, self.hidden, self.partial = [], set(), False
        for module in (collect, render):
            self.enterContext(mock.patch.object(module, "HERE", self.dir))
        self.enterContext(mock.patch.object(collect, "get", self.fake_get))
        self.enterContext(mock.patch.dict(os.environ, {"GITHUB_EVENT_NAME": "schedule"}))

    def write(self, name, obj):
        (self.dir / name).write_text(json.dumps(obj), encoding="utf-8")

    def fake_get(self, path, token):
        if not path.startswith("search/"):
            key = path.split("/", 1)[1]
            return next((r for r in self.github.values() if key in (str(r["id"]), r["full_name"])), None)
        q = urllib.parse.parse_qs(path.split("?")[1])["q"][0]
        names = re.findall(r"repo:(\S+)", q)
        items = [self.github[n] for n in names if n in self.github and n not in self.hidden] if names else self.finds
        return {"items": items, "incomplete_results": self.partial}

    def collect(self, at="2027-01-04T11:20:00"):
        self.write("reviewed.json", self.reviewed)
        clock = mock.Mock(wraps=datetime.datetime)
        clock.now.return_value = datetime.datetime.fromisoformat(at).replace(tzinfo=datetime.timezone.utc)
        self.err = io.StringIO()
        with (mock.patch.object(collect.datetime, "datetime", clock), contextlib.redirect_stdout(io.StringIO()),
              contextlib.redirect_stderr(self.err)):
            return collect.main()

    def render(self):
        self.write("reviewed.json", self.reviewed)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(render.main(), 0)
        return (self.dir / "README.md").read_text(encoding="utf-8")

    def add_more(self):
        """Five more projects, so that one missing is under the one in five that stops a run."""
        for i in range(5):
            self.reviewed["yes"]["Mail"].append(f"x/{i}")
            self.reviewed["projects"][f"x/{i}"] = project(10 + i)
            self.github[f"x/{i}"] = repo(f"x/{i}", 1, 10 + i)

    def files(self):
        return sorted(f.name for f in (self.dir / "data").iterdir())

    def queue(self):
        return json.loads((self.dir / "queue.json").read_text(encoding="utf-8"))

    def test_tier_boundaries(self):
        self.assertEqual([render.tier(n) for n in (0, 999, 1000, 9999, 10000)], [0, 0, 1, 1, 2])

    def test_project_missing_from_search_is_looked_up_directly(self):
        self.hidden = {"b/crm"}
        self.assertEqual(self.collect(), 0)
        self.assertIn("[b/crm](https://github.com/b/crm) | app | 12,000 |", self.render())

    def test_missing_leader_without_history_fails(self):
        del self.github["b/crm"]
        self.add_more()
        self.assertEqual(self.collect(), 1)
        self.assertIn("leader of Sales is not known", self.err.getvalue())
        self.assertEqual(self.files(), [])

    def test_missing_leader_is_carried_forward_with_its_date(self):
        self.add_more()
        self.collect("2027-01-04T11:20:00")
        del self.github["b/crm"]
        self.assertEqual(self.collect("2027-01-11T11:20:00"), 0)
        self.assertEqual(self.collect("2027-01-18T11:20:00"), 0)
        page = self.render()
        self.assertIn("| 12,000 (last seen 2027-01-04) |", page)
        self.assertIn("could not be fetched", page)
        self.assertEqual(self.queue()["Sales"][0]["why"], "not found")

    def test_incomplete_results_are_recorded_and_shown(self):
        self.partial = True
        self.assertEqual(self.collect(), 0)
        snap = json.loads((self.dir / "data" / self.files()[0]).read_text(encoding="utf-8"))
        self.assertEqual(snap["incomplete"], ["mail", "deals"])
        self.assertIn("only part of the results for 2", self.render())

    def test_snapshots_are_append_only(self):
        self.collect("2027-01-04T11:20:00")
        first = (self.dir / "data" / self.files()[0]).read_bytes()
        self.github["a/mail"]["stargazers_count"] = 501
        with self.assertRaises(FileExistsError):
            self.collect("2027-01-04T11:20:00")
        self.collect("2027-01-04T11:20:01")
        self.render()
        self.assertEqual(self.files(), ["2027-01-04T112000Z.json", "2027-01-04T112001Z.json"])
        self.assertEqual((self.dir / "data" / self.files()[0]).read_bytes(), first)

    def test_review_decisions_are_per_category(self):
        self.reviewed["no"] = {"Sales": {"z/other": "Not a CRM."}}
        self.finds = [self.github["a/mail"], repo("z/other", 90, 9)]
        self.collect()
        self.assertEqual([r["repo"] for r in self.queue()["Mail"]], ["z/other"])  # turned down in Sales only
        self.assertEqual([r["repo"] for r in self.queue()["Sales"]], ["a/mail"])  # accepted in Mail only

    def test_changed_projects_are_queued(self):
        self.github["a/mail"] = repo("a/mail", 500, 1, about="Now something else", spdx=None, archived=True)
        self.github["b/crm"]["full_name"] = "b/new-name"
        self.collect()
        self.assertEqual(self.queue()["Mail"][0]["why"], "archived; license was MIT, now None; description changed")
        self.assertEqual(self.queue()["Sales"][0]["why"], "renamed to b/new-name")
        page = self.render()
        self.assertIn("(archived, license changed, being checked again)", page)
        self.assertIn("https://github.com/b/new-name", page)

    def test_a_name_taken_over_by_someone_else_is_not_trusted(self):
        self.github = {"old": repo("b/moved", 12000, 2), "b/crm": repo("b/crm", 7, 99), "a/mail": self.github["a/mail"],
                       "c/crm": self.github["c/crm"]}
        self.collect()
        self.assertIn("https://github.com/b/moved) | app | 12,000 |", self.render())

    def test_fetched_text_is_escaped(self):
        self.github["a/mail"]["description"] = "[Demo](https://x.invalid) ![b](http://y) <b>hi</b> | `code` *bold* www.z.invalid $x$"
        self.collect()
        line = next(x for x in self.render().splitlines() if x.startswith("- [a/mail]"))
        self.assertIn(r"\[Demo\](https\://x.invalid) \!\[b\](http\://y) &lt;b&gt;hi&lt;/b&gt; \| \`code\` \*bold\* www\.z.invalid &#36;x&#36;", line)

    def test_only_scheduled_snapshots_a_week_apart_are_compared(self):
        with mock.patch.dict(os.environ, {"GITHUB_EVENT_NAME": "workflow_dispatch"}):
            self.collect("2027-01-04T11:20:00")
        self.collect("2027-01-11T11:20:00")
        self.assertNotIn("Week to", self.render())  # a week apart, but one was manual
        self.collect("2027-01-12T11:20:00")
        self.assertNotIn("Week to", self.render())  # both scheduled, but a day apart
        self.github["a/mail"]["stargazers_count"] = 540
        self.collect("2027-01-18T14:00:00")
        page = self.render()
        self.assertIn("Week to Jan 18", page)
        self.assertIn("| 540 | +40 |", page)
        self.assertIn("## Fastest growing", page)

    def test_negative_growth_is_not_called_growing(self):
        self.collect("2027-01-04T11:20:00")
        for r in self.github.values():
            r["stargazers_count"] -= 2
        self.collect("2027-01-11T11:20:00")
        page = self.render()
        self.assertIn("| 498 | -2 |", page)
        self.assertNotIn("Fastest growing", page)

    def test_restricted_license_is_listed_but_never_counted(self):
        self.reviewed["projects"]["b/crm"] = project(2, "restricted", license_reason="Paid for companies.")
        self.collect()
        page = self.render()
        top, closed = page.split("## Source available, not counted")
        self.assertNotIn("b/crm", top)
        self.assertIn("2 categories, 2 projects counted", top)
        self.assertIn("[c/crm](https://github.com/c/crm) | app | 3,000 |", top)
        self.assertIn("12,000 stars (Sales). Paid for companies.", closed)

    def test_editing_reviews_changes_the_page_without_a_snapshot(self):
        self.collect()
        self.reviewed["yes"]["Sales"].remove("b/crm")
        self.reviewed["yes"]["Mail"].append("n/new")
        self.reviewed["projects"]["n/new"] = project(8)
        page = self.render()
        self.assertNotIn("b/crm", page)
        self.assertIn("not counted until the next one: [n/new]", page)
        self.assertEqual(len(self.files()), 1)


class ReviewedFileTest(unittest.TestCase):
    def test_every_entry_is_complete(self):
        reviewed = json.loads((ROOT / "reviewed.json").read_text(encoding="utf-8"))
        names = [c["name"] for c in json.loads((ROOT / "categories.json").read_text(encoding="utf-8"))]
        self.assertEqual(list(reviewed["yes"]), names)
        self.assertLessEqual(set(reviewed["no"]), set(names))
        self.assertEqual({r for v in reviewed["yes"].values() for r in v}, set(reviewed["projects"]))
        for name, p in reviewed["projects"].items():
            self.assertIn(p["kind"], ("app", "connector", "hosted-client", "skill", "library"), name)
            self.assertIn(p["license_class"], ("open", "restricted", "unknown"), name)
            self.assertTrue(p["license_reason"] and p["via"], name)
            self.assertTrue(p.get("needs") or p["kind"] not in ("connector", "hosted-client"), name)
        for c, turned_down in reviewed["no"].items():
            self.assertFalse(set(turned_down) & set(reviewed["yes"][c]), c)


if __name__ == "__main__":
    unittest.main()
