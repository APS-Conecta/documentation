"""gen-inicio-rapido: every catalogue row with code owes «Inicio rápido de desarrollo» (APS-Conecta/.github#22)."""

import contextlib
import sys
import unittest
from pathlib import Path
from unittest import mock

from docutils import nodes
from docutils.core import publish_doctree
from myst_parser.parsers.docutils_ import Parser

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import APP_KIND_ROW, ORG_DEFAULTS_ROW, fixture_catalogue, load, run_main  # noqa: E402

gir = load("gen-inicio-rapido")

CI = {"totem/.github/workflows/ci.yml": "name: ci\n"}
WITH = "# Totem\n\n## Inicio rápido de desarrollo\n\n1. Ejecutar `make`.\n"
WITHOUT = {"totem/README.md": "# Totem\n\n## Qué hace\n\n- Turnos.\n"}
FINDING = "ERROR totem/README.md: sin la sección «Inicio rápido de desarrollo»"
# The fixture catalogue: one totem row.
TOTEM_ROWS = ({"repo": "totem"},)


class SectionReportTest(unittest.TestCase):
    """The generator's run over a fixture catalogue of `rows`, totem by default."""

    @contextlib.contextmanager
    def generated(self, files, rows=TOTEM_ROWS):
        """The generator's (exit code, output) and the folder it wrote the pages to, kept for the block."""
        with fixture_catalogue(list(rows), files) as root, mock.patch.object(gir, "OUT_DIR", root / "out"):
            yield run_main(lambda argv: gir.main(), []), root / "out"

    def run_generator(self, files, rows=TOTEM_ROWS):
        with self.generated(files, rows) as (result, _):
            return result

    def test_a_row_with_code_and_no_section_fails_the_generator(self):
        code, out = self.run_generator({**CI, **WITHOUT})
        self.assertEqual(code, 1)
        self.assertIn(FINDING + "\n", out)

    def test_a_row_with_code_and_no_readme_fails_the_generator(self):
        code, out = self.run_generator({**CI, "totem/LICENSE": "x\n"})
        self.assertEqual(code, 1)
        self.assertIn(FINDING + " (el README no existe)\n", out)

    def test_the_org_defaults_row_owes_no_section(self):
        # a `.github` row with code and no README
        files = {".github/.github/workflows/ci.yml": "name: ci\n"}
        code, out = self.run_generator(files, [ORG_DEFAULTS_ROW])
        self.assertEqual(code, 0)
        self.assertNotIn(".github/README.md", out)
        code, out = self.run_generator(files, [APP_KIND_ROW])
        self.assertEqual(code, 1)
        self.assertIn("ERROR .github/README.md: sin la sección «Inicio rápido de desarrollo» (el README no existe)\n", out)

    def test_a_row_with_the_section_or_without_code_is_not(self):
        for files in ({**CI, "totem/README.md": WITH}, WITHOUT):
            code, out = self.run_generator(files)
            self.assertEqual(code, 0)
            self.assertNotIn(" totem/", out)

    def test_a_page_renders_the_section_and_stops_before_the_next_h2(self):
        # after the page's own H1, the README gives its section's heading alone and keeps the section's
        # last line; docutils reads the include's :end-line: as a 0-based exclusive index (#366)
        for after in ("## Licencia\n\nAGPL-3.0-or-later.\n", ""):
            with self.subTest(after=after), self.generated({"totem/README.md": WITH + after}) as (_, out):
                page = out / "totem.md"
                doc = publish_doctree(page.read_text(encoding="utf-8"), source_path=str(page), parser=Parser(),
                                      settings_overrides={"halt_level": 2})
                self.assertEqual([t.astext() for t in doc.findall(nodes.title)][1:], ["Inicio rápido de desarrollo"])
                self.assertIn("Ejecutar make.", doc.astext())

    def test_a_vendor_image_named_by_its_version_carries_the_vendor_role(self):
        # epidemiologia's and files-upload-guard's READMEs, which cannot carry the role (#649)
        step = "2. Ejecutar las pruebas en la imagen de Nextcloud 34: `make`. Abrir Nextcloud 34.\n"
        with self.generated({"totem/README.md": WITH + step}) as (_, out):
            self.assertIn("la imagen de {vendor}`Nextcloud` 34: `make`. Abrir Nextcloud 34.\n",
                          (out / "totem.md").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
