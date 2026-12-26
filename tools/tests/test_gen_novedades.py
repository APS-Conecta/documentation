# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-novedades: each repository's released versions, from its NOVEDADES.md and, for the suite, its release notes."""

import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_gen_errores import release  # noqa: E402
from test_upstream import fixture_org, load  # noqa: E402

gen = load("gen-novedades")

CLONED = "2026-12-20T12:00:00Z"
TITLE = "# Novedades de Tótem\n\n"
OLD = "## 0.1.0 - 2026-12-01\n\n- Primera versión publicada.\n"
NEW = "## 0.2.0 - 2026-12-10\n\n- «Llamar de nuevo» repite el llamado.\n\n"
SPDX = "<!-- SPDX-FileCopyrightText: 2026 APS Conecta -->\n<!-- SPDX-License-Identifier: AGPL-3.0-or-later -->\n"
V1, V2 = release("v0.1.0", "2026-12-01T10:00:00Z"), release("v0.2.0", "2026-12-10T10:00:00Z")

# A release's notes as gestion-aio@a60c04a8 .github/workflows/aps-release.yml:677 writes them.
INSTALL = ("Instala APS Conecta Gestión en una máquina limpia con este comando: curl -fsSL "
           "https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash")
# Lines of v0.0.0-ci.719, as aps/release/novedades.sh collects them.
LISTS = ("Novedades para el personal\n- Deck, Notas y Tareas ya no vienen con la suite.\n\n"
         "Para administradores\n- El servidor pasa de {}Nextcloud{} 34.0.5 a 34.0.7, la corrección más reciente de la "
         "versión 34.\n")


class NovedadesTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "novedades"
        self.log = ""

    def build(self, text, releases, repo="totem", refused=False) -> str:
        """The page of a repository cloned at CLONED with this NOVEDADES.md (None: without one) and these releases."""
        def api(path, jq):
            self.assertIn(f"/{repo}/releases", path)
            if refused:
                return subprocess.CompletedProcess([], 1, "", "gh: could not resolve host: api.github.com")
            return subprocess.CompletedProcess([], 0, "".join(json.dumps(r) + "\n" for r in releases), "")

        files = {f"{repo}/.git/HEAD": "ref: refs/heads/main\n"} | ({} if text is None else {f"{repo}/NOVEDADES.md": text})
        rows = [{"repo": repo, "kind": "nextcloud-app"}, {"repo": "aps-common", "kind": "shared-library"}]
        log = io.StringIO()
        with fixture_org(files) as org, contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            os.utime(org / repo / ".git" / "HEAD", (datetime.fromisoformat(CLONED).timestamp(),) * 2)
            try:
                gen.generate(rows, self.out, api)
            finally:
                self.log = log.getvalue()
        self.assertEqual([p.name for p in self.out.iterdir()], [f"{repo.lower()}.md"])
        return (self.out / f"{repo.lower()}.md").read_text(encoding="utf-8")

    def refusal(self, *args, **more) -> str:
        with self.assertRaises(SystemExit) as raised:
            self.build(*args, **more)
        self.assertNotIn(raised.exception.code, (0, None))
        self.assertFalse(self.out.exists())
        return f"{self.log}{raised.exception.code}"

    def test_the_page_is_the_file_without_its_licence_lines(self):
        self.assertEqual(self.build(SPDX + TITLE + NEW + OLD, [V1, V2]), TITLE + NEW + OLD)

    def test_a_released_version_without_a_section_fails_with_its_name(self):
        for case, text in {"no section": TITLE + OLD, "a heading of another shape": TITLE + "## v0.2.0\n\n" + OLD}.items():
            with self.subTest(case):
                error = self.refusal(text, [V1, V2])
                self.assertIn("ERROR: totem 0.2.0: ", error)
                self.assertNotIn("totem 0.1.0", error)
        with self.subTest("no NOVEDADES.md"):
            error = self.refusal(None, [V1, V2])
            self.assertIn("ERROR: totem 0.1.0: ", error)
            self.assertIn("ERROR: totem 0.2.0: ", error)

    def test_a_version_without_its_release_waits_out_of_the_page(self):
        for case, releases in {"no release": [V1], "a draft": [V1, V2 | {"draft": True}],
                               "a prerelease": [V1, V2 | {"prerelease": True}]}.items():
            with self.subTest(case):
                self.assertEqual(self.build(TITLE + NEW + OLD, releases), TITLE + OLD)
                self.assertIn("totem 0.2.0: ", self.log)

    def test_a_release_newer_than_the_checkout_fails_nothing(self):
        later, same = "2026-12-20T12:00:01Z", CLONED
        self.assertEqual(self.build(TITLE + OLD, [V1, release("v0.2.0", later)]), TITLE + OLD)
        self.assertIn("totem 0.2.0: ", self.log)
        self.assertEqual(self.build(TITLE + NEW + OLD, [V1, release("v0.2.0", later)]), TITLE + NEW + OLD)
        self.out.joinpath("totem.md").unlink()
        self.out.rmdir()
        self.assertIn("ERROR: totem 0.2.0: ", self.refusal(TITLE + OLD, [V1, release("v0.2.0", same)]))

    def test_the_suites_newer_releases_bring_their_own_notes_newest_first(self):
        third = release("v0.3.0", "2026-12-11T03:00:00Z") | {"body": f"{INSTALL}\n\n{LISTS.format('', '')}"}
        fourth = release("v0.4.0", "2026-12-21T03:00:00Z") | {"body": f"{INSTALL}\r\n\r\nPara administradores\r\n- Una.\r\n"}
        page = self.build(TITLE + NEW + OLD, [fourth, V2, third, V1], repo="gestion-aio")
        self.assertEqual(page, (
            f"{TITLE}## 0.4.0 - 2026-12-21\n\nPara administradores\n- Una.\n\n"
            f"## 0.3.0 - 2026-12-11\n\n{LISTS.format('{vendor}`', '`')}\n{NEW}{OLD}"))

    def test_a_suite_release_with_no_line_says_so(self):
        for body in (INSTALL, f"{INSTALL}\n\n", "", None):
            with self.subTest(body=body):
                page = self.build(TITLE + OLD, [V1, V2 | {"body": body}], repo="gestion-aio")
                self.assertEqual(page, f"{TITLE}## 0.2.0 - 2026-12-10\n\nSin cambios visibles.\n\n{OLD}")

    def test_an_older_suite_release_without_a_section_fails(self):
        error = self.refusal(TITLE + NEW, [V1 | {"body": INSTALL}, V2], repo="gestion-aio")
        self.assertIn("ERROR: gestion-aio 0.1.0: ", error)

    def test_the_rename_leaves_nextclouds_own_things_alone(self):
        for text, page in {
            "El menú se puede instalar también en Nextcloud 35.": "también en {vendor}`Nextcloud` 35.",
            "Igual que en la aplicación original de Nextcloud.": "original de {vendor}`Nextcloud`.",
            "«Assistant», el asistente de inteligencia artificial de Nextcloud, no viene.":
                "inteligencia artificial de {vendor}`Nextcloud`, no",
            "Ya no nombra al Asistente de Nextcloud, que la suite no incluye.": "Asistente de {vendor}`Nextcloud`, que",
            "Empieza con el indicador de carga de Nextcloud.": "carga de Nextcloud.",
        }.items():
            with self.subTest(text):
                self.assertIn(page, self.build(f"{TITLE}{OLD}- {text}\n", [V1]))

    def test_the_build_stops_when_github_does_not_answer(self):
        self.assertIn("could not resolve host", self.refusal(TITLE + OLD, [], refused=True))


class PagesTest(unittest.TestCase):
    def test_each_page_of_the_site_is_the_text_the_generator_writes(self):
        folder = gen.u.ROOT / "proyecto" / "novedades"
        owed = {gen.u.slug_for(row["repo"]) for row in gen.owed(gen.u.catalogue_rows())}
        self.assertEqual({page.stem for page in folder.glob("*.md")} - {"index"}, owed)
        for slug in sorted(owed):
            with self.subTest(slug):
                body = re.sub(r"\A---\n.*?\n---\n", "", (folder / f"{slug}.md").read_text(encoding="utf-8"), flags=re.S)
                self.assertEqual(body, f"```{{include}} ../../_generated/novedades/{slug}.md\n```\n")


if __name__ == "__main__":
    unittest.main()
