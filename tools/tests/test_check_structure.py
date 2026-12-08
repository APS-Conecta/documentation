"""check-structure (scribe Q24, ported): typed front matter and the H2 skeleton of each page."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import fixture_catalogue, load, readme_checks_enforced, readme_report, run_main  # noqa: E402

cs = load("check-structure")

CATALOG = ["gestion-aio", "territorio"]


def page(tipo, audiencia, apps, resumen, body="", esqueleto=None):
    extra = f"esqueleto: {esqueleto}\n" if esqueleto else ""
    return (
        "---\n"
        f"tipo: {tipo}\n"
        f"audiencia: {audiencia}\n"
        f"apps: {apps}\n"
        f'{extra}resumen: {resumen}\n'
        "---\n"
        "# Título\n\n"
        f"{body}"
    )


GUIA_BODY = "## Objetivo\n\nUno.\n\n## Requisitos\n\nDos.\n\n## Pasos\n\nTres.\n\n## Verificación\n\nCuatro.\n"


class CheckStructureTest(unittest.TestCase):
    def problems(self, rel, text):
        return cs.problems(rel, text, CATALOG)

    def test_a_well_formed_guia_has_no_problems(self):
        self.assertEqual(self.problems("administracion/x.md", page("guia", "administracion", "[gestion-aio]", '"Corta."', GUIA_BODY)), [])

    def test_a_161_character_resumen_fails(self):
        text = page("guia", "administracion", "[gestion-aio]", "x" * 161, GUIA_BODY)
        self.assertIn("resumen de 161 caracteres (máximo 160)", self.problems("administracion/x.md", text))

    def test_apps_naming_a_repo_outside_the_catalog_fails(self):
        text = page("guia", "administracion", "[AIO]", "Corta.", GUIA_BODY)
        self.assertIn("apps nombra 'AIO', que no está en el catálogo", self.problems("administracion/x.md", text))

    def test_a_guia_without_verificacion_fails(self):
        body = "## Objetivo\n\nUno.\n\n## Requisitos\n\nDos.\n\n## Pasos\n\nTres.\n"
        self.assertIn(
            "esqueleto H2 de guia: falta 'Verificación'",
            self.problems("administracion/x.md", page("guia", "administracion", "[gestion-aio]", "Corta.", body)),
        )

    def test_an_out_of_order_h2_fails(self):
        body = "## Requisitos\n\nDos.\n\n## Objetivo\n\nUno.\n\n## Pasos\n\nTres.\n\n## Verificación\n\nCuatro.\n"
        self.assertIn(
            "H2 'Objetivo' está desordenado para guia (Objetivo, Requisitos, Pasos, Verificación, Problemas frecuentes)",
            self.problems("administracion/x.md", page("guia", "administracion", "[gestion-aio]", "Corta.", body)),
        )

    def test_an_audiencia_different_from_the_directory_fails(self):
        self.assertIn(
            "audiencia 'usuario' no coincide con el directorio 'administracion'",
            self.problems("administracion/x.md", page("guia", "usuario", "[gestion-aio]", "Corta.", GUIA_BODY)),
        )

    def test_index_md_owes_the_front_matter_only(self):
        self.assertEqual(self.problems("administracion/index.md", page("guia", "administracion", "[gestion-aio]", "Corta.", "")), [])

    def test_an_h2_inside_a_fence_is_an_example_not_the_page(self):
        body = (
            "## Objetivo\n\nUno.\n\n## Requisitos\n\nDos.\n\n## Pasos\n\nTres.\n\n## Verificación\n\nCuatro.\n\n"
            "````{upstream} admin_manual/x.rst@sha\n"
            "## Fenced heading\n\nProse.\n"
            "````\n"
        )
        self.assertEqual(self.problems("administracion/x.md", page("guia", "administracion", "[gestion-aio]", "Corta.", body)), [])

    def test_no_front_matter_fails(self):
        self.assertEqual(self.problems("administracion/x.md", "# Título\n\nProsa.\n"), ["sin encabezado"])

    def test_the_esqueleto_override_replaces_the_skeleton(self):
        body = "## Propósito y diseño\n\nUno.\n\n## Deuda técnica y límites\n\nDos.\n"
        self.assertEqual(
            self.problems("desarrollo/x.md", page("referencia", "desarrollo", "[territorio]", "Corta.", body, esqueleto="contratos")),
            [],
        )

    def test_an_unknown_esqueleto_fails(self):
        self.assertIn(
            "esqueleto 'x' no es uno de plataforma, borrador, contratos",
            self.problems("desarrollo/x.md", page("referencia", "desarrollo", "[territorio]", "Corta.", "", esqueleto="x")),
        )


# The README shape of APS-Conecta/.github#22, written out here rather than read from the tool.
SECTIONS = ["Qué hace", "Estructura", "Requisitos", "Instalación", "Inicio rápido de desarrollo",
            "Publicación de versiones", "Documentación", "Licencia"]
# a file of capturas/, published by the site build under _images/
CAPTURE = "https://aps-conecta.github.io/documentation/_images/ia-para-ti.png"
BADGE = ("[![CI](https://github.com/APS-Conecta/totem/actions/workflows/ci.yml/badge.svg)]"
         "(https://github.com/APS-Conecta/totem/actions/workflows/ci.yml)\n\n")
APP = {"repo": "totem"}
SCREEN = {"repo": "totem", "screen": True}
FORK = {"repo": "IntraVox", "readme": ".github/README.md"}


def readme(*h2s, head=""):
    return "# Totem\n\nTurnos de atención.\n\n" + head + "".join(f"## {h}\n\nTexto.\n\n" for h in h2s)


class ReadmeShapeTest(unittest.TestCase):
    """check-structure --readmes over one fixture catalogue row and its README, one rule per case."""

    def findings(self, row, text):
        code, found, _ = readme_report(cs.main, row, text)
        self.assertEqual(code, 0)
        return found

    def test_a_readme_in_the_shape_has_no_findings(self):
        self.assertEqual(self.findings(APP, readme(*SECTIONS, head=BADGE)), [])
        self.assertEqual(self.findings(APP, readme("Qué hace", "Inicio rápido de desarrollo", "Licencia")), [])
        self.assertEqual(self.findings(APP, ""), [])

    def test_an_out_of_order_section_is_reported(self):
        self.assertEqual(self.findings(APP, readme("Licencia", "Qué hace")),
                         ["H2 'Qué hace' está desordenado para README (" + ", ".join(SECTIONS) + ")"])

    def test_a_renamed_section_is_reported(self):
        self.assertEqual(self.findings(APP, readme("Qué hace", "Instalacion")),
                         ["H2 'Instalacion' renombra 'Instalación'"])
        self.assertEqual(self.findings(APP, readme("Qué Hace")), ["H2 'Qué Hace' renombra 'Qué hace'"])

    def test_an_unknown_section_is_reported(self):
        self.assertEqual(self.findings(APP, readme("Qué es", "Licencia")),
                         ["H2 'Qué es' no pertenece al esqueleto README"])

    def test_an_h2_inside_a_fence_is_no_section(self):
        self.assertEqual(self.findings(APP, readme("Qué hace", head="```markdown\n## Qué es\n```\n\n")), [])

    def test_the_fork_landing_adds_proyecto_original_before_licencia(self):
        text = readme("Qué hace", "Proyecto original", "Licencia")
        self.assertEqual(self.findings(FORK, text), [])
        self.assertEqual(self.findings(APP, text), ["H2 'Proyecto original' no pertenece al esqueleto README"])
        self.assertEqual(
            self.findings(FORK, readme("Qué hace", "Licencia", "Proyecto original")),
            ["H2 'Proyecto original' está desordenado para README de fork ("
             + ", ".join(SECTIONS[:-1] + ["Proyecto original", "Licencia"]) + ")"],
        )

    def test_a_screen_flagged_row_without_a_capture_is_reported(self):
        missing = "falta la captura de pantalla (la fila lleva screen: true)"
        self.assertEqual(self.findings(SCREEN, readme("Qué hace")), [missing])
        self.assertEqual(self.findings(SCREEN, readme("Qué hace", head=BADGE)), [missing])
        self.assertEqual(self.findings(SCREEN, ""), [missing])
        self.assertEqual(self.findings(SCREEN, readme("Qué hace", head=f"![Pantalla de Totem]({CAPTURE})\n\n")), [])
        # a row without the key owes no image
        self.assertEqual(self.findings(APP, readme("Qué hace")), [])

    def test_an_image_that_is_no_published_capture_is_reported(self):
        other = "https://aps-conecta.github.io/documentation/_images/otra.png"
        for head, src in (
            ("![Pantalla](docs/pantalla.png)", "docs/pantalla.png"),
            (f"![Pantalla]({other})", other),
            ('<p align="center"><img src="https://example.org/x.png" alt="Pantalla"></p>', "https://example.org/x.png"),
            ("![Pantalla][shot]\n\n[shot]: docs/x.png", "docs/x.png"),
            ("![Pantalla][sin-definicion]", "[sin-definicion]"),
            ("Texto con ![una imagen](docs/y.png 'título') en medio.", "docs/y.png"),
        ):
            self.assertEqual(
                self.findings(SCREEN, readme("Qué hace", head=head + "\n\n")),
                [f"la imagen '{src}' no es una captura publicada del sitio "
                 "(https://aps-conecta.github.io/documentation/_images/<archivo de capturas/>)"],
                head,
            )

    def test_badges_code_and_titled_captures_are_not_reported(self):
        for head in (
            BADGE,
            '<a href="https://github.com/APS-Conecta/totem"><img src="https://img.shields.io/badge/x-y-z"></a>',
            "[![Licencia][spdx]][license]\n\n[spdx]: https://img.shields.io/badge/x\n[license]: LICENSE",
            "```markdown\n![Pantalla](docs/pantalla.png)\n```",
            "El código `![Pantalla](docs/pantalla.png)` no es una imagen.",
            f'![Pantalla de Totem]({CAPTURE} "Totem")',
        ):
            self.assertEqual(self.findings(APP, readme("Qué hace", head=head + "\n\n")), [], head)


class ReadmeReportTest(unittest.TestCase):
    """Report mode, the switch, an absent README and the site's own row."""

    ROWS = [APP, {"repo": "farmacia"}, {"repo": "documentation"}]
    FILES = {"totem/README.md": readme("Develop"), "documentation/README.md": readme("Ajeno")}

    def test_findings_print_per_repo_and_the_check_stays_green(self):
        with fixture_catalogue(self.ROWS, self.FILES):
            code, out = run_main(cs.main, ["--readmes"])
        self.assertEqual(code, 0)
        self.assertIn("AVISO totem/README.md: H2 'Develop' no pertenece al esqueleto README\n", out)
        self.assertIn("AVISO farmacia/README.md: el README no existe\n", out)
        # the site's own row reads this checkout's README, never a clone under APS_ORG_ROOT
        self.assertNotIn("'Ajeno'", out)

    def test_the_switch_turns_findings_into_failures(self):
        with fixture_catalogue(self.ROWS, self.FILES), readme_checks_enforced():
            code, out = run_main(cs.main, ["--readmes"])
        self.assertEqual(code, 1)
        self.assertIn("ERROR totem/README.md: H2 'Develop' no pertenece al esqueleto README\n", out)
        self.assertNotIn("AVISO ", out)


if __name__ == "__main__":
    unittest.main()
