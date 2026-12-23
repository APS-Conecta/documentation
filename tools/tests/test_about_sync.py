"""about-sync: each catalogue row's About box (description, homepage, topics) against fixture API responses."""

import contextlib
import io
import json
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_gen_catalogo_registro import catalogue, load_catalogue  # noqa: E402
from test_upstream import load  # noqa: E402

about_sync = load("about-sync")
CATALOGO = Path(__file__).resolve().parents[2] / "catalogo.yml"

TOTEM = load_catalogue(catalogue())[0]
APS_COMMON = {
    "repo": "aps-common",
    "kind": "shared-library",
    "role": "Reglas de texto compartidas.",
    "manuals": ["desarrollo/aps-common.md", "desarrollo/desarrollo-de-aplicaciones.md"],
}
# The spec's About box for a Nextcloud app (APS-Conecta/.github#22, «Catalogue and About»).
TOTEM_ABOUT = {
    "description": "Turnos de atención.",
    "homepage": "https://aps-conecta.github.io/documentation/desarrollo/totem.html",
    "topics": ["aps-conecta", "atencion-primaria", "chile", "nextcloud", "nextcloud-app", "salud"],
}
# One drifting value per field, as the API returns it.
DRIFT = {"description": "Old role.", "homepage": None, "topics": ["cesfam", "chile", "nextcloud"]}
# The About box the aps-common row asks for: a row that is not a Nextcloud app.
APS_COMMON_ABOUT = {
    "description": "Reglas de texto compartidas.",
    "homepage": "https://aps-conecta.github.io/documentation/desarrollo/aps-common.html",
    "topics": ["aps-conecta", "atencion-primaria", "chile", "salud"],
}
TOTEM_PATCH = "repos/APS-Conecta/totem"
TOTEM_TOPICS = "repos/APS-Conecta/totem/topics"


class FakeGitHub:
    """Answers about-sync's `gh api` calls from repository payloads and applies its writes."""

    def __init__(self, repos):
        self.repos = repos
        self.applies_writes = True
        self.writes = []
        self.reads = []

    def __call__(self, args):
        method = args[args.index("-X") + 1] if "-X" in args else "GET"
        path = next(a for a in args[1:] if a.startswith("repos/"))
        fields = [args[i + 1] for i, a in enumerate(args) if a == "-f"]
        name = path.split("/")[2]
        if method == "GET":
            self.reads.append(name)
            return json.dumps(self.repos[name])
        self.writes.append((method, path))
        if self.applies_writes and method == "PATCH":
            self.repos[name].update(f.split("=", 1) for f in fields)
        if self.applies_writes and method == "PUT":
            self.repos[name]["topics"] = [f.split("=", 1)[1] for f in fields if f.startswith("names[]=")]
        return "{}"


def totem_repo(archived=False, **fields):
    return FakeGitHub({"totem": {**TOTEM_ABOUT, "archived": archived, **fields}})


def beside_drifting_aps_common(totem):
    """totem as given, then aps-common with a drifting description: the row that must still be written."""
    return FakeGitHub({
        "totem": totem,
        "aps-common": {**APS_COMMON_ABOUT, "description": DRIFT["description"], "archived": False},
    })


def run(rows, github, dry):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        about_sync.sync(rows, dry, github)
    return out.getvalue()


def drifting(out):
    """The repo: field pairs the report names as drifting."""
    return re.findall(r"\] (\S+: \w+) drifts", out)


class DriftReportTest(unittest.TestCase):
    def assert_only_aps_common_written(self, github, out):
        """The positive control: the aps-common row after totem's is still reported and written."""
        self.assertEqual(drifting(out), ["aps-common: description"])
        self.assertEqual(github.writes, [("PATCH", "repos/APS-Conecta/aps-common")])
        self.assertIn("aps-common: description written", out)
        self.assertIn("2 repositories, 1 with drift\n", out)

    def test_a_repo_in_sync_reports_no_drift_and_writes_nothing(self):
        github = beside_drifting_aps_common({**TOTEM_ABOUT, "archived": False})
        out = run([TOTEM, APS_COMMON], github, dry=False)
        self.assertIn("totem: in sync", out)
        self.assert_only_aps_common_written(github, out)

    def test_each_drifting_field_is_reported_alone_in_dry_run(self):
        for field, value in DRIFT.items():
            with self.subTest(field=field):
                github = totem_repo(**{field: value})
                out = run([TOTEM], github, dry=True)
                self.assertEqual(drifting(out), [f"totem: {field}"])
                self.assertIn("1 repositories, 1 with drift (dry-run)", out)
                self.assertEqual(github.writes, [])

    def test_topics_in_another_order_are_not_drift(self):
        github = totem_repo(topics=list(reversed(TOTEM_ABOUT["topics"])))
        self.assertIn("totem: in sync", run([TOTEM], github, dry=True))

    def test_a_row_that_is_not_a_nextcloud_app_wants_only_the_shared_topics(self):
        github = FakeGitHub({"aps-common": {**APS_COMMON_ABOUT, "archived": False}})
        self.assertIn("aps-common: in sync", run([APS_COMMON], github, dry=True))

    def test_an_app_in_design_row_wants_the_nextcloud_topics_too(self):
        ia = next(r for r in load_catalogue(CATALOGO.read_text(encoding="utf-8")) if r["repo"] == "ia")
        row = {**ia, "kind": "app-in-design"}
        github = FakeGitHub({"ia": {
            "description": row["role"],
            "homepage": "https://aps-conecta.github.io/documentation/desarrollo/ia.html",
            "topics": TOTEM_ABOUT["topics"],
            "archived": False,
        }})
        self.assertIn("ia: in sync", run([row], github, dry=True))

    def test_an_archived_repo_is_skipped_even_when_it_drifts(self):
        github = beside_drifting_aps_common({**TOTEM_ABOUT, "archived": True, **DRIFT})
        out = run([TOTEM, APS_COMMON], github, dry=False)
        self.assertIn("totem: archived, skipped", out)
        self.assert_only_aps_common_written(github, out)


class WriteTest(unittest.TestCase):
    def test_a_write_sets_every_drifting_field_and_reads_it_back(self):
        github = totem_repo(**DRIFT)
        out = run([TOTEM], github, dry=False)
        about = {key: github.repos["totem"][key] for key in TOTEM_ABOUT}
        self.assertEqual({**about, "topics": sorted(about["topics"])}, TOTEM_ABOUT)
        self.assertIn("totem: description, homepage, topics written", out)
        self.assertIn("1 repositories, 1 with drift\n", out)
        self.assertEqual(github.reads, ["totem", "totem"])

    def test_a_write_touches_only_the_drifting_field(self):
        for field, call in (("homepage", ("PATCH", TOTEM_PATCH)), ("topics", ("PUT", TOTEM_TOPICS))):
            with self.subTest(field=field):
                github = totem_repo(**{field: DRIFT[field]})
                run([TOTEM], github, dry=False)
                self.assertEqual(github.writes, [call])
                self.assertEqual(github.repos["totem"][field], TOTEM_ABOUT[field])

    def test_a_write_that_does_not_hold_fails(self):
        github = totem_repo(topics=DRIFT["topics"])
        github.applies_writes = False
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as stop:
            run([TOTEM], github, dry=False)
        self.assertEqual(stop.exception.code, 1)
        self.assertIn("totem: topics still drift after the write", err.getvalue())


class CatalogueRosterTest(unittest.TestCase):
    def test_only_catalogue_rows_are_read_never_an_out_of_scope_repo(self):
        rows = load_catalogue(catalogue(out_of_scope="[aps-conecta-web]"))
        github = totem_repo()
        run(rows, github, dry=True)
        self.assertEqual(github.reads, ["totem"])


if __name__ == "__main__":
    unittest.main()
