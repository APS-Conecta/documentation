"""check-structure (scribe Q24, ported): typed front matter and the H2 skeleton of each page."""

import sys
import tempfile
import unittest
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import (  # noqa: E402
    APP_KIND_REPORT, ORG_DEFAULTS_ROW, fixture_catalogue, load, one_readme_report, org_defaults_reports, readme_report,
    run_main)

cs = load("check-structure")

CATALOG = ["gestion-aio", "territorio"]


def page(tipo, audiencia, apps, resumen, body="", esqueleto=None, extra=""):
    extra += f"esqueleto: {esqueleto}\n" if esqueleto else ""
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

    def test_a_guia_without_pasos_fails(self):
        body = "## Objetivo\n\nUno.\n\n## Requisitos\n\nDos.\n"
        self.assertIn(
            "esqueleto H2 de guia: falta 'Pasos'",
            self.problems("administracion/x.md", page("guia", "administracion", "[gestion-aio]", "Corta.", body)),
        )

    def test_an_out_of_order_h2_fails(self):
        body = "## Requisitos\n\nDos.\n\n## Objetivo\n\nUno.\n\n## Pasos\n\nTres.\n\n## Verificación\n\nCuatro.\n"
        self.assertIn(
            "H2 'Objetivo' está desordenado para guia (Objetivo, Requisitos, Pasos, Qué datos guarda, Verificación, Problemas frecuentes)",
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
            "esqueleto 'x' no es uno de plataforma, borrador, contratos, problemas, novedades",
            self.problems("desarrollo/x.md", page("referencia", "desarrollo", "[territorio]", "Corta.", "", esqueleto="x")),
        )

    def test_the_aps_part_comes_before_nextclouds_text_under_its_own_title(self):
        resumen, aps = "## Resumen\n\nUno.\n\n", "## En APS Conecta Gestión\n\nDos.\n\n"
        manual = "## Manual de la plataforma base\n\n"
        block = "````{upstream} admin_manual/x.rst@sha\n### Instalación\n\nTres.\n````\n\n"
        expected = "el texto de Nextcloud va bajo «Manual de la plataforma base», después de «En APS Conecta Gestión»"
        passes = {"in order": resumen + aps + manual + block, "two blocks": resumen + aps + manual + block + block,
                  "Nextcloud's text alone": resumen + block, "the APS part alone": resumen + aps}
        fails = {"APS part below": resumen + block + aps, "APS part below, no accents": resumen + block + aps.replace("ó", "o"),
                 "no title": resumen + aps + block,
                 "title and block above": resumen + manual + block + aps,
                 "one block outside": resumen + block + aps + manual + block}
        for rel in ("administracion/x.md", "administracion/index.md"):
            for case, body in {**passes, **fails}.items():
                with self.subTest(rel=rel, case=case):
                    found = self.problems(rel, page("guia", "administracion", "[gestion-aio]", "Corta.", body, esqueleto="plataforma"))
                    if case in fails:
                        self.assertIn(expected, found)
                    else:
                        self.assertEqual(found, [])


class GuideRulesTest(unittest.TestCase):
    """The guide rules of desarrollo/documentation.md: perfil and version, optional sections, own words."""

    def problems(self, rel, text):
        return cs.problems(rel, text, CATALOG)

    def guia(self, body, extra=""):
        return page("guia", "usuario", "[gestion-aio]", "Corta.", body, extra=extra)

    def test_a_version_without_a_perfil_fails(self):
        text = self.guia(GUIA_BODY, "version: Farmacia 0.16.0\n")
        self.assertIn("version exige perfil", self.problems("usuario/x.md", text))

    def test_a_perfil_with_its_version_passes(self):
        text = self.guia(GUIA_BODY, "perfil: Personal clínico\nversion: Farmacia 0.16.0\n")
        self.assertEqual(self.problems("usuario/x.md", text), [])

    def test_objetivo_and_verificacion_are_optional(self):
        self.assertEqual(self.problems("usuario/x.md", self.guia("## Requisitos\n\nDos.\n\n## Pasos\n\nTres.\n")), [])

    def test_que_datos_guarda_sits_between_pasos_and_problemas_frecuentes(self):
        body = "## Requisitos\n\nA.\n\n## Pasos\n\nB.\n\n## Qué datos guarda\n\nC.\n\n## Problemas frecuentes\n\nD.\n"
        self.assertEqual(self.problems("usuario/x.md", self.guia(body)), [])
        late = "## Requisitos\n\nA.\n\n## Pasos\n\nB.\n\n## Problemas frecuentes\n\nD.\n\n## Qué datos guarda\n\nC.\n"
        self.assertTrue(any("desordenado" in m for m in self.problems("usuario/x.md", self.guia(late))))

    def test_a_developer_page_may_end_with_the_five_steps(self):
        body = "## Propósito y diseño\n\nUno.\n\n## Deuda técnica y límites\n\nDos.\n\n" + "".join(
            f"## {h}\n\nTexto.\n\n" for h in ["Preparar el entorno", "Cambiar", "Probar", "Publicar", "Corregir una falla"])
        text = page("referencia", "desarrollo", "[territorio]", "Corta.", body, esqueleto="contratos")
        self.assertEqual(self.problems("desarrollo/x.md", text), [])

    def words(self, body):
        return cs.word_warnings("usuario/x.md", self.guia(body))

    def test_a_page_at_the_limit_has_no_warning_and_one_word_over_has(self):
        at = "palabra " * (cs.WORDS_MAX - 2) + "fin"  # plus the one-word title: WORDS_MAX words
        self.assertEqual(self.words(at), [])
        over = self.words(at + " más")
        self.assertEqual(len(over), 1)
        self.assertIn(f"{cs.WORDS_MAX + 1} palabras propias (máximo {cs.WORDS_MAX})", over[0])

    def test_a_page_over_the_limit_warns_and_main_passes(self):
        with tempfile.TemporaryDirectory() as root:
            (Path(root) / "usuario").mkdir()
            (Path(root) / "usuario/x.md").write_text(self.guia("## Requisitos\n\n" + "palabra " * cs.WORDS_MAX + "\n\n## Pasos\n\nUno.\n"))
            with mock.patch.object(cs, "REPO_ROOT", Path(root)):
                code, out = run_main(cs.main, ["usuario/x.md"])
        self.assertEqual(code, 0)
        self.assertIn("WARN usuario/x.md: ", out)
        self.assertIn("0 problema(s); 1 aviso(s)", out)

    def test_words_inside_a_nextcloud_block_are_not_counted(self):
        block = "````{upstream} admin_manual/x.rst@sha\n" + "ajeno " * (cs.WORDS_MAX + 50) + "\n````\n"
        self.assertEqual(self.words("Texto propio.\n\n" + block), [])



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
        # any finding fails the check
        self.assertEqual(code, 1 if found else 0)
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
    """Findings fail the check, an absent README, the site's own row and the org-defaults row."""

    ROWS = [APP, {"repo": "farmacia"}, {"repo": "documentation"}]
    FILES = {"totem/README.md": readme("Develop"), "documentation/README.md": readme("Ajeno")}

    def test_findings_print_per_repo_and_fail_the_check(self):
        with fixture_catalogue(self.ROWS, self.FILES):
            code, out = run_main(cs.main, ["--readmes"])
        self.assertEqual(code, 1)
        self.assertIn("ERROR totem/README.md: H2 'Develop' no pertenece al esqueleto README\n", out)
        self.assertIn("ERROR farmacia/README.md: el README no existe\n", out)
        # the site's own row reads this checkout's README, never a clone under APS_ORG_ROOT
        self.assertNotIn("'Ajeno'", out)

    def test_the_org_defaults_row_owes_no_readme(self):
        self.assertEqual(org_defaults_reports(cs.main),
                         ((0, "[check-structure] 0 README(s); 0 hallazgo(s)\n"), APP_KIND_REPORT))


class OneReadmeTest(unittest.TestCase):
    """check-structure --readme: one file, read as the README of its catalogue row."""

    COMMON = {"repo": "aps-common"}
    # aps-common's README at APS-Conecta/aps-common@ba397be; aps-common#45 (9b0d47b) added one more after the first
    H2S = ["Qué hace", "Estructura", "Requisitos", "Inicio rápido de desarrollo", "Publicación de versiones",
           "Documentación", "Licencia"]

    def report(self, repo, text):
        return one_readme_report(cs.main, repo, text, [APP, self.COMMON, FORK, ORG_DEFAULTS_ROW])

    def test_the_heading_of_aps_common_45_fails_and_is_named(self):
        added = "Pantalla de inicio e indicador de carga"
        self.assertEqual(self.report("aps-common", readme(self.H2S[0], added, *self.H2S[1:])),
                         (1, f"ERROR aps-common/README.md: H2 '{added}' no pertenece al esqueleto README\n"
                             "[check-structure] 1 README(s); 1 hallazgo(s)\n"))

    def test_the_readme_without_it_passes(self):
        self.assertEqual(self.report("aps-common", readme(*self.H2S)),
                         (0, "[check-structure] 1 README(s); 0 hallazgo(s)\n"))

    def test_the_row_of_the_repo_decides_the_shape(self):
        text = readme("Qué hace", "Proyecto original", "Licencia")
        self.assertEqual(self.report("IntraVox", text)[0], 0)
        self.assertEqual(self.report("aps-common", text)[0], 1)

    def test_an_absent_file_fails(self):
        self.assertEqual(self.report("IntraVox", None),
                         (1, "ERROR IntraVox/.github/README.md: el README no existe\n"
                             "[check-structure] 1 README(s); 1 hallazgo(s)\n"))

    def test_a_missing_argument_never_reads_the_whole_catalogue(self):
        for argv in (["--readme"], ["--readme", "aps-common"]):
            with fixture_catalogue([self.COMMON], {}), self.assertRaises(ValueError):
                cs.main(argv)

    def test_a_repo_that_owes_no_readme_is_refused(self):
        for repo in ("sin-fila", ".github"):
            # sys.exit(text): the process prints it on stderr and exits 1
            self.assertEqual(self.report(repo, readme("Qué hace")),
                             (f"[check-structure] {repo}: ninguna fila de catalogo.yml le pide un README", ""))


class CaptureTextTest(unittest.TestCase):
    PHRASES = ["Nadie puede decidir tus solicitudes", "todavía no completa tu ficha", "Completar ficha"]

    def test_each_rut_form_is_found(self):
        for text in ("RUT 12.345.678-9", "12345678-K", "1.234.567-k", "12.345.678-\n9", "Rut: 7654321 - 0."):
            self.assertEqual(cs.capture_findings(text, []), ["un RUT"], text)

    def test_dates_versions_and_longer_numbers_are_no_rut(self):
        for text in ("2026-12-23", "v0.16.0", "123456-7", "123456789-0", "12.345.678-90", "8 personas - 1"):
            self.assertEqual(cs.capture_findings(text, []), [], text)

    def test_a_phrase_is_found_across_case_accents_and_line_breaks(self):
        text = "NADIE PUEDE\nDECIDIR  TUS SOLICITUDES. Todavia no completa\n\ntu ficha. completar\nFicha"
        self.assertEqual(cs.capture_findings(text, self.PHRASES), [f"«{p}»" for p in self.PHRASES])

    def test_the_falta_completar_badge_passes(self):
        self.assertEqual(cs.capture_findings("1 con «Falta completar»", cs.capture_phrases()), [])

    def test_the_phrase_file_holds_the_three_refusals(self):
        self.assertEqual(cs.capture_phrases(), self.PHRASES)

    def test_a_change_with_no_capture_reads_nothing(self):
        self.assertEqual(run_main(cs.main, ["--captures", "HEAD"]), (0, "[check-structure] 0 captura(s); 0 problema(s)\n"))


if __name__ == "__main__":
    unittest.main()
