"""term-check (scribe S5): one approved Spanish form per term, one register, no Spain-only forms."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_upstream import load, readme_checks_enforced, readme_report  # noqa: E402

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
        # owner 2026-10-10: «must be formal, direct, affirmative language», official strings included
        text = page("Desde su ordenador, puedes subir archivos.", "user_manual/x")
        self.assertEqual(len(self.check(text, cat=[("From your computer you can upload files.", "Desde su ordenador, puedes subir archivos.")])), 2)
        # its upstream paragraph still demands no approved form: the meaning is the translators'
        self.assertEqual(self.check(page("Desde su computador puede subir archivos.", "user_manual/x"), "Use the server backend.",
                                    cat=[("Use the server backend.", "Desde su computador puede subir archivos.")]), [])

    def test_tuteo_and_vosotros_fail_impersonal_and_usted_pass(self):
        for bad in ("Haz clic en Guardar.", "Ahora puedes subir tus archivos.", "Si tienes dudas, escribe.",
                    "Vosotros lo veréis."):
            self.assertTrue(self.check(bad + "\n"), bad)
        for ok in ("Hacer clic en Guardar.", "Puede subir sus archivos.", "Se pulsa el botón.",
                   "Ejemplo: «¿Puedes resumir tu correo?»", "El sistema elige un servidor y recuerda la elección."):
            self.assertEqual(self.check(ok + "\n"), [], ok)

    def test_an_english_paragraph_is_reported_and_a_spanish_one_is_not(self):
        self.assertEqual(len(tc.check_english("Run the tests before you open a pull request.\n")), 1)
        self.assertEqual(tc.check_english("Ejecutar las pruebas antes de abrir una pull request.\n"), [])
        self.assertEqual(tc.check_english("El comando `run the tests` y «close the door» quedan fuera.\n"), [])


class ReadmeTest(unittest.TestCase):
    """term-check --readmes over one fixture catalogue row and its README (APS-Conecta/.github#22)."""

    ROW = {"repo": "totem"}

    def test_tuteo_vosotros_evitar_and_english_are_reported(self):
        for bad, finding in (
            ("Haz clic en Guardar.", "«Haz»: register is «usted» or impersonal (weave-contract §3)"),
            ("Vosotros lo veréis.", "«Vosotros»: register is «usted» or impersonal (weave-contract §3)"),
            ("Abrir los ajustes de administración.",
             "«ajustes de administración» → «Configuraciones de administración» (glosario.yml)"),
            ("Run the tests before you open a pull request.",
             "párrafo en inglés: «Run the tests before you open a pull request.»"),
        ):
            code, found, _ = readme_report(tc.main, self.ROW, f"# Totem\n\n{bad}\n")
            self.assertEqual((code, found), (0, [finding]), bad)

    def test_code_is_excluded(self):
        text = ("# Totem\n\nEjecutar las pruebas con `run the tests for you`.\n\n"
                "```bash\n# Run the tests before you open a pull request\nmake test\n```\n")
        self.assertEqual(readme_report(tc.main, self.ROW, text)[:2], (0, []))

    def test_the_switch_turns_findings_into_failures(self):
        with readme_checks_enforced():
            code, _, out = readme_report(tc.main, self.ROW, "# Totem\n\nHaz clic en Guardar.\n")
        self.assertEqual(code, 1)
        self.assertIn("ERROR totem/README.md: «Haz»: register is «usted» or impersonal", out)


if __name__ == "__main__":
    unittest.main()
