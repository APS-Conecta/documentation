# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""guide-review: the guides behind the app the released suite brings, over recorded GitHub answers.

`gh` is a stand-in that answers from a table and writes down each call, so no test asks GitHub or writes an issue.
"""

import base64
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load, sandbox, u  # noqa: E402

review = load("guide-review")

GH = """#!/usr/bin/env python3
import json, os, sys
with open(os.environ["ASKED"], "a") as asked:
    print(json.dumps(sys.argv[1:]), file=asked)
if "--jq" not in sys.argv:  # a write
    sys.exit(0)
answer = json.load(open(os.environ["ANSWERS"])).get(sys.argv[3])
if answer is None:
    print('{"message": "Not Found"}')
    sys.exit("gh: Not Found (HTTP 404)")
if answer == "refused":
    sys.exit("gh: Resource not accessible by integration (HTTP 403)")
print(answer if isinstance(answer, str) else "\\n".join(map(json.dumps, answer)))
"""
SUITE = "repos/APS-Conecta/gestion-aio"
ISSUES = "repos/APS-Conecta/documentation/issues"
OPEN = f"{ISSUES}?state=open&creator=github-actions%5Bbot%5D&per_page=100"
PINS = {"farmacia": "v0.17.1", "totem": "v0.5.2", "side_menu": "v6.2.2", "files-fulltextsearch": "v34.0.6",
        "files-upload-guard": "v0.1.4"}
IMAGE = "aps/images/nextcloud/Dockerfile"


def releases(repo):
    return f"repos/APS-Conecta/{repo}/releases?per_page=100"


def published(*tags):
    """A repository's releases as GitHub lists them, newest first; a tag that ends in «-ci» is a prerelease."""
    return [{"tag_name": tag, "published_at": f"2026-12-{28 - n}T00:00:00Z", "draft": False,
             "prerelease": tag.endswith("-ci")} for n, tag in enumerate(tags)]


def pinned(tags):
    """The suite's list of apps: ours, each with its tag, and a store app, which has none."""
    return json.dumps([*({"id": repo, "source": "own", "repo": f"APS-Conecta/{repo}", "tag": tag}
                         for repo, tag in tags.items()), {"id": "calendar", "source": "store"}])


def suite_file(path, text, tag="v1.5.0"):
    """A file of the suite's release, in the base64 with line ends that GitHub sends."""
    return {f"{SUITE}/contents/{path}?ref={tag}": base64.encodebytes(text.encode()).decode()}


GITHUB = {
    releases("gestion-aio"): published("v1.6.0-ci", "v1.5.0", "v1.4.0"),
    **suite_file("aps/pins.json", pinned(PINS)),
    **suite_file(IMAGE, "FROM aio-nextcloud\nENV NEXTCLOUD_VERSION=34.0.7\n"),
    **{releases(repo): published(tag) for repo, tag in PINS.items()},
    releases("farmacia"): published("v0.17.2", "v0.17.1", "v0.9.0"),
    OPEN: [],
}


def guide(apps, version, text=""):
    return f"---\ntipo: guia\napps: [{', '.join(apps)}]\nversion: {version}\n---\n# Guía\n{text}"


BEHIND = {"usuario/farmacia": guide(["farmacia"], "Farmacia 0.16.0")}
BEHIND_LINE = "- `usuario/farmacia.md`: Farmacia 0.16.0, the suite brings 0.17.1 (newest release: 0.17.2)\n"
CURRENT = {"usuario/totem": guide(["totem"], "Tótem 0.5.2")}


class GuideReviewTest(unittest.TestCase):
    def review(self, pages, answers=None, issue=False):
        """What a review of these pages prints; the calls it made stay in self.asked."""
        with tempfile.TemporaryDirectory() as tmp, sandbox(gh=GH) as box:
            for name, text in pages.items():
                page = Path(tmp, f"{name}.md")
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text(text, encoding="utf-8")
            os.environ["ANSWERS"] = str(box / "answers")
            (box / "answers").write_text(json.dumps(GITHUB | (answers or {})), encoding="utf-8")
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                    review.main(issue, Path(tmp))
            finally:
                self.asked = [json.loads(line) for line in (box / "asked").read_text(encoding="utf-8").splitlines()]
        return out.getvalue()

    def writes(self):
        return [call for call in self.asked if "--jq" not in call]

    def test_one_guide_behind_opens_one_issue_for_the_agents(self):
        printed = self.review(BEHIND | CURRENT, issue=True)
        self.assertIn(BEHIND_LINE, printed)
        self.assertNotIn("totem", printed)
        (call,) = self.writes()
        self.assertEqual(call[:2], ["api", ISSUES])
        self.assertIn(f"title={review.TITLE}", call)
        self.assertIn("labels[]=ready-for-agent", call)
        body = next(arg for arg in call if arg.startswith("body="))
        self.assertIn(BEHIND_LINE, body)
        self.assertIn("v1.5.0", body)

    def test_none_behind_opens_nothing(self):
        for case, pages in {
            "at the suite's version, behind the app's newest": {"usuario/f": guide(["farmacia"], "Farmacia 0.17.1")},
            "ahead of the suite": {"desarrollo/f": guide(["farmacia"], "Farmacia 0.17.2")},
            "a later version only in the text": {"usuario/f": guide(["farmacia"], "Farmacia 0.17.1", "La 0.18.0 …")},
            "no version": {"usuario/ia": "---\ntipo: guia\napps: [ia]\n---\n# IA\n\nversion: 0.1\n"},
        }.items():
            with self.subTest(case):
                self.assertIn("No checked guide is behind", self.review(pages, issue=True))
                self.assertEqual(self.writes(), [])

    def test_versions_compare_as_numbers(self):
        self.assertIn("Farmacia 0.9.0, the suite brings 0.17.1",
                      self.review({"usuario/farmacia": guide(["farmacia"], "Farmacia 0.9.0")}))

    def test_an_open_issue_of_an_earlier_month_is_updated(self):
        opened = {OPEN: [{"number": 7, "title": "Another issue"}, {"number": 9, "title": review.TITLE}]}
        for pages, said in ((BEHIND, BEHIND_LINE), (CURRENT, "No checked guide is behind")):
            with self.subTest(said):
                self.review(pages, opened, issue=True)
                (call,) = self.writes()
                self.assertEqual(call[:4], ["api", "-X", "PATCH", f"{ISSUES}/9"])
                self.assertIn(said, call[-1])

    def test_a_run_by_hand_prints_the_list_and_writes_nothing(self):
        self.assertIn(BEHIND_LINE, self.review(BEHIND))
        self.assertEqual(self.writes(), [])

    def test_an_app_that_does_not_answer_is_not_checked(self):
        for answer in ("refused", []):
            with self.subTest(answer):
                printed = self.review(BEHIND | {"usuario/totem": guide(["totem"], "Tótem 0.4.0")},
                                      {releases("totem"): answer}, issue=True)
                listed, unchecked = printed.split("Not checked")
                self.assertIn("usuario/farmacia.md", listed)
                self.assertNotIn("totem", listed)
                self.assertIn("- `usuario/totem.md`: Tótem 0.4.0, no release of totem was read\n", unchecked)

    def test_none_behind_does_not_call_an_app_that_was_not_checked_up_to_date(self):
        printed = self.review({"usuario/totem": guide(["totem"], "Tótem 0.4.0")}, {releases("totem"): "refused"})
        self.assertEqual(printed, "No checked guide is behind the suite v1.5.0.\n\nNot checked:\n\n"
                                  "- `usuario/totem.md`: Tótem 0.4.0, no release of totem was read\n")

    def test_an_app_the_suite_does_not_pin_is_not_checked(self):
        printed = self.review(BEHIND, suite_file("aps/pins.json", pinned({"totem": "v0.5.2"})))
        self.assertNotIn("the suite brings", printed)
        self.assertIn("- `usuario/farmacia.md`: Farmacia 0.16.0, the suite's `aps/pins.json` does not name farmacia\n",
                      printed.split("Not checked")[1])

    def test_each_app_is_asked_once(self):
        self.review(BEHIND | {"administracion/farmacia": BEHIND["usuario/farmacia"]})
        self.assertEqual(sum(releases("farmacia") in call for call in self.asked), 1)

    def test_a_suite_that_does_not_answer_stops_the_run(self):
        for path in (releases("gestion-aio"), f"{SUITE}/contents/aps/pins.json?ref=v1.5.0"):
            with self.subTest(path), self.assertRaises(SystemExit) as stopped:
                self.review(BEHIND, {path: "refused"}, issue=True)
            self.assertIn("HTTP 403", str(stopped.exception))
            self.assertEqual(self.writes(), [])

    def test_a_page_of_several_apps_lists_only_the_ones_behind(self):
        apps = ["gestion-aio", "side_menu", "files-fulltextsearch", "files-upload-guard"]
        for version in ("Custom Menu 6.2.2, Búsqueda en archivos 34.0.5 y Protección de cargas 0.1.4",
                        "Custom Menu 6.2.2, Búsqueda en archivos 34.0.5 e Impedir cargas 0.1.4"):
            printed = self.review({"administracion/componentes": guide(apps, version)})
            self.assertIn("- `administracion/componentes.md`: Búsqueda en archivos 34.0.5, the suite brings 34.0.6\n",
                          printed)
            self.assertEqual(printed.count("the suite brings"), 1)

    def test_nextcloud_is_the_one_the_suite_ships(self):
        pages = {"usuario/primeros-pasos": guide(["gestion-aio"], "Nextcloud Server 34.0.5")}
        self.assertIn("Nextcloud Server 34.0.5, the suite brings 34.0.7\n", self.review(pages))
        base = suite_file(IMAGE, "FROM aio-nextcloud\n")  # the suite's image keeps the Nextcloud of AIO's
        aio = suite_file("Containers/nextcloud/Dockerfile", "ENV NEXTCLOUD_VERSION=34.0.5\n")
        self.assertIn("No checked guide is behind", self.review(pages, base | aio))
        self.assertIn("Not checked", self.review(pages, base))

    def test_a_suite_without_pins_brings_each_app_at_its_newest(self):
        printed = self.review(BEHIND, {releases("gestion-aio"): published("v1.4.0")})
        self.assertIn("Farmacia 0.16.0, the suite brings 0.17.2\n", printed)

    def test_a_version_of_another_shape_is_not_checked(self):
        one, two = ["farmacia"], ["farmacia", "totem"]
        for apps, version in ((one, "0.16.0"), (one, "Farmacia"), (one, "Farmacia 0.16.0 beta"),
                              (two, "Farmacia 0.16.0"), (one, "Farmacia 0.16.0 y Tótem 0.5.2")):
            with self.subTest(version):
                printed = self.review({"usuario/x": guide(apps, version)})
                self.assertIn(f"- `usuario/x.md`: `version: {version}` does not name each of its `apps`\n", printed)
                self.assertNotIn("the suite brings", printed)

    def test_the_version_of_every_page_of_the_site_is_read(self):
        found = review.guides(u.ROOT)
        self.assertGreater(len(found), 20)
        self.assertEqual([page for page, _, named in found if not named], [])

    def test_the_workflow_writes_only_issues_and_only_on_its_schedule(self):
        flow = yaml.safe_load((u.ROOT / ".github/workflows/guide-review.yml").read_text(encoding="utf-8"))
        self.assertEqual(flow["permissions"], {"contents": "read", "issues": "write"})
        self.assertEqual([job for job in flow["jobs"].values() if "permissions" in job], [])
        triggers = flow[True]  # YAML 1.1 reads the key `on` as true
        self.assertEqual(set(triggers), {"schedule", "workflow_dispatch"})
        self.assertRegex(triggers["schedule"][0]["cron"], r"^\d+ \d+ 1 \* \*$")
        (command,) = [step["run"] for job in flow["jobs"].values() for step in job["steps"]
                      if "guide-review.py" in step.get("run", "")]
        self.assertEqual(command.removeprefix("python3 tools/guide-review.py "),
                         "${{ github.event_name == 'schedule' && '--issue' || '' }}")


if __name__ == "__main__":
    unittest.main()
