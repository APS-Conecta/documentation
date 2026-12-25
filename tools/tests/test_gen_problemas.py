# SPDX-FileCopyrightText: 2026 APS Conecta
# SPDX-License-Identifier: AGPL-3.0-or-later
"""gen-problemas: the «Problemas frecuentes» rows of every guide in one index, by symptom."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load  # noqa: E402

gen = load("gen-problemas")

TWO = "| Lo que ves | Qué hacer |\n|---|---|\n"
THREE = "| Lo que se ve | Qué significa | Qué hacer |\n|---|---|---|\n"


def guide(section: str) -> str:
    return f"---\ntipo: guia\n---\n# Guía\n\n## Pasos\n\n| Campo | Valor |\n|---|---|\n| Ajeno | No va |\n\n{section}"


def problems(table: str) -> str:
    return guide(f"## Problemas frecuentes\n\n{table}\nTexto final.\n")


class ProblemasTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "_generated" / "problemas.md"

    def build(self, **pages: str) -> str:
        """The index of these pages, `usuario__x` being usuario/x.md."""
        for name, text in pages.items():
            page = self.root / (name.replace("__", "/") + ".md")
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(text, encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            gen.generate(self.root, self.out)
        return self.out.read_text(encoding="utf-8")

    def refusal(self, table: str) -> str:
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
            self.build(administracion__oficina__index=problems(table))
        self.assertEqual(raised.exception.code, 1)
        self.assertFalse(self.out.exists())
        return err.getvalue()

    def test_each_row_appears_once_by_symptom_under_its_reader_with_its_guide(self):
        page = self.build(
            usuario__totem=problems(TWO + "| {guilabel}`Zoom` no abre | Espera. |\n| «Ábrelo» | Ciérralo. |\n"),
            usuario__ia=guide("## Problemas Frecuentes\n\n" + TWO + "| La sala no suena | Sube el volumen. |\n"),
            administracion__oficina__index=problems(TWO + "| No abre | {ref}`Revisa <oficina-revisar>`. |\n"),
            desarrollo__tema=problems(TWO + "| Falla | Corrige. |\n"),
        )
        self.assertEqual(page, (
            "### Si usas la suite\n\n"
            "| Lo que ves | Qué hacer | Guía |\n|---|---|---|\n"
            "| «Ábrelo» | Ciérralo. | {doc}`/usuario/totem` |\n"
            "| La sala no suena | Sube el volumen. | {doc}`/usuario/ia` |\n"
            "| {guilabel}`Zoom` no abre | Espera. | {doc}`/usuario/totem` |\n\n"
            "### Si la administras\n\n"
            "| Lo que ves | Qué hacer | Guía |\n|---|---|---|\n"
            "| No abre | {ref}`Revisa <oficina-revisar>`. | {doc}`/administracion/oficina/index` |\n\n"
            "### Si la desarrollas\n\n"
            "| Lo que ves | Qué hacer | Guía |\n|---|---|---|\n"
            "| Falla | Corrige. | {doc}`/desarrollo/tema` |\n"
        ))

    def test_the_meaning_column_goes_before_what_to_do(self):
        page = self.build(usuario__ia=problems(THREE + "| «Error» | El modelo está ocupado | Espera |\n"))
        self.assertIn("| «Error» | El modelo está ocupado. Espera | {doc}`/usuario/ia` |\n", page)

    def test_an_escaped_pipe_stays_in_its_cell(self):
        page = self.build(usuario__ia=problems(TWO + "| `a \\| b` | Espera. |\n"))
        self.assertIn("| `a \\| b` | Espera. | {doc}`/usuario/ia` |\n", page)

    def test_a_page_without_the_section_and_a_woven_one_are_left_out(self):
        woven = "````{upstream} user_manual/x.rst@0\n\n## Problemas frecuentes\n\n" + TWO + "| Tejido | Nada. |\n````\n"
        page = self.build(
            usuario__ia=problems(TWO + "| Propio | Espera. |\n"),
            usuario__calendario=guide(""),
            usuario__chat=guide(woven),
        )
        self.assertIn("Propio", page)
        for absent in ("calendario", "chat", "Tejido", "Ajeno", "Si la administras"):
            self.assertNotIn(absent, page)

    def test_a_table_of_another_shape_fails_with_the_page_name(self):
        for case, table in {
            "a list": "- **No abre.** Espera.\n",
            "no rows": TWO,
            "another last column": "| Síntoma | Remedio |\n|---|---|\n| No abre | Espera. |\n",
            "another middle column": "| Síntoma | Causa | Qué hacer |\n|---|---|---|\n| No abre | Red | Espera. |\n",
            "one column": "| Qué hacer |\n|---|\n| Espera. |\n",
            "an empty cell": TWO + "| No abre | |\n",
        }.items():
            with self.subTest(case):
                self.assertIn("administracion/oficina/index.md: ", self.refusal(table))

    def test_a_relative_link_fails_because_it_would_lead_elsewhere_from_the_index(self):
        for link in ("[la guía](ia.md)", "{doc}`ia`", "{doc}`la guía <ia>`"):
            with self.subTest(link):
                self.assertIn("administracion/oficina/index.md: ", self.refusal(TWO + f"| No abre | Lee {link}. |\n"))
        rows = "".join(f"| {n} | Lee {link}. |\n" for n, link in enumerate(
            ("[la guía](/usuario/ia.md)", "[la parte](#ia-parte)", "[el sitio](https://example.org)",
             "{doc}`/usuario/ia`", "{doc}`la guía </usuario/ia>`")))
        self.assertEqual(self.build(administracion__oficina__index=problems(TWO + rows)).count("Lee "), 5)


if __name__ == "__main__":
    unittest.main()
