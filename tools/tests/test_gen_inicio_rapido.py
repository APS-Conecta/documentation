"""gen-inicio-rapido: every catalogue row with code owes «Inicio rápido de desarrollo» (APS-Conecta/.github#22)."""

import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import fixture_catalogue, load, readme_checks_enforced, run_main  # noqa: E402

gir = load("gen-inicio-rapido")

CI = {"totem/.github/workflows/ci.yml": "name: ci\n"}
WITH = "# Totem\n\n## Inicio rápido de desarrollo\n\n1. Ejecutar `make`.\n"
WITHOUT = {"totem/README.md": "# Totem\n\n## Qué hace\n\n- Turnos.\n"}
FINDING = "AVISO totem/README.md: sin la sección «Inicio rápido de desarrollo»"


class SectionReportTest(unittest.TestCase):
    """The generator's run over a fixture catalogue: the REQUIRED rows carry the section, totem varies."""

    def run_generator(self, files):
        rows = [{"repo": r} for r in sorted(gir.REQUIRED) + ["totem"]]
        files = {**files, **{f"{r}/README.md": WITH for r in sorted(gir.REQUIRED)}}
        with fixture_catalogue(rows, files) as root, mock.patch.object(gir, "OUT_DIR", root / "out"):
            return run_main(lambda argv: gir.main(), [])

    def test_a_row_with_code_and_no_section_is_reported_and_the_generator_stays_green(self):
        code, out = self.run_generator({**CI, **WITHOUT})
        self.assertEqual(code, 0)
        self.assertIn(FINDING + "\n", out)

    def test_a_row_with_code_and_no_readme_is_reported(self):
        self.assertIn(FINDING + " (el README no existe)\n", self.run_generator({**CI, "totem/LICENSE": "x\n"})[1])

    def test_a_row_with_the_section_or_without_code_is_not(self):
        for files in ({**CI, "totem/README.md": WITH}, WITHOUT):
            code, out = self.run_generator(files)
            self.assertEqual(code, 0)
            self.assertNotIn(" totem/", out)

    def test_the_switch_turns_the_finding_into_a_failure(self):
        with readme_checks_enforced(), self.assertRaises(SystemExit) as exit_:
            self.run_generator({**CI, **WITHOUT})
        self.assertEqual(exit_.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
