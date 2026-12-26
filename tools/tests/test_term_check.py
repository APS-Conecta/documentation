"""term-check (scribe S5): one approved Spanish form per term, one register, no Spain-only forms."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import APP_KIND_REPORT, load, one_readme_report, org_defaults_reports, readme_report  # noqa: E402

tc = load("term-check")

GL = {
    "terms": [{"en": "Administration settings", "es": "Configuraciones de administración",
               "evitar": ["ajustes de administración"]}],
    "tecnicos": [{"en": "backend", "es": "backend", "evitar": ["back-end"]},
                 {"en": "log", "re": r"logs?(?![- ](?:in|out)\b)", "es": "registro"},
                 {"es": "computador", "evitar": ["ordenador", "ordenadores"]}],
}


def page(content, doc="admin_manual/x"):
    return f"# T\n\n````{{upstream}} {doc}.rst@3ad9158\n{content}\n````\n"


class TermCheckTest(unittest.TestCase):
    def check(self, text, section="", cat=()):
        return tc.check_page(text, GL, lambda block: (section, dict(cat)))

    def test_an_evitar_variant_fails_anywhere_in_prose(self):
        self.assertEqual(len(self.check("Abrir los ajustes de administración.\n")), 1)
        self.assertEqual(len(self.check(page("Usar un back-end propio."))), 1)
        self.assertEqual(len(self.check(page("Desde su ordenador."))), 1)

    def test_code_roles_and_quoted_messages_are_not_prose(self):
        text = "Ver `back-end`, {guilabel}`ajustes de administración` y «back-end»; [x](https://a.example/back-end).\n"
        self.assertEqual(self.check(text), [])

    def test_a_block_carries_the_approved_form_of_its_sections_terms(self):
        self.assertEqual(len(self.check(page("Usar un motor propio."), "Use your own backend.")), 1)
        self.assertEqual(self.check(page("Usar backends propios."), "Use your own backends."), [])
        # «log in» is no log
        self.assertEqual(self.check(page("Iniciar sesión."), "Log in first."), [])
        self.assertEqual(len(self.check(page("Ver el archivo."), "See the log file.")), 1)

    def test_upstream_code_and_quoted_text_are_not_the_sections_terms(self):
        self.assertEqual(self.check(page("Habilitar la app."), "Enable the ``webhook_listeners`` app with a ``backend``."), [])
        self.assertEqual(self.check(page("El mensaje «Revise los registros»."), 'It says "Look at the backend logs".'), [])

    def test_headings_names_and_bold_labels(self):
        self.assertEqual(self.check(page("### Cambios de backend\n\nTexto."), "Backend changes\n===============\n\nText."), [])
        self.assertEqual(self.check(page("Ver la página."), "See code-backend and backend-x."), [])
        self.assertEqual(self.check(page("Hacer clic en «Open backend»."), "Click **Open backend**."), [])

    def test_an_official_msgstr_meets_the_register_too(self):
        # the site speaks «tú» (APS-Conecta/.github#30), official strings included
        text = page("Desde su ordenador, usted puede subir archivos.", "user_manual/x")
        self.assertEqual(len(self.check(text, cat=[("From your computer you can upload files.", "Desde su ordenador, usted puede subir archivos.")])), 2)
        # its upstream paragraph still demands no approved form: the meaning is the translators'
        self.assertEqual(self.check(page("Desde su computador puede subir archivos.", "user_manual/x"), "Use the server backend.",
                                    cat=[("Use the server backend.", "Desde su computador puede subir archivos.")]), [])

    def test_usted_and_vosotros_fail_tu_and_impersonal_pass(self):
        for bad in ("Usted puede subir sus archivos.", "Si usted tiene dudas, escribe.", "Nadie salvo Ud. lo ve.",
                    "Vosotros lo veréis."):
            self.assertTrue(self.check(bad + "\n"), bad)
        for ok in ("Haz clic en Guardar.", "Ahora puedes subir tus archivos.", "Hacer clic en Guardar.",
                   "Se pulsa el botón.", "Ustedes pueden subir archivos.", "Ejemplo: «¿Usted puede resumir su correo?»"):
            self.assertEqual(self.check(ok + "\n"), [], ok)

    def test_an_english_paragraph_is_reported_and_a_spanish_one_is_not(self):
        self.assertEqual(len(tc.check_english("Run the tests before you open a pull request.\n")), 1)
        self.assertEqual(tc.check_english("Ejecutar las pruebas antes de abrir una pull request.\n"), [])
        self.assertEqual(tc.check_english("El comando `run the tests` y «close the door» quedan fuera.\n"), [])


class ReadmeTest(unittest.TestCase):
    """term-check --readmes over one fixture catalogue row and its README (APS-Conecta/.github#22)."""

    ROW = {"repo": "totem"}

    def test_usted_vosotros_evitar_and_english_are_reported(self):
        for bad, finding in (
            ("Usted puede subir archivos.", "«Usted»: register is «tú» (weave-contract §3)"),
            ("Vosotros lo veréis.", "«Vosotros»: register is «tú» (weave-contract §3)"),
            ("Abrir los ajustes de administración.",
             "«ajustes de administración» → «Configuraciones de administración» (glosario.yml)"),
            ("Run the tests before you open a pull request.",
             "párrafo en inglés: «Run the tests before you open a pull request.»"),
        ):
            code, found, _ = readme_report(tc.main, self.ROW, f"# Totem\n\n{bad}\n")
            self.assertEqual((code, found), (1, [finding]), bad)

    def test_code_is_excluded(self):
        text = ("# Totem\n\nEjecutar las pruebas con `run the tests for you`.\n\n"
                "```bash\n# Run the tests before you open a pull request\nmake test\n```\n")
        self.assertEqual(readme_report(tc.main, self.ROW, text)[:2], (0, []))

    def test_one_readme_is_read_alone(self):
        for text, report in (
            ("Usted puede subir archivos.",
             (1, "ERROR totem/README.md: «Usted»: register is «tú» (weave-contract §3)\n"
                 "[term-check] 1 README(s); 1 hallazgo(s)\n")),
            ("Puedes subir archivos.", (0, "[term-check] 1 README(s); 0 hallazgo(s)\n")),
        ):
            rows = [self.ROW, {"repo": "farmacia"}]
            self.assertEqual(one_readme_report(tc.main, "totem", f"# Totem\n\n{text}\n", rows), report)

    def test_the_org_defaults_row_owes_no_readme(self):
        self.assertEqual(org_defaults_reports(tc.main),
                         ((0, "[term-check] 0 README(s); 0 hallazgo(s)\n"), APP_KIND_REPORT))


if __name__ == "__main__":
    unittest.main()
