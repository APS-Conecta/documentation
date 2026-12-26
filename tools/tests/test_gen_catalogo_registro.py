"""gen-catalogo: the suite manifest it reads (gestion-aio) and the row checks of catalogo.yml."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load  # noqa: E402

gc = load("gen-catalogo")


class RegistroTest(unittest.TestCase):
    def test_el_manifiesto_vive_en_gestion_aio(self):
        raiz = Path("/org")
        self.assertEqual(
            gc.manifest_path(raiz),
            raiz / "gestion-aio" / "aps" / "provisionador" / "apps.json")

    def test_gestion_aio_sin_manifiesto_falla(self):
        gc.selftest_registro()


def catalogue(row_extra="", manuals="[desarrollo/totem.md, proyecto/novedades/totem.md]", out_of_scope="[aps-conecta-web]"):
    """A catalogo.yml with one totem row."""
    return (
        "org: APS-Conecta\n"
        f"out_of_scope: {out_of_scope}\n"
        "repos:\n"
        "  - repo: totem\n"
        "    kind: nextcloud-app\n"
        "    role: Turnos de atención.\n"
        f"    manuals: {manuals}\n"
        "    depends_on: []\n"
        "    status: Activa\n"
        f"{row_extra}"
    )


def load_catalogue(text):
    """The rows gen-catalogo's load_rows returns for `text`, or the message it fails with."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "catalogo.yml"
        path.write_text(text, encoding="utf-8")
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            try:
                return gc.load_rows(path)
            except SystemExit:
                return err.getvalue()


class CatalogueRowsTest(unittest.TestCase):
    def test_a_row_flagged_with_a_screen_loads(self):
        rows = load_catalogue(catalogue("    screen: true\n"))
        self.assertIsInstance(rows, list, rows)
        self.assertIs(rows[0]["screen"], True)

    def test_a_screen_flag_other_than_true_fails(self):
        for value in ("false", "yes-please", "1"):
            with self.subTest(value=value):
                self.assertIn("row totem: `screen` must be true or absent",
                              load_catalogue(catalogue(f"    screen: {value}\n")))

    def test_a_row_without_a_developer_page_fails(self):
        self.assertIn("row totem: no developer page (a desarrollo/ entry in manuals)",
                      load_catalogue(catalogue(manuals="[usuario/totem.md, proyecto/novedades/totem.md]")))

    def test_a_row_on_the_out_of_scope_list_fails(self):
        self.assertIn("rows also on out_of_scope: ['totem']",
                      load_catalogue(catalogue(out_of_scope="[aps-conecta-web, totem]")))

    def test_the_developer_page_is_the_rows_first_desarrollo_manual(self):
        row = {"manuals": ["administracion/aio.md", "desarrollo/gestion-aio.md", "desarrollo/tema.md"]}
        self.assertEqual(gc.developer_page(row), "desarrollo/gestion-aio.md")


if __name__ == "__main__":
    unittest.main()
