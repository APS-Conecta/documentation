# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-errores: the known bugs of the public repositories, by app, over recorded GitHub answers."""

import contextlib
import io
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from markdown_it import MarkdownIt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import fixture_org, load  # noqa: E402

gen = load("gen-errores")

ORG = {"totem/appinfo/info.xml": "<info><id>totem</id><name>Tótem</name></info>"}
ROWS = [{"repo": repo} for repo in ("gestion-aio", "totem", "secreto", "aps-common", "documentation")]
HEADER = "| Qué pasa | Qué hacer mientras tanto | Corregido en |\n|---|---|---|\n"
NONE = "Por ahora no hay errores conocidos.\n"


def body(happens="No abre.", meanwhile="Espera.") -> str:
    """An issue body as the org's bug form writes it, line ends included."""
    return ("### What happened?\n\nInternal words.\n\n### Steps to reproduce\n\n_No response_\n\n"
            f"### Qué pasa\n\n{happens}\n\n### Qué hacer mientras tanto\n\n{meanwhile}\n").replace("\n", "\r\n")


def bug(text=None, closed=None, reason=None, labels=("bug",), **more) -> dict:
    """An issue as GitHub's REST API answers it; `closed` is its closing time."""
    return {"state": "closed" if closed else "open", "closed_at": closed, "state_reason": reason,
            "labels": [{"name": name} for name in labels], "body": body() if text is None else text, **more}


def release(tag, published, prerelease=False, draft=False) -> dict:
    return {"tag_name": tag, "published_at": published, "prerelease": prerelease, "draft": draft}


class ErroresTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "_generated" / "errores.md"
        self.asked = []
        self.log = ""

    def build(self, issues, releases=None, refused=None) -> str:
        """The table of these recorded answers (repository → list); `secreto` is private, and GitHub gives no answer
        for a path that holds `refused`."""
        def api(path, jq):
            self.asked.append(path)
            if refused and refused in path:
                return subprocess.CompletedProcess([], 1, "", "gh: Service Unavailable (HTTP 503)")
            if path.startswith("orgs/"):
                lines = [f"{row['repo']}\t{str(row['repo'] == 'secreto').lower()}" for row in ROWS]
            else:
                _, _, repo, kind = path.split("?")[0].split("/")
                answer = issues if kind == "issues" else releases or {}
                lines = [json.dumps(entry, ensure_ascii=False) for entry in answer.get(repo, [])]
            return subprocess.CompletedProcess([], 0, "".join(f"{line}\n" for line in lines), "")

        log = io.StringIO()
        with fixture_org(ORG), contextlib.redirect_stdout(log), contextlib.redirect_stderr(log):
            try:
                gen.generate(ROWS, self.out, api)
            finally:
                self.log = log.getvalue()
        return self.out.read_text(encoding="utf-8")

    def cell(self, text: str) -> str:
        """The HTML of the first cell of a bug whose «Qué pasa» is `text`."""
        page = self.build({"totem": [bug(body(happens=text))]})
        html = MarkdownIt("commonmark").enable("table").render(page)
        self.assertEqual(html.count("<tr>"), 2, html)
        return re.search(r"<td>(.*?)</td>", html, re.S).group(1)

    def test_the_bugs_go_under_their_app_in_the_order_of_the_catalogue(self):
        page = self.build({
            "totem": [bug(body("La pantalla queda en blanco.", "Cierra la ventana\r\ny ábrela.")), bug()],
            "gestion-aio": [bug(body("No llega el aviso."))],
        })
        self.assertEqual(page, (
            f"### La suite\n\n{HEADER}| No llega el aviso\\. | Espera\\. | Aún sin corregir |\n\n"
            f"### Tótem\n\n{HEADER}"
            "| La pantalla queda en blanco\\. | Cierra la ventana y ábrela\\. | Aún sin corregir |\n"
            "| No abre\\. | Espera\\. | Aún sin corregir |\n"
        ))

    def test_a_repository_without_an_app_shows_its_own_name(self):
        page = self.build({"aps-common": [bug()], "documentation": [bug()]})
        self.assertEqual(re.findall(r"^### (.*)$", page, re.M), ["aps-common", "Este sitio"])

    def test_a_bug_without_both_fields_never_appears(self):
        for case, text in {
            "no fields": "Internal words.",
            "no body": "",
            "one field": "### Qué pasa\n\nSolo este.\n",
            "an empty one": body(meanwhile=""),
            "one the form left out": body(meanwhile="_No response_"),
            "one with nothing to see": body(happens="\u200b\u202e"),
        }.items():
            with self.subTest(case):
                self.assertEqual(self.build({"totem": [bug(text)]}), NONE)
        with self.subTest("a null body"):
            self.assertEqual(self.build({"totem": [bug() | {"body": None}]}), NONE)

    def test_a_security_bug_never_appears_nor_is_counted(self):
        page = self.build({"totem": [bug(body("Reservado."), labels=("bug", "security-critical")), bug()]})
        self.assertNotIn("Reservado", page + self.log)
        self.assertIn("No abre", page)
        self.assertIn(" 1 bug", self.log)

    def test_the_issues_of_a_private_repository_are_never_asked_for(self):
        page = self.build({"secreto": [bug(body("Privado."))], "totem": [bug()]})
        self.assertNotIn("Privado", page)
        self.assertIn("No abre", page)
        self.assertEqual([path for path in self.asked if "secreto" in path], [])
        self.assertNotIn("secreto", page + self.log)

    def test_only_an_issue_that_the_organization_labelled_bug_counts(self):
        stranger = {"author_association": "NONE"}
        page = self.build({"totem": [
            bug(body("Sin etiqueta."), labels=(), **stranger),
            bug(body("Otra etiqueta."), labels=("question",), author_association="MEMBER"),
            bug(body("Con etiqueta."), **stranger),
            bug(body("Un pull request."), pull_request={"url": "https://api.github.com/"}),
        ]})
        self.assertEqual(re.findall(r"^\| (.*?)\\\.", page, re.M), ["Con etiqueta"])

    def test_a_fixed_bug_names_the_first_release_after_it_and_leaves_with_the_next_of_the_suite(self):
        issues = {"totem": [bug(closed="2026-12-10T12:00:00Z", reason="completed")]}
        apps = [release("v0.6.0", "2026-12-20T00:00:00Z"), release("v0.5.2", "2026-12-12T00:00:00Z"),
                release("v0.5.1", "2026-12-10T11:59:59Z"),
                release("v0.5.2-rc1", "2026-12-11T00:00:00Z", prerelease=True),
                release("v0.5.9", None, draft=True)]
        before = release("v1.3.0", "2026-12-11T00:00:00Z")
        candidate = release("v0.0.0-ci.1", "2026-12-13T00:00:00Z", prerelease=True)
        page = self.build(issues, {"totem": apps, "gestion-aio": [candidate, before]})
        self.assertIn("| No abre\\. | Espera\\. | v0.5.2 |\n", page)
        after = release("v1.4.0", "2026-12-12T00:00:01Z")
        self.assertEqual(self.build(issues, {"totem": apps, "gestion-aio": [after, before]}), NONE)

    def test_a_bug_of_the_suite_leaves_with_the_release_after_the_one_that_fixes_it(self):
        issues = {"gestion-aio": [bug(closed="2026-12-10T12:00:00Z")]}
        fix, following = release("v1.3.0", "2026-12-11T00:00:00Z"), release("v1.4.0", "2026-12-12T00:00:00Z")
        self.assertIn("| v1.3.0 |\n", self.build(issues, {"gestion-aio": [fix]}))
        self.assertEqual(self.build(issues, {"gestion-aio": [following, fix]}), NONE)

    def test_a_fixed_bug_whose_release_is_not_out_names_none(self):
        page = self.build({"totem": [bug(closed="2026-12-10T12:00:00Z")]},
                          {"totem": [release("v0.5.1", "2026-12-10T11:00:00Z")],
                           "gestion-aio": [release("v1.4.0", "2026-12-20T00:00:00Z")]})
        self.assertIn("| Corregido; su versión aún no sale |\n", page)
        self.assertNotIn("v0.5.1", page)

    def test_a_closed_bug_that_no_release_will_fix_is_out(self):
        closed = "2026-12-10T12:00:00Z"
        apps = {"totem": [release("v0.5.1", "2026-12-09T00:00:00Z")]}
        for reason in ("not_planned", "duplicate"):
            with self.subTest(reason):
                self.assertEqual(self.build({"totem": [bug(closed=closed, reason=reason)]}, apps), NONE)
        with self.subTest("a repository without releases"):
            self.assertEqual(self.build({"documentation": [bug(closed=closed, reason="completed")]}), NONE)

    def test_the_text_of_an_issue_stays_text(self):
        for text, html in {
            "<script>alert(1)</script>": "&lt;script&gt;alert(1)&lt;/script&gt;",
            "[aquí](https://example.org) <https://example.org>":
                "[aquí](https://example.org) &lt;https://example.org&gt;",
            "![x](https://example.org/x.png) **ya** `a`": "![x](https://example.org/x.png) **ya** `a`",
            "{raw}`<b>` {{ x }} &lt;b&gt;": "{raw}`&lt;b&gt;` {{ x }} &amp;lt;b&amp;gt;",
            "a | b \\| c \\": "a | b \\| c \\",
            "```{include} /etc/passwd\r\n```\r\n\r\n:::{note}": "```{include} /etc/passwd ``` :::{note}",
            "uno\u2028dos\u202e\u0007": "uno dos",
        }.items():
            with self.subTest(text):
                self.assertEqual(self.cell(text), html)

    def test_a_field_ends_at_the_next_heading(self):
        page = self.build({"totem": [bug("### Qué pasa\n\nNo abre.\n\n### Qué hacer mientras tanto\n\nEspera.\n\n"
                                         "## Acceptance criteria\n\n- [ ] Internal words.\n")]})
        self.assertIn("| No abre\\. | Espera\\. |", page)
        self.assertNotIn("Internal", page)

    def test_a_long_text_is_cut_at_a_word(self):
        fits = "ya " * 133 + "s"  # 400 characters
        self.assertEqual(self.cell(fits), fits)
        cut = self.cell(fits + "í")
        self.assertEqual(cut, "ya " * 132 + "ya …")
        self.assertLessEqual(len(cut), 400)

    def test_the_vendor_name_in_any_case_reads_as_the_suite(self):
        self.assertEqual(self.cell("En la aplicación móvil de NextCloud"), "En la aplicación móvil de la suite")

    def test_the_build_stops_when_github_does_not_answer(self):
        fixed = {"totem": [bug(closed="2026-12-10T12:00:00Z")]}
        for refused in ("APS-Conecta", "/issues", "totem/releases", "gestion-aio/releases"):
            with self.subTest(refused):
                with self.assertRaises(SystemExit) as raised:
                    self.build(fixed, {"totem": [release("v0.5.2", "2026-12-12T00:00:00Z")]}, refused=refused)
                self.assertNotIn(raised.exception.code, (0, None))
                self.assertIn("503", f"{raised.exception.code}{self.log}")
                self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
