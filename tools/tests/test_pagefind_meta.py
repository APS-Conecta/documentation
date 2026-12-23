# SPDX-License-Identifier: AGPL-3.0-or-later
"""pagefind_meta: the reader lines a guide shows under its title (the guide rules)."""

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

from docutils import nodes

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent / "_ext"))
import pagefind_meta as pm  # noqa: E402


def shown(meta):
    section = nodes.section("", nodes.title("", "Farmacia"), nodes.paragraph("", "Texto."))
    doctree = nodes.document(None, None)
    doctree += section
    app = SimpleNamespace(env=SimpleNamespace(docname="x", metadata={"x": meta}))
    pm.show_reader(app, doctree)
    return [c.astext() for c in section.children]


class ReaderLinesTest(unittest.TestCase):
    def test_perfil_and_version_show_under_the_title(self):
        self.assertEqual(
            shown({"perfil": "Personal clínico y administrativo", "version": "Farmacia 0.16.0"}),
            ["Farmacia", "Perfil del usuario final: Personal clínico y administrativo<br>Comprobada con Farmacia 0.16.0", "Texto."],
        )

    def test_a_perfil_without_version_shows_only_the_perfil(self):
        self.assertEqual(shown({"perfil": "Desarrolladores"}), ["Farmacia", "Perfil del usuario final: Desarrolladores", "Texto."])

    def test_a_page_without_perfil_shows_nothing(self):
        self.assertEqual(shown({}), ["Farmacia", "Texto."])


if __name__ == "__main__":
    unittest.main()
