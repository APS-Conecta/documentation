"""Tests for the upstream machinery: upstreamlib, upstream-fidelity, rebrand-check (scribe S2b).

Every fidelity rule has a passing fixture and a planted violation, so a rule that stops firing
shows up here before it shows up as a wrong page on the site.
"""

import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from unittest import mock

import re

from docutils import nodes
import yaml

TOOLS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(TOOLS))
import github  # noqa: E402
import upstreamlib as u  # noqa: E402

# The lists of forms of the shared voice check, as its script holds them at 5e646ea. The tests read this copy; only
# the tests of the download itself and the one of this copy's shape call DOWNLOAD.
VOICE_CHECK = """\
IMPERATIVES="Escriba Elija Revise Ingrese Seleccione Intente Recargue Avise Vuelva Agregue Cambie Descargue Suba
Guarde Confirme Pida Haga Pulse Presione Espere Verifique Asegúrese Indique Contacte Introduzca Inténtelo
Declare Quite Reclasifique Restaure Corrija Ponga Deje Cargue Dirija Acerque Toque Mire Escuche Finalice Marque
Actualice Compruebe Convierta"
NOUN_FORMS="Cierre"
ENGLISH_FORMS="Complete Retire"
"""
DOWNLOAD = u.voice_check
u.voice_check = lambda: VOICE_CHECK


def load(name):
    spec = importlib.util.spec_from_file_location(
        name.replace("-", "_"), TOOLS / f"{name}.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The Dockerfile, under APS_ORG_ROOT, of the image that ships the suite's Nextcloud.
SUITE_DOCKERFILE = "gestion-aio/aps/images/nextcloud/Dockerfile"
# A suite checkout for a build whose links name the major: a fixture, not this box's suite repo.
SUITE_ORG = {SUITE_DOCKERFILE: "ENV NEXTCLOUD_VERSION=34.0.7\n"}


@contextlib.contextmanager
def fixture_org(files):
    """A temporary APS_ORG_ROOT holding `files` (path under the root → text), set for the block."""
    with tempfile.TemporaryDirectory() as tmp:
        for rel, text in files.items():
            (Path(tmp) / rel).parent.mkdir(parents=True, exist_ok=True)
            (Path(tmp) / rel).write_text(text, encoding="utf-8")
        with mock.patch.dict(os.environ, {"APS_ORG_ROOT": tmp}):
            yield Path(tmp)


@contextlib.contextmanager
def sandbox(**programs):
    """A temporary folder with `programs` (name → script) first on the PATH and outside any CI job's count of waits.
    In a script that starts Python, `time.sleep` writes its seconds to the file `waits` instead."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        for name, script in programs.items():
            (tmp / name).write_text(script, encoding="utf-8")
            (tmp / name).chmod(0o755)
        (tmp / "sitecustomize.py").write_text(
            f"import time\ntime.sleep = lambda s: print(s, file=open({str(tmp / 'waits')!r}, 'a'))\n", encoding="utf-8")
        env = {k: v for k, v in os.environ.items() if k not in ("RUNNER_TEMP", "SUITE_SRC", "GH_TOKEN")}
        env |= {"PATH": f"{tmp}:{env['PATH']}", "PYTHONPATH": str(tmp), "ASKED": str(tmp / "asked"),
                "GIT_TERMINAL_PROMPT": "0", "LC_ALL": "C.UTF-8"}
        with mock.patch.dict(os.environ, env, clear=True):
            yield tmp


@contextlib.contextmanager
def fixture_catalogue(rows, files):
    """fixture_org whose catalogo.yml, holding `rows`, stands in for the site's (upstreamlib.CATALOGUE)."""
    with fixture_org(files) as root:
        (root / "catalogo.yml").write_text(yaml.safe_dump({"repos": rows}, allow_unicode=True), encoding="utf-8")
        with mock.patch.object(u, "CATALOGUE", root / "catalogo.yml"):
            yield root


def readme_report(main, row, text):
    """What `<tool> --readmes` prints for one fixture row whose README is `text` (None: no README):
    (exit code, the row's findings, the whole output)."""
    readme = f"{row['repo']}/{row.get('readme', 'README.md')}"
    with fixture_catalogue([row], {} if text is None else {readme: text}):
        code, out = run_main(main, ["--readmes"])
    prefix = f"ERROR {readme}: "
    return code, [ln[len(prefix):] for ln in out.splitlines() if ln.startswith(prefix)], out


# The `.github` row as catalogo.yml lists it.
ORG_DEFAULTS_ROW = {"repo": ".github", "kind": "org-defaults"}
# The same row with the kind `app`.
APP_KIND_ROW = {**ORG_DEFAULTS_ROW, "kind": "app"}
# What `<tool> --readmes` reports for APP_KIND_ROW with no README: (exit code, the row's findings).
APP_KIND_REPORT = (1, ["el README no existe"])


def org_defaults_reports(main):
    """`<tool> --readmes` over ORG_DEFAULTS_ROW with no README, then over APP_KIND_ROW:
    ((exit code, the whole output), (exit code, the row's findings))."""
    code, _, out = readme_report(main, ORG_DEFAULTS_ROW, None)
    return (code, out), readme_report(main, APP_KIND_ROW, None)[:2]


def one_readme_report(main, repo, text, rows):
    """What `<tool> --readme <repo> <file>` prints for a file holding `text` (None: no file), with `rows`
    as the catalogue and no clone under APS_ORG_ROOT: (exit code, the whole output)."""
    with fixture_catalogue(rows, {} if text is None else {"given.md": text}) as root:
        return run_main(main, ["--readme", repo, str(root / "given.md")])


def run_main(main, argv):
    """A tool's main(argv) as its command runs it, a sys.exit included: (exit code, what it printed)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            code = main(argv)
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue()


# A curl that reaches no host.
UNREACHABLE = "#!/bin/bash\necho 'curl: (6) Could not resolve host: raw.githubusercontent.com' >&2\nexit 6\n"

fidelity = load("upstream-fidelity")
rebrand_check = load("rebrand-check")

CFG = {
    "source": {
        "manuals": ["user_manual", "admin_manual"],
        "catalog": "user_manual/locale/es/LC_MESSAGES/{path}.pot",
        "external": {
            "user_manual": "https://docs.example/{major}/u/{path}.html",
            "admin_manual": "https://docs.example/{major}/a/{path}.html",
        },
        "version_from": {"file": "x", "pattern": "x"},
    },
    "rename": {
        "from": "Nextcloud",
        "to": "APS Conecta Gestión",
        "keep": ["Nextcloud GmbH", "Nextcloud Desktop"],
        "exempt_pages": ["aviso"],
    },
    "exclude": ["user_manual/contents"],
    "map": [
        {"from": "user_manual/webinterface", "to": "usuario/interfaz-web.md"},
        {"from": "user_manual/userpreferences", "to": "usuario/perfil.md"},
        {"from": "user_manual/user_2fa", "to": "usuario/perfil.md"},
        {"from": "user_manual/files/*", "to": "usuario/archivos/{path}.md"},
        {
            "from": "admin_manual/installation/*",
            "to": "administracion/instalacion/{path}.md",
            "difiere": "administracion/aio",
        },
    ],
}

UPSTREAM = """\
.. _webgui:

=====================
Using the web interface
=====================

You can access your Nextcloud files with the Nextcloud Web interface.

Navigating
----------

Click a folder name in the file list to open it, then use the
breadcrumb bar at the top. See :doc:`files/sharing` and :ref:`quota`.

.. code-block:: bash
   :caption: list

   ls -la

Run ``occ files:scan`` after a manual copy. Read `the guide <https://example.org/g>`_.

Details
~~~~~~~

The sidebar shows details.
"""

GOOD = """\
### Navegar

Hacer clic en el nombre de una carpeta de la lista para abrirla y usar la barra de ruta superior. Ver {nc-doc}`user_manual/files/sharing` y {nc-ref}`quota`.

```bash
ls -la
```

Ejecutar `occ files:scan` tras una copia manual. Leer [la guía](https://example.org/g).

#### Detalles

Puede acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud.

La barra lateral muestra los detalles.
"""


def block(content, arg="user_manual/webinterface.rst@3ad9158", options=None):
    return u.blocks(
        f"````{{upstream}} {arg}\n"
        + "".join(f":{k}: {v}\n" for k, v in (options or {}).items())
        + content
        + "````\n"
    )[0]


CATALOG = {
    "You can access your Nextcloud files with the Nextcloud Web interface.": "Puede acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud."
}


class MapTest(unittest.TestCase):
    def test_prefix_rule_slugs_the_path(self):
        self.assertEqual(
            u.destination("user_manual/files/access_webgui", CFG)[0],
            "usuario/archivos/access-webgui.md",
        )

    def test_exact_rule_and_exclusion(self):
        self.assertEqual(
            u.destination("user_manual/webinterface", CFG)[0], "usuario/interfaz-web.md"
        )
        self.assertIsNone(u.destination("user_manual/contents", CFG))
        with self.assertRaises(LookupError):
            u.destination("user_manual/unknown", CFG)

    def test_deliberate_weave_is_allowed_a_path_collision_is_not(self):
        self.assertEqual(
            u.map_problems(
                ["user_manual/userpreferences", "user_manual/user_2fa"], CFG
            ),
            [],
        )
        clash = dict(
            CFG,
            map=CFG["map"]
            + [{"from": "user_manual/talk/*", "to": "usuario/archivos/{path}.md"}],
        )
        self.assertEqual(
            u.map_problems(["user_manual/files/x", "user_manual/talk/x"], clash),
            [
                "user_manual/talk/x: page usuario/archivos/x.md already holds user_manual/files/x"
            ],
        )


class RenameTest(unittest.TestCase):
    def test_renames_the_product_and_keeps_legal_names(self):
        self.assertEqual(
            u.rename(
                "Nextcloud lo gestiona Nextcloud GmbH; instalar Nextcloud Desktop.", CFG
            ),
            "APS Conecta Gestión lo gestiona Nextcloud GmbH; instalar Nextcloud Desktop.",
        )
        self.assertEqual(
            u.rename("nextcloud.com y NextcloudPi", CFG), "nextcloud.com y NextcloudPi"
        )

    def test_the_plural_has_its_own_form(self):
        # «una nube de Nextclouds» (federated sharing, official msgstr) kept the vendor name
        import copy
        cfg = copy.deepcopy(CFG)
        cfg["rename"]["forms"] = {"Nextclouds": "instancias de APS Conecta Gestión"}
        self.assertEqual(u.rename("su propia nube de Nextclouds y Nextcloud.", cfg),
                         "su propia nube de instancias de APS Conecta Gestión y APS Conecta Gestión.")
        self.assertEqual(len(u.leftovers("una nube de Nextclouds", cfg)), 1)

    def test_a_casing_typo_of_the_name_is_a_leftover(self):
        # «los usuarios de NextCloud» (upstream typo) passed every gate and showed the vendor name;
        # lower case (paths, databases) and compound identifiers (NextcloudPi, NEXTCLOUD_URL) stay
        text = "los usuarios de NextCloud, NEXTCLOUD; el directorio nextcloud, NextcloudPi y NEXTCLOUD_URL"
        self.assertEqual(len(u.leftovers(text, CFG)), 2)

    def test_rebrand_check_reads_only_visible_prose(self):
        html = (
            "<p>Abrir Nextcloud.</p><pre>nextcloud Nextcloud</pre><code>Nextcloud</code>"
            '<p class="atribucion">documentación de Nextcloud</p><p>Nextcloud GmbH</p>'
        )
        text = rebrand_check.visible_text(html)
        self.assertEqual(len(u.leftovers(text, CFG)), 1)
        nav = '<a href="../aviso.html#origen">Origen: distribución derivada de Nextcloud</a><a href="x.html">Nextcloud</a>'
        self.assertEqual(len(u.leftovers(rebrand_check.visible_text(nav, ("aviso.html",)), CFG)), 1)


    def test_the_vendor_keeps_its_name(self):
        # audit (user-manual-desktop-1): «APS Conecta Gestión ofrece oficialmente el cliente como
        # AppImage» on a page linking to nextcloud.com is a false claim
        cfg = dict(CFG, rename=dict(CFG["rename"], keep_hosts=["nextcloud.com", "github.com/nextcloud"]))
        self.assertTrue(u.vendor_link("https://nextcloud.com/download/", cfg))
        self.assertTrue(u.vendor_link("https://www.nextcloud.com/x", cfg))
        self.assertTrue(u.vendor_link("https://github.com/nextcloud/server/wiki", cfg))
        self.assertFalse(u.vendor_link("https://github.com/APS-Conecta/gestion-aio", cfg))
        self.assertFalse(u.vendor_link("https://notnextcloud.com/", cfg))
        html = (
            '<p><a href="https://nextcloud.com/download">página de descargas de Nextcloud</a> '
            '<span class="vendor">Nextcloud</span> ofrece la AppImage; '
            '<a href="otra.html">Nextcloud</a></p>'
        )
        self.assertEqual(len(u.leftovers(rebrand_check.visible_text(html, (), cfg), cfg)), 1)

    def test_an_autolink_shows_its_url_not_prose(self):
        # user-manual-groupware-2: <https://www.reddit.com/r/Nextcloud/…> is URL text, which the
        # build leaves alone (rebrand.py: reference text == refuri); the check must agree
        url = "https://www.reddit.com/r/Nextcloud/comments/5rcypb/x/"
        html = f'<p>Gracias: <a class="reference external" href="{url}">{url}</a>. <a href="{url}">foro de Nextcloud</a></p>'
        self.assertEqual(len(u.leftovers(rebrand_check.visible_text(html), CFG)), 1)

    def test_a_vendor_title_keeps_its_name_in_its_plain_copies(self):
        # app-publishing-maintenance-1: «# Las reglas de la tienda de apps de {vendor}`Nextcloud`»;
        # Sphinx copies a title into <title> and every toctree entry as plain text
        page = ('<title>Las reglas de la tienda de apps de Nextcloud - Documentación</title>'
                '<h1>Las reglas de la tienda de apps de <span class="vendor">Nextcloud</span>'
                '<a class="headerlink" href="#x" title="Link to this heading">¶</a></h1>')
        titles = rebrand_check.vendor_titles([page, "<h1>Arquitectura de Nextcloud</h1>"])
        self.assertEqual(titles, {"Las reglas de la tienda de apps de Nextcloud"})
        nav = ('<a href="publishing.html">Las reglas de la tienda de apps de Nextcloud</a>'
               '<a href="files.html">Arquitectura de Nextcloud</a>')
        for html, n in ((page, 0), (nav, 1)):
            self.assertEqual(len(u.leftovers(rebrand_check.visible_text(html, (), CFG, titles), CFG)), n)


class ClientNameTest(unittest.TestCase):
    """The desktop, Android and iOS clients are installed from a store under «Nextcloud», so the
    site names them {vendor}`Nextcloud` (owner, 2026-10-10, documentation#136)."""

    def test_a_renamed_store_client_is_reported(self):
        text = ("Instale el cliente Android de APS Conecta Gestión desde Google Play. "
                "El cliente de sincronización de escritorio de APS Conecta Gestión sube los cambios. "
                "Sin la aplicación móvil de APS Conecta Gestión, siga estos pasos. "
                "Los clientes oficiales de APS Conecta Gestión. La biblioteca de Android de APS Conecta Gestión.")
        self.assertEqual(len(rebrand_check.name_problems(text, CFG)), 5)

    def test_the_platform_keeps_the_product_name(self):
        text = ("Los clientes HTTP de APS Conecta Gestión. Varias aplicaciones cliente contra su cuenta de "
                "APS Conecta Gestión. La biblioteca de Vue de APS Conecta Gestión. Las bibliotecas de "
                "terceros de APS Conecta Gestión. El cliente web de APS Conecta Gestión.")
        self.assertEqual(rebrand_check.name_problems(text, CFG), [])

    def test_a_vendor_marked_client_passes(self):
        html = '<p>El cliente de escritorio de <span class="vendor">Nextcloud</span> sincroniza.</p>'
        self.assertEqual(rebrand_check.name_problems(rebrand_check.visible_text(html), CFG), [])

    def test_a_renamed_image_is_reported(self):
        text = ("Vienen en la imagen de APS Conecta Gestión de la suite. La imagen propia de APS Conecta Gestión. "
                "Las imágenes propias de APS Conecta Gestión. En la imagen de APS Conecta Gestión 34.")
        self.assertEqual(len(rebrand_check.name_problems(text, CFG)), 4)

    def test_other_images_pass(self):
        text = "Vienen en la imagen de la suite. Las imágenes de fondo de APS Conecta Gestión."
        self.assertEqual(rebrand_check.name_problems(text, CFG), [])


class RstTest(unittest.TestCase):
    def test_headings_levels_follow_first_seen_style(self):
        self.assertEqual(
            [(lv, t) for lv, t, _ in u.rst_headings(UPSTREAM)],
            [(1, "Using the web interface"), (2, "Navigating"), (3, "Details")],
        )

    def test_section_by_label_and_by_slug(self):
        self.assertIn("Navigating", u.rst_section(UPSTREAM, "webgui"))
        self.assertNotIn("Using the web interface", u.rst_section(UPSTREAM))
        self.assertTrue(
            u.rst_section(UPSTREAM, "details").strip().startswith("The sidebar")
        )
        with self.assertRaises(LookupError):
            u.rst_section(UPSTREAM, "nope")

    def test_code_literals_links_and_xrefs(self):
        self.assertEqual(u.rst_code_blocks(UPSTREAM), ["ls -la"])
        self.assertEqual(u.rst_inline_literals(UPSTREAM), ["occ files:scan"])
        self.assertEqual(u.rst_links(UPSTREAM), {"https://example.org/g"})
        self.assertEqual(
            u.rst_xrefs(UPSTREAM, "user_manual/webinterface"),
            [("doc", "user_manual/files/sharing"), ("ref", "quota")],
        )
        self.assertEqual(u.absolute_doc("admin_manual/a/b", "../c"), "admin_manual/c")

    def test_literal_block_after_double_colon(self):
        self.assertEqual(
            u.rst_code_blocks("Run this::\n\n   occ status\n   occ check\n\nThen."),
            ["occ status\nocc check"],
        )


class BlockTest(unittest.TestCase):
    def test_four_backtick_block_holds_code_and_options(self):
        b = block(GOOD, options={"difiere": "administracion/aio"})
        self.assertEqual(
            (b["doc"], b["sha"], b["anchor"]),
            ("user_manual/webinterface", "3ad9158", ""),
        )
        self.assertEqual(b["options"], {"difiere": "administracion/aio"})
        self.assertEqual(u.myst_code_blocks(b["content"]), ["ls -la"])
        self.assertEqual([lv for lv, _ in u.myst_headings(b["content"])], [3, 4])

    def test_bad_argument_is_reported(self):
        found, _ = fidelity.check_block(
            block(GOOD, arg="webinterface@zz"), "usuario/interfaz-web.md", "", {}, CFG
        )
        self.assertIn("is not <manual>/<path>.rst@<sha>", found[0])


class FidelityTest(unittest.TestCase):
    def check(
        self,
        content,
        page="usuario/interfaz-web.md",
        arg="user_manual/webinterface.rst@3ad9158",
        options=None,
        catalog=CATALOG,
    ):
        return fidelity.check_block(
            block(content, arg, options), page, UPSTREAM, catalog, CFG
        )

    def test_faithful_block_passes(self):
        found, ai = self.check(GOOD)
        self.assertEqual(found, [])
        self.assertGreaterEqual(
            ai, 1
        )  # the paragraphs with no official string are counted

    def test_misplaced_and_unmapped(self):
        self.assertIn(
            "belongs on usuario/interfaz-web.md",
            self.check(GOOD, page="usuario/x.md")[0][0],
        )
        self.assertIn(
            "not in upstream.yml",
            self.check(GOOD, arg="user_manual/nope.rst@3ad9158")[0][0],
        )

    def test_difiere_required(self):
        found, _ = fidelity.check_block(
            block(GOOD, "admin_manual/installation/x.rst@3ad9158"),
            "administracion/instalacion/x.md",
            UPSTREAM,
            {},
            CFG,
        )
        self.assertTrue(any("needs :difiere:" in f for f in found), found)

    def test_heading_structure(self):
        found, _ = self.check(GOOD.replace("#### Detalles", "### Detalles"))
        self.assertTrue(any("headings" in f for f in found), found)

    def test_code_must_be_byte_identical(self):
        found, _ = self.check(GOOD.replace("ls -la", "ls -l"))
        self.assertTrue(any("code blocks differ" in f for f in found), found)

    def test_inline_literal_translated(self):
        found, _ = self.check(
            GOOD.replace("`occ files:scan`", "`occ archivos:escanear`")
        )
        self.assertTrue(any("inline literals" in f for f in found), found)

    def test_links_and_xrefs(self):
        found, _ = self.check(
            GOOD.replace("https://example.org/g", "https://example.org/otra")
        )
        self.assertTrue(any("external links" in f for f in found), found)
        found, _ = self.check(GOOD.replace("{nc-ref}`quota`", "{nc-ref}`cuota`"))
        self.assertTrue(any("cross-references" in f for f in found), found)

    def test_official_wording_is_verbatim(self):
        found, _ = self.check(
            GOOD.replace("Puede acceder a sus archivos", "Usted accede a sus archivos")
        )
        self.assertTrue(
            any("official Spanish not used verbatim" in f for f in found), found
        )

    def test_an_uncut_block_keeps_its_official_wording(self):
        # a re-translation is no cut, however far it strays from the msgstr
        official = CATALOG["You can access your Nextcloud files with the Nextcloud Web interface."]
        for rewrite in ("Con la interfaz web de Nextcloud se accede a los archivos de Nextcloud.",
                        "La interfaz web permite entrar a todo lo guardado."):
            found, _ = self.check(GOOD.replace(official, rewrite))
            self.assertTrue(any("official Spanish not used verbatim" in f for f in found), (rewrite, found))

    def test_an_official_msgstr_off_register_is_adapted_not_copied(self):
        # the site speaks «tú» (APS-Conecta/.github#30): a msgstr in «usted» is adapted to it, not copied
        for usted in ("Usted puede acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      "Nadie salvo Ud. accede a sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      "Haga clic para acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      "Abra Nextcloud y seleccione sus archivos en la interfaz web de Nextcloud.",
                      "Asegúrese de acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      "Ciérrelo tras acceder a sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      # forms only the shared voice check holds: an IMPERATIVES and an ENGLISH_FORMS word
                      "Actualice sus archivos en Nextcloud con la interfaz web de Nextcloud.",
                      "Complete sus archivos en Nextcloud con la interfaz web de Nextcloud."):
            with self.subTest(usted):
                found, _ = self.check(GOOD, catalog={k: usted for k in CATALOG})
                self.assertFalse(any("not used verbatim" in f for f in found), found)

    def test_a_host_that_refuses_every_try_leaves_the_other_tests_green(self):
        u.usted_imperative.cache_clear()
        with sandbox(curl=UNREACHABLE), mock.patch("time.sleep"):
            # «actualice» is one of the recorded forms, «zarpe» only of off_register_from's host
            self.assertEqual([u.off_register("Actualice."), u.off_register("Zarpe.")], [True, False])

    def test_the_recorded_voice_check_has_the_shape_of_the_shared_one(self):
        # the one test that asks the network: a single try, which spends none of the waits a CI job shares
        with sandbox(), mock.patch.object(github, "WAITS", ()):
            try:
                shared = DOWNLOAD()
            except SystemExit as stop:
                if not github.REFUSED.search(str(stop)):
                    raise
                print(f"\n[test_upstream] the shape of VOICE_CHECK was not checked: {stop}", file=sys.stderr)
                self.skipTest(str(stop))
        recorded, pinned = ({name for name, words in u.VOICE_CHECK_LIST.findall(script) if re.fullmatch(r"[\w\s]+", words)}
                            for script in (VOICE_CHECK, shared))
        self.assertEqual(recorded, pinned, "record the lists of the shared voice check again in VOICE_CHECK")

    def ask_the_host(self):
        """off_register reads the forms with the build's own download for the rest of the test."""
        self.enterContext(mock.patch.object(u, "voice_check", DOWNLOAD))
        u.usted_imperative.cache_clear()
        self.addCleanup(u.usted_imperative.cache_clear)

    def test_an_unreachable_voice_check_stops_the_check(self):
        # off_register reads the shared voice check's forms and nothing else: offline, the check stops
        self.ask_the_host()
        with sandbox(curl=UNREACHABLE), mock.patch("time.sleep"):
            with self.assertRaises(SystemExit) as stop:
                u.off_register("Escriba su nombre.")
        self.assertIn("cannot read the shared voice check", str(stop.exception))

    def off_register_from(self, *answers):
        """off_register("Zarpe.") with the shared voice check on a local host that gives `answers` in turn, the last
        one from then on: a status, "drop" (no answer), "cut" (half the file) or a function of the seconds waited so
        far that gives one of them. Returns the result, or the message
        of the stop, with the paths requested and the waits between them."""
        script, paths = b'IMPERATIVES="zarpe"\nENGLISH_FORMS="complete"\nNOUN_FORMS="cierre"\n', []
        waits = []

        class Host(BaseHTTPRequestHandler):
            def do_GET(self):
                answer = answers[min(len(paths), len(answers) - 1)]
                answer = answer(sum(waits)) if callable(answer) else answer
                paths.append(self.path)
                if answer == "drop":
                    return
                self.send_response(200 if answer == "cut" else answer)
                self.send_header("Content-Length", str(len(script)))
                self.end_headers()
                self.wfile.write(script[:len(script) // 2] if answer == "cut" else script)

            def log_message(self, *args):
                pass

        self.ask_the_host()
        with ThreadingHTTPServer(("127.0.0.1", 0), Host) as server:
            Thread(target=server.serve_forever, daemon=True).start()
            local = f"http://127.0.0.1:{server.server_port}"
            curl = f'#!/bin/bash\nexec {shutil.which("curl")} "${{@/#https:\\/\\/raw.githubusercontent.com/{local}}}"\n'
            with sandbox(curl=curl), mock.patch("time.sleep", waits.append):
                try:
                    result = u.off_register("Zarpe.")
                except SystemExit as stop:
                    result = str(stop)
            server.shutdown()
        return result, paths, waits

    def test_a_voice_check_download_that_fails_once_is_tried_again(self):
        for failure in (500, 503, 429, "drop", "cut"):
            with self.subTest(failure):
                result, paths, waits = self.off_register_from(failure, 200)
                self.assertIs(result, True)
                self.assertEqual(len(paths), 2)
                self.assertEqual([wait > 0 for wait in waits], [True])

    def test_a_voice_check_that_is_refused_for_a_minute_is_read(self):
        result, _, waits = self.off_register_from(lambda waited: 503 if waited < 60 else 200)
        self.assertIs(result, True)
        self.assertGreaterEqual(sum(waits), 60)

    def test_a_voice_check_that_is_gone_stops_at_the_first_answer(self):
        for status in (404, 403, 499):
            with self.subTest(status):
                result, paths, waits = self.off_register_from(status, 200)
                self.assertRegex(str(result), rf"https://raw\.githubusercontent\.com{re.escape(paths[0])}: .*{status}")
                self.assertEqual((len(paths), waits), (1, []))

    def test_a_voice_check_that_keeps_failing_stops_after_a_few_tries(self):
        for failure, reason in ((503, "503"), ("cut", "transfer closed")):
            with self.subTest(failure):
                result, paths, waits = self.off_register_from(failure)
                self.assertRegex(str(result), rf"https://raw\.githubusercontent\.com{re.escape(paths[0])}: .*{reason}")
                self.assertEqual((len(paths), sum(waits)), (5, 65))

    def test_an_official_msgstr_in_tu_is_copied_verbatim(self):
        # a msgstr in «tú» is demanded verbatim, the noun «cierre» and words that only begin like a formal imperative
        # («subapartado», «elijas») included
        for tu in ("Puedes acceder a tus archivos en Nextcloud con la interfaz web de Nextcloud.",
                   "Al cierre del día, tus archivos quedan en Nextcloud con la interfaz web de Nextcloud.",
                   "Abre el subapartado de tus archivos en Nextcloud con la interfaz web de Nextcloud.",
                   "Cuando elijas tus archivos, accedes a ellos en Nextcloud con la interfaz web de Nextcloud."):
            with self.subTest(tu):
                found, _ = self.check(GOOD, catalog={k: tu for k in CATALOG})
                self.assertTrue(any("not used verbatim" in f for f in found), found)

    def test_english_paragraph(self):
        found, _ = self.check(
            GOOD
            + "\nYou can open the file in the sidebar and then share it with your team.\n",
            catalog={},
        )
        self.assertTrue(any("reads as English" in f for f in found), found)

    def test_directive_needs_a_colon_fence(self):
        found, _ = self.check(GOOD + "\n```{note}\nUna nota.\n```\n")
        self.assertTrue(any("colon fence" in f for f in found), found)
        ok, _ = self.check(GOOD + "\n:::{note}\nUna nota.\n:::\n")
        self.assertEqual(ok, [])

    def test_labels_are_upstreams(self):
        up = UPSTREAM.replace(
            "Details\n~~~~~~~", ".. _details-label:\n\nDetails\n~~~~~~~"
        )

        def check(content, up=up):
            return fidelity.check_block(block(content), "usuario/interfaz-web.md", up, CATALOG, CFG)[0]

        labelled = GOOD.replace("#### Detalles", "(nc-details-label)=\n#### Detalles")
        self.assertEqual(check(labelled), [])
        # ManagingExApps indents its `.. _advanced_deploy_options_cli:` target
        self.assertEqual(check(labelled, up.replace(".. _details", " .. _details")), [])
        found = check(GOOD.replace("#### Detalles", "(nc-detalles)=\n#### Detalles"))
        self.assertTrue(any("labels" in f for f in found), found)

    def test_a_cut_passes(self):
        # a suite removal may cut upstream lines
        self.assertEqual(self.check(GOOD.replace(" Leer [la guía](https://example.org/g).", ""))[0], [])
        kept = "### Navegar\n\nHacer clic en el nombre de una carpeta de la lista para abrirla.\n"
        self.assertEqual(self.check(kept)[0], [])

    def test_an_addition_fails(self):
        for added, rule in (
            ("Ver [otra](https://example.org/otra).", "external links"),
            ("Ver {nc-ref}`otra`.", "cross-references"),
            ("Ejecutar `occ extra`.", "inline literals"),
            ("```bash\nrm -rf x\n```", "code blocks"),
            ("#### Más\n\nOtro texto.", "headings"),
            ("(nc-otra)=", "labels"),
        ):
            found, _ = self.check(GOOD.replace("#### Detalles", f"{added}\n\n#### Detalles"))
            self.assertTrue(any(rule in f for f in found), (added, found))


SHARING = """\
==============
File sharing
==============

Share files with others.

Public links
------------

Go to your ``Files`` page.

==============
Federated shares
==============

Share across servers.

Creating
--------

Open the sidebar.
"""

SHARING_PAGE = """\
### Enlaces públicos

Vaya a su página de `Archivos`.

## Recursos compartidos en federación

Compartir entre servidores.

### Crear

Abrir la barra lateral.
"""


OFFICIAL = {"Go to your ``Files`` page.": "Vaya a su página de ``Archivos``."}


class PilotTest(unittest.TestCase):
    """What the first weave batches (user-manual-talk-3, user-manual-files-2) found in the gate."""

    def sharing(self, content, catalog):
        return fidelity.check_block(
            block("Compartir archivos con otras personas.\n\n" + content,
                  "user_manual/files/sharing.rst@3ad9158"),
            "usuario/archivos/sharing.md", SHARING, catalog, CFG,
        )[0]

    def test_an_official_section_title_is_a_heading(self):
        found, _ = self.check_title()
        self.assertEqual(found, [])

    def check_title(self):
        return fidelity.check_block(
            block(GOOD.replace("### Navegar", "### Navegación")),
            "usuario/interfaz-web.md", UPSTREAM,
            dict(CATALOG, Navigating="Navegación"), CFG,
        )

    def test_levels_rank_styles_over_the_whole_document(self):
        # «Federated shares» reuses the title's overline: a sibling of the title, above «Public links».
        self.assertEqual(self.sharing(SHARING_PAGE, OFFICIAL), [])
        flat = SHARING_PAGE.replace("## Recursos", "### Recursos")
        self.assertTrue(any("headings" in f for f in self.sharing(flat, OFFICIAL)))

    def test_an_official_msgstr_may_translate_a_literal(self):
        self.assertEqual(self.sharing(SHARING_PAGE, OFFICIAL), [])
        # without the official string the literal stays byte-identical
        self.assertTrue(any("inline literals" in f for f in self.sharing(SHARING_PAGE, {})))


    def test_a_brace_inside_code_is_not_a_role(self):
        # user_manual/talk/call_from_anywhere: ``Call {user}`` followed by real roles
        self.assertEqual(
            u.myst_inline_literals(
                "Seleccionar `Call {user}`.\n\nVer {nc-doc}`Llamar <user_manual/talk/call>` y `otro`."
            ),
            ["Call {user}", "otro"],
        )

class ContractV2Test(unittest.TestCase):
    """Constructs the first batches met that the contract and gate did not name (user-manual-desktop-1)."""

    RST = (
        "See the `Admin manual`_ and https://b.example/y.\n\n"
        "Read `the guide <https://c.example/g>`_.\n\n"
        ".. _Admin manual: https://a.example/x\n"
    )

    def test_named_and_bare_links_are_links(self):
        self.assertEqual(
            u.rst_links(self.RST), {"https://a.example/x", "https://b.example/y", "https://c.example/g"}
        )

    def test_reference_links_and_autolinks_match(self):
        page = (
            "Ver el [manual de administración][Admin manual] y <https://b.example/y>.\n\n"
            "Leer [la guía](https://c.example/g).\n\n"
            "[Admin manual]: https://a.example/x\n"
        )
        self.assertEqual(u.myst_links(page), u.rst_links(self.RST))
        # a URL dropped from the page is caught
        self.assertNotEqual(u.myst_links(page.replace(" y <https://b.example/y>", "")), u.rst_links(self.RST))

    def test_an_indented_code_line_is_not_prose(self):
        rst = "the command line would be::\n\n  $ cmd --path /Music \\\n        https://server/nextcloud\n\nDone.\n"
        self.assertEqual(u.rst_links(rst), set())
        self.assertNotIn("https://server/nextcloud", " ".join(u.rst_paragraphs(rst)))

    def test_plain_reads_rst_and_myst_shapes_the_same(self):
        # user-manual-files-1: msgstrs end in "::" and carry named references and bare URLs
        self.assertEqual(u.plain("Por ejemplo::"), "Por ejemplo:")
        self.assertEqual(u.plain("Monte el recurso ::"), "Monte el recurso")
        self.assertEqual(u.plain("Use `WinHTTP`_ y KB2123563_."), "Use WinHTTP y KB2123563.")
        self.assertEqual(u.plain("Use [WinHTTP][WinHTTP] y [KB2123563][KB2123563]."), "Use WinHTTP y KB2123563.")
        self.assertEqual(
            u.plain("en un enlace <https://example.com/s/kFy9>, abra"), "en un enlace https://example.com/s/kFy9, abra"
        )

    def test_a_fence_inside_a_list_item_is_code(self):
        page = "1. Instalar:\n\n   ```bash\n   sudo apt install davfs2\n   ```\n\n2. Montar.\n"
        self.assertEqual(u.myst_code_blocks(page), ["sudo apt install davfs2"])
        self.assertNotIn("davfs2", u._without_fences(page))

    def test_a_quoted_english_message_is_not_english_prose(self):
        quoted = (
            "El navegador advertirá del fallo: «Failed to launch 'nc://...' "
            "because the scheme does not have a registered handler.»"
        )
        self.assertFalse(u.reads_english(quoted))
        self.assertTrue(u.reads_english("You can open the file in the sidebar and then share it with your team."))


class WovenUrlTest(unittest.TestCase):
    def test_upstream_urls_are_upstreams_to_keep_alive(self):
        page = (
            "# P\n\nVer <https://aps.example/propia> y <https://both.example/x>.\n\n"
            "````{upstream} user_manual/x.rst@3ad9158\nVer <https://up.example/a> y [b](https://up.example/b#ancla)"
            " y <https://both.example/x>.\n\n```bash\ncurl https://code.example/c\n```\n````\n"
        )
        self.assertEqual(u.woven_urls([page]), {"https://up.example/a", "https://up.example/b#ancla"})


class CodeByPositionTest(unittest.TestCase):
    """admin-manual-configuration-server-1: code detected by content misread two pages."""

    def test_an_ellipsis_paragraph_is_not_a_comment(self):
        rst = "... or a Memcached cluster, set::\n\n  'memcache.local' => 'x',\n\nDone.\n"
        self.assertEqual(u.rst_code_blocks(rst), ["'memcache.local' => 'x',"])

    def test_a_code_line_never_eats_a_prose_literal(self):
        rst = "Add ``[Install]`` to the unit::\n\n  [Install]\n  WantedBy=timers.target\n\nThen run ``freshclam``.\n\n.. code-block:: bash\n\n   freshclam\n"
        self.assertEqual(u.rst_inline_literals(rst), ["[Install]", "freshclam"])
        self.assertNotIn("WantedBy=timers.target", " ".join(u.rst_paragraphs(rst)))

    def test_any_docutils_adornment_marks_a_section(self):
        # developer calendar_provider: «!!!!» subsections; docutils takes any non-alphanumeric
        # printable ASCII character as an adornment
        rst = "Top\n===\n\nSub\n---\n\nHelper\n!!!!!!\n\nText.\n\nOther\n!!!!!\n\nDeep\n$$$$\n\nMore.\n"
        self.assertEqual([lv for lv, _, _ in u.rst_headings(rst)], [1, 2, 3, 3, 4])

    def test_a_backtick_adornment_is_not_a_literal(self):
        # developer basics/events underlines titles with backticks
        rst = "Naming scheme\n`````````````\n\nSuffix with ``Event``.\n\n```\nremote.php/comments\n```\n"
        # the Markdown fence (WebDAV/comments) stays the one literal docutils renders
        self.assertEqual(u.rst_inline_literals(rst), ["Event", "` remote.php/comments `"])
        self.assertEqual([t for _, t, _ in u.rst_headings(rst)], ["Naming scheme"])

    def test_a_literal_may_wrap_a_line(self):
        rst = "``man clamd.conf`` and ``man\nfreshclam.conf`` explain all the options. Refer to ``/etc/passwd``.\n"
        self.assertEqual(u.rst_inline_literals(rst), ["man clamd.conf", "man freshclam.conf", "/etc/passwd"])
        page = "`man clamd.conf` y `man\nfreshclam.conf` explican todas las opciones. Ver `/etc/passwd`.\n"
        self.assertEqual(u.myst_inline_literals(page), ["man clamd.conf", "man freshclam.conf", "/etc/passwd"])


class ContractV3Test(unittest.TestCase):
    """Blind spots the first omission audit found: dropped toctrees, dangling lead-ins, short sections."""

    TOC = (
        "Calls\n=====\n\n.. toctree::\n   :maxdepth: 1\n\n   call\n   Ver pantalla <call_screenshare>\n   *\n\n"
        ".. toctree::\n   :hidden:\n\n   secret\n"
    )

    def test_a_visible_toctree_is_a_list_of_doc_links(self):
        self.assertEqual(
            u.rst_toctree(self.TOC, "user_manual/talk/call_index"),
            ["user_manual/talk/call", "user_manual/talk/call_screenshare"],
        )
        self.assertIn(("doc", "user_manual/talk/call"), u.rst_xrefs(self.TOC, "user_manual/talk/call_index"))

    def test_a_bare_url_is_not_a_link(self):
        # no linkify on this site: a bare URL renders as plain text (audit, user-manual-desktop-1)
        self.assertEqual(
            u.bare_urls("Ver https://a.example/x y <https://b.example/y>, [c](https://c.example/z).\n\n"
                        "| Alpine | https://d.example/p |\n\n[Ref]: https://e.example/r\n\n`https://f.example/code`\n"),
            ["https://a.example/x", "https://d.example/p"],
        )

    def test_a_url_template_is_not_a_bare_url(self):
        # desktop commandline: «--httpproxy *http://[user@pass:]<server>:<port>*» is an argument shape
        self.assertEqual(u.bare_urls("- `--httpproxy` *http://[user@pass:]\\<server\\>:\\<port\\>*: proxy.\n"), [])

    def test_dangling_lead_in_and_short_section_warn(self):
        up = "Title\n=====\n\nIntro.\n\nPart\n----\n\n" + " ".join(["word"] * 60) + ".\n"
        page = "Introducción.\n\n### Parte\n\nEn Talk:\n\nPocas palabras aquí.\n"
        warns = fidelity.warnings(page, u.rst_section(up))
        self.assertTrue(any("ends in «:»" in w for w in warns), warns)
        self.assertTrue(any("words" in w for w in warns), warns)
        ok = "Introducción.\n\n### Parte\n\nPara instalar:\n\n```bash\nls\n```\n\n" + " ".join(["palabra"] * 70) + ".\n"
        self.assertEqual(fidelity.warnings(ok, u.rst_section(up)), [])


class UiLabelTest(unittest.TestCase):
    """Talk and desktop audits: upstream writes buttons as ``literals``, so the page kept English
    UI labels the Spanish interface never shows."""

    UI = {"Start call": {"Comenzar llamada"}, "Settings": {"Ajustes"}, "Updates": {"Actualizaciones"},
          "Start recording": {"Empezar a grabar"}}
    UP = "Title\n=====\n\nClick ``Start call``, then ``Settings -> Updates`` and ``occ``.\n"

    def check(self, content):
        blk = block(content, "user_manual/files/x.rst@3ad9158")
        return fidelity.check_block(blk, "usuario/archivos/x.md", self.UP, {}, CFG, ui=self.UI)[0]

    def test_a_ui_literal_may_become_its_spanish_label(self):
        ok = "Hacer clic en {guilabel}`Comenzar llamada`, luego en {guilabel}`Ajustes` → {guilabel}`Actualizaciones` y `occ`.\n"
        self.assertEqual(self.check(ok), [])
        bad = "Hacer clic en {guilabel}`Empezar`, luego en `Settings -> Updates` y `occ`.\n"
        self.assertTrue(any("inline literals" in f for f in self.check(bad)))
        # a label the interface does not back is no cut of the literal it replaces
        bad = ok.replace("`occ`", "{guilabel}`Borrar todo`")
        self.assertTrue(any("inline literals" in f for f in self.check(bad)), self.check(bad))

    def test_an_upstream_ui_role_may_become_its_spanish_label(self):
        # the block cuts ``occ``: its labels are upstream's, so nothing replaced it
        up = "Title\n=====\n\nOpen :menuselection:`Settings --> Updates`, then :guilabel:`Start call` and ``occ``.\n"
        page = "Abrir {guilabel}`Ajustes` → {guilabel}`Actualizaciones` y luego {guilabel}`Comenzar llamada`.\n"
        blk = block(page, "user_manual/files/x.rst@3ad9158")
        self.assertEqual(fidelity.check_block(blk, "usuario/archivos/x.md", up, {}, CFG, ui=self.UI)[0], [])

    def test_an_official_lead_in_may_end_in_a_period(self):
        # user-root audit: «Simplemente introduzca su código:» introduced a dropped screenshot
        up = "Title\n=====\n\nNow, just enter your code:\n"
        cat = {"Now, just enter your code:": "Simplemente introduzca su código:"}
        blk = block("Simplemente introduzca su código.\n", "user_manual/files/x.rst@3ad9158")
        self.assertEqual(fidelity.check_block(blk, "usuario/archivos/x.md", up, cat, CFG, ui={})[0], [])

    def test_a_quote_inside_fenced_code_is_code(self):
        # config-database-1: «mysql> SHOW VARIABLES LIKE "version";» read as a quoted UI string
        page = "Hacer clic en `Start call`, luego en `Settings -> Updates` y `occ`.\n\n```\nmysql> SHOW VARIABLES LIKE \"Settings\";\n```\n"
        self.assertFalse(any("UI string" in f for f in self.check(page)), self.check(page))

    def test_a_quoted_english_ui_string_with_spanish_is_wrong(self):
        page = "Hacer clic en `Start call`, luego en `Settings -> Updates` y `occ`. Marcar \"Start recording\".\n"
        self.assertTrue(any("Empezar a grabar" in f for f in self.check(page)))

class ConfigServer2Test(unittest.TestCase):
    """admin-manual-configuration-server-2: three gate defects its reviewer proved."""

    def test_a_quoted_literal_block_is_code(self):
        # RST: after «::», an unindented block whose lines start with the same punctuation is literal
        rst = "Check the port::\n\n# netstat -pant\n# ss -tlnp\n\nThen continue.\n"
        self.assertEqual(u.rst_code_blocks(rst), ["# netstat -pant\n# ss -tlnp"])
        self.assertNotIn("netstat", " ".join(u.rst_paragraphs(rst)))
        plain = "Not literal::\n\nPlain text follows.\n"
        self.assertEqual(u.rst_code_blocks(plain), [])

    def test_a_url_in_strong_emphasis_ends_before_the_stars(self):
        rst = "Served at **https://example.com/nextcloud**, behind a proxy.\n"
        self.assertEqual(u.rst_links(rst), {"https://example.com/nextcloud"})
        self.assertEqual(u.myst_links("Servido en **<https://example.com/nextcloud>**.\n"), {"https://example.com/nextcloud"})

    def test_a_path_component_keeps_its_name(self):
        # desktop-2: *$HOME/.config/Nextcloud/nextcloud.cfg* rendered a path that does not exist
        self.assertEqual(u.rename("Borrar $HOME/.config/Nextcloud/nextcloud.cfg y %APPDATA%\\Nextcloud\\x de Nextcloud.", CFG),
                         "Borrar $HOME/.config/Nextcloud/nextcloud.cfg y %APPDATA%\\Nextcloud\\x de APS Conecta Gestión.")


class FilesGroupwareAuditTest(unittest.TestCase):
    """Round-2 omission audit (files, groupware): blind spots of the warnings and the UI check."""

    SECTION = "Title\n=====\n\nText.\n"

    def leads(self, page):
        return [w for w in fidelity.warnings(page, u.rst_section(self.SECTION)) if "ends in «:»" in w]

    def test_a_list_step_ending_in_a_colon_before_its_sibling_warns(self):
        self.assertTrue(self.leads("1. Abrir el menú **Ir**:\n2. Elegir el servidor.\n"))
        self.assertEqual(self.leads("1. Ejecutar:\n\n   ```\n   ls\n   ```\n\n2. Fin.\n"), [])
        self.assertEqual(self.leads("1. Elegir:\n   - uno\n   - dos\n"), [])
        self.assertEqual(self.leads("Para instalar:\n\n```bash\nls\n```\n"), [])
        self.assertEqual(self.leads("1. Desinstalar con msiexec:\n\n```shell\nmsiexec /x\n```\n\n2. Fin.\n"), [])

    def test_a_lead_in_closing_an_admonition_warns(self):
        self.assertTrue(self.leads(":::{note}\nUse `dav://` en lugar de `davs://`:\n:::\n\nTexto.\n"))
        self.assertEqual(self.leads(":::{note}\nEjecutar:\n\n```\nls\n```\n:::\n"), [])

    def test_third_party_ui_strings_are_not_nextcloud_labels(self):
        up = "Title\n=====\n\nIn WinSCP, click \"Save\".\n"
        page = "En WinSCP, hacer clic en «Save».\n"
        ui = {"Save": {"Guardar"}}
        cfg = dict(CFG, ui_third_party=["user_manual/files/access_*"])
        third = block(page, "user_manual/files/access_webdav.rst@3ad9158")
        own = block(page, "user_manual/files/x.rst@3ad9158")
        self.assertEqual(fidelity.check_block(third, "usuario/archivos/access-webdav.md", up, {}, cfg, ui=ui)[0], [])
        self.assertTrue(any("Guardar" in f for f in fidelity.check_block(own, "usuario/archivos/x.md", up, {}, cfg, ui=ui)[0]))

    def test_a_literal_the_docs_official_msgstr_translates_may_become_its_label(self):
        # calendario: «+ New calendar» stayed English next to the official «+ Nuevo calendario»
        up = "Title\n=====\n\nClick ``+ New calendar``.\n\nThen use ``+ New calendar`` again.\n"
        cat = {"Click ``+ New calendar``.": "Haga clic en ``+ Nuevo calendario``."}
        page = "Haga clic en `+ Nuevo calendario`.\n\nLuego usar {guilabel}`+ Nuevo calendario` otra vez.\n"
        blk = block(page, "user_manual/files/x.rst@3ad9158")
        self.assertEqual(fidelity.check_block(blk, "usuario/archivos/x.md", up, cat, CFG, ui={})[0], [])


class LdapDocTest(unittest.TestCase):
    """admin-manual-configuration-user-1 (user_auth_ldap): two places the gate read RST unlike docutils."""

    def test_a_markdown_fence_in_rst_is_one_inline_literal(self):
        # docutils reads ```\nTLS_REQCERT ALLOW\n``` as the literal «` TLS_REQCERT ALLOW `»
        rst = "* Add this line:\n\n  ```\n  TLS_REQCERT ALLOW\n  ```\n\nNext ``occ``.\n"
        self.assertEqual(u.rst_inline_literals(rst), ["` TLS_REQCERT ALLOW `", "occ"])
        page = "- Añadir esta línea:\n\n  `` ` TLS_REQCERT ALLOW ` ``\n\nLuego `occ`.\n"
        self.assertEqual(u.myst_inline_literals(page), ["` TLS_REQCERT ALLOW `", "occ"])

    def test_an_embedded_url_split_across_lines_is_one_url(self):
        rst = "This is described `here <https://a.example/q/1/what-are\n-required/2#2>`_.\n"
        self.assertEqual(u.rst_links(rst), {"https://a.example/q/1/what-are-required/2#2"})
        two = "See `the long\nguide <https://a.example/x\n-y>`_ and `this <https://b.example/z>`_.\n"
        self.assertEqual(u.rst_links(two), {"https://a.example/x-y", "https://b.example/z"})


class MaintenanceDocTest(unittest.TestCase):
    """admin-manual-maintenance-1: two RST readings unlike docutils, one warning false positive."""

    def test_a_target_whose_url_is_on_the_next_line_is_not_a_label(self):
        rst = "Text.\n\n.. _install_target:\n\nHeading\n-------\n\n.. _nextcloud.com/install/:\n   https://nextcloud.com/install/\n"
        self.assertEqual([lab for lab, _ in u.rst_labels(rst)], ["install_target"])

    def test_a_url_may_hold_an_apostrophe(self):
        rst = "See `the FAQ <https://github.com/x/y/wiki/FAQ's>`_ or 'https://a.example/b'.\n"
        self.assertEqual(u.rst_links(rst), {"https://github.com/x/y/wiki/FAQ's", "https://a.example/b"})
        self.assertEqual(u.myst_links("Ver [las FAQ](https://github.com/x/y/wiki/FAQ's).\n"), {"https://github.com/x/y/wiki/FAQ's"})

    def test_a_lead_in_before_a_command_paragraph_introduced_it(self):
        sec = "Title\n=====\n\nText.\n"
        page = "Para actualizar, ejecutar:\n\n`sudo snap refresh nextcloud`\n"
        self.assertEqual([w for w in fidelity.warnings(page, u.rst_section(sec)) if "ends in «:»" in w], [])


    def test_a_lead_in_before_a_code_role_command_introduced_it(self):
        # admin installation/nginx: «Look for the line … like:» then :code:`listen = …` lines
        sec = "Title\n=====\n\nText.\n"
        page = "Buscar la línea que tenga un valor parecido a:\n\n{code}`listen = /var/run/php/php-fpm.sock`\no\n"
        self.assertEqual([w for w in fidelity.warnings(page, u.rst_section(sec)) if "ends in «:»" in w], [])


    def test_a_lead_in_before_subsections_upstream_also_introduces(self):
        # developer basics/events: «The following hooks are available:» then the Session section
        sec = "Title\n=====\n\nThe following hooks are available:\n\nSession\n-------\n\nText.\n"
        page = "Están disponibles los siguientes ganchos:\n\n#### Sesión\n\nTexto.\n"
        self.assertEqual([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w], [])

    def test_a_lead_in_whose_screenshot_was_dropped_still_warns(self):
        sec = "Title\n=====\n\nIt looks like this:\n\n.. image:: x.png\n\nNext\n----\n\nText.\n"
        page = "Se ve así:\n\n#### Siguiente\n\nTexto.\n"
        self.assertEqual(len([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w]), 1)


    def test_a_url_in_angle_brackets_inside_code_is_no_link(self):
        # developer client_apis/activity-api: the Link header value ``<https://…?since=364>; rel="next"``
        rst = 'Headers:\n\n- ``Link``: next page: ``<https://cloud.example.com/x?since=364>; rel="next"``\n\nSee <https://example.org/a>.\n'
        page = 'Cabeceras:\n\n- `Link`: página siguiente: `<https://cloud.example.com/x?since=364>; rel="next"`\n\nVer <https://example.org/a>.\n'
        self.assertEqual(u.myst_links(page), u.rst_links(rst) | {"https://example.org/a"})
        self.assertNotIn("https://cloud.example.com/x?since=364", u.myst_links(page))


    def test_a_colon_inside_a_paragraph_is_no_lead_in(self):
        # developer basics/controllers wraps «…two ways:» straight into the same paragraph
        sec = "Title\n=====\n\nThis can be done in two ways:\nAdd an attribute.\n"
        page = "Esto puede hacerse de dos maneras:\nSe puede agregar un atributo.\n"
        self.assertEqual([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w], [])


    def test_a_list_item_ending_in_a_literal_colon_is_no_lead_in(self):
        # admin user_password_policy: «- enforce special characters like ! or :»
        sec = "Title\n=====\n\n- enforce upper and lower case\n- enforce special characters like ! or :\n- check against breaches\n"
        page = "- obligar a usar mayúsculas y minúsculas\n- la obligación de usar caracteres especiales como ! o :\n- comprobar contraseñas filtradas\n"
        self.assertEqual([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w], [])

    def test_a_lead_in_before_a_double_backtick_span_introduced_it(self):
        # admin user_auth_ldap: upstream's Markdown fence renders as `` ` TLS_REQCERT ALLOW ` ``
        sec = "Title\n=====\n\nText.\n"
        page = "Añadir esta línea a */etc/ldap/ldap.conf*:\n\n`` ` TLS_REQCERT ALLOW ` ``\n"
        self.assertEqual([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w], [])


    def test_a_lead_in_before_prose_upstream_also_has(self):
        # admin reverse_proxy: «If your site is behind an nginx frontend (…):» then a prose paragraph
        sec = "Title\n=====\n\nIf behind a load balancer:\n\nBy default, it works.\n"
        page = "Si está detrás de un balanceador de carga:\n\nDe forma predeterminada, funciona.\n"
        self.assertEqual([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w], [])

    def test_a_lead_in_before_prose_where_upstream_had_a_screenshot_warns(self):
        sec = "Title\n=====\n\nIt looks like this:\n\n.. image:: x.png\n\nBy default, it works.\n"
        page = "Se ve así:\n\nDe forma predeterminada, funciona.\n"
        self.assertEqual(len([w for w in fidelity.warnings(page, sec) if "ends in «:»" in w]), 1)

    def test_a_decorated_ui_literal_may_become_its_label(self):
        # admin external_storage_gui: ``Folder name.`` (stray period), files: ``+ New`` (icon prefix)
        from collections import Counter
        ui = {"New": {"Nuevo"}, "Folder name": {"Nombre de la carpeta"}}
        swapped = fidelity._ui_swaps(Counter({"+ New": 1, "Folder name.": 1}),
                                     Counter({"Nuevo": 1, "Nombre de la carpeta": 1}), ui)
        self.assertEqual(swapped, Counter({"+ New": 1, "Folder name.": 1}))


class RenderTest(unittest.TestCase):
    """The block renders in source order: attribution, then its text, then its subsections."""

    def test_attribution_and_intro_precede_the_subsections(self):
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "myst_enable_extensions = ['colon_fence']\n",
                encoding="utf-8",
            )
            (src / "index.md").write_text(
                "# Página\n\n## Resumen\n\nResumen.\n\n"
                "````{upstream} user_manual/files/sharing.rst@3ad9158\n"
                "Texto inicial.\n\n### Sección\n\nTexto de la sección.\n````\n",
                encoding="utf-8",
            )
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "dummy", status=None, warning=None, freshenv=True)
            app.build()
            resumen = app.env.get_doctree("index").next_node(nodes.section).next_node(nodes.section)
            kinds = [
                "atribucion" if "atribucion" in c.get("classes", []) else c.tagname
                for c in resumen.children
                if c.tagname != "target"
            ]
            self.assertEqual(kinds, ["title", "paragraph", "atribucion", "paragraph", "section"])

    def test_a_bare_doc_link_takes_the_woven_page_title(self):
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp, fixture_org(SUITE_ORG):
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "exclude_patterns = ['_out', '_dt']\n",
                encoding="utf-8",
            )
            block = "````{{upstream}} user_manual/{d}.rst@3ad9158\nTexto.\n````\n"
            (src / "index.md").write_text(
                "# Inicio\n\n```{toctree}\nuno\nvarios\n```\n\n"
                "- {nc-doc}`user_manual/uno`\n- {nc-doc}`user_manual/b`\n- {nc-doc}`user_manual/nada`\n"
                "- {nc-doc}`Texto propio <user_manual/uno>`\n",
                encoding="utf-8",
            )
            (src / "uno.md").write_text("# Página uno\n\n## Resumen\n\n" + block.format(d="uno"), encoding="utf-8")
            (src / "varios.md").write_text(
                "# Varios\n\n## Resumen\n\n### Doc A\n\n" + block.format(d="a")
                + "\n### Doc B\n\n" + block.format(d="b"), encoding="utf-8")
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "html", status=None, warning=None, freshenv=True)
            app.build()
            html = (src / "_out" / "index.html").read_text(encoding="utf-8")
            links = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', html)
            text = {re.sub(r"<[^>]+>", "", t).strip() for h, t in links if "#upstream-" in h or "docs.nextcloud" in h}
            self.assertEqual(text, {"Página uno", "Doc B", "user_manual/nada", "Texto propio"})


class GlobToctreeTest(unittest.TestCase):
    def test_a_glob_toctree_lists_every_matching_doc_as_sphinx_does(self):
        # configuration_server/index: «:glob:» + «*» renders every document of the folder upstream
        rst = "Index\n=====\n\n.. toctree::\n   :glob:\n\n   security_setup_warnings\n   *\n   */index\n"
        docs = ["admin_manual/x/index", "admin_manual/x/a", "admin_manual/x/security_setup_warnings",
                "admin_manual/x/b", "admin_manual/x/sub/index", "admin_manual/x/sub/c", "admin_manual/y/z"]
        self.assertEqual(u.rst_toctree(rst, "admin_manual/x/index", docs), [
            "admin_manual/x/security_setup_warnings", "admin_manual/x/a", "admin_manual/x/b",
            "admin_manual/x/sub/index"])
        no_glob = rst.replace("   :glob:\n", "")
        self.assertEqual(u.rst_toctree(no_glob, "admin_manual/x/index", docs), ["admin_manual/x/security_setup_warnings"])


class RoleLineTest(unittest.TestCase):
    def test_a_line_opened_by_a_role_continues_its_paragraph(self):
        # primary_storage, amazons3: the wrapped line «:code:`https://hostname.domain/bucket` instead.»
        rst = ("Setting :code:`use_path_style` to true makes requests like\n"
               ":code:`https://hostname.domain/bucket` instead.\n\n"
               ".. figure:: a.png\n   :alt: A screenshot\n\nText.\n")
        self.assertEqual(u.rst_links(rst), {"https://hostname.domain/bucket"})
        self.assertEqual(u.rst_paragraphs(rst), [
            "Setting :code:`use_path_style` to true makes requests like :code:`https://hostname.domain/bucket` instead.",
            "Text."])


class DocJoinTest(unittest.TestCase):
    def test_dotdot_stops_at_the_manual_root_as_sphinx_does(self):
        # admin-manual-1: each manual is its own Sphinx project; docname_join('occ_database',
        # '../groupware/calendar') is 'groupware/calendar' there, i.e. admin_manual/groupware/calendar
        self.assertEqual(u.absolute_doc("admin_manual/occ_database", "../groupware/calendar"),
                         "admin_manual/groupware/calendar")
        self.assertEqual(u.absolute_doc("admin_manual/x/y", "../z"), "admin_manual/z")
        self.assertEqual(u.absolute_doc("admin_manual/x/y", "/a/b"), "admin_manual/a/b")


class W6GateTest(unittest.TestCase):
    """admin-manual-desktop-1 and -release-notes-1: three readings unlike docutils/Sphinx."""

    def test_a_short_overline_is_not_a_title(self):
        # docutils: an overline shorter than 4 characters and than the text is text (short_overline)
        rst = "Title\n=====\n\nPart\n----\n\nRun:\n\n```\nnextcloud --logdir /tmp/logs\n```\n\nDone.\n"
        self.assertEqual([t for _, t, _ in u.rst_headings(rst)], ["Title", "Part"])

    def test_a_toctree_entry_may_carry_its_suffix(self):
        rst = "Notes\n=====\n\n.. toctree::\n\n   upgrade_to_33.rst\n   upgrade_to_32\n"
        self.assertEqual(u.rst_toctree(rst, "admin_manual/release_notes/index"),
                         ["admin_manual/release_notes/upgrade_to_33", "admin_manual/release_notes/upgrade_to_32"])

    def test_code_is_not_english_prose(self):
        # issues-1: a line block holding one SQL literal read as untranslated prose
        sql = "`DELETE FROM oc_cards_properties WHERE name = 'CLOUD' AND addressbookid = (select id from oc_addressbooks where principaluri = 'principals/system/system')`"
        self.assertFalse(u.reads_english(sql))
        self.assertTrue(u.reads_english("Click the {guilabel}`Save` button and then go to the settings of the app."))
        # an all-caps keyword (an SMTP header) is not English prose
        self.assertFalse(u.reads_english("Dirección FROM que sustituye a las direcciones FROM integradas `a@b.c` y `d@e.f`."))

    def test_a_bare_doc_link_list_is_not_english(self):
        page = "- {nc-doc}`admin_manual/release_notes/upgrade_to_33`\n- {nc-doc}`admin_manual/release_notes/upgrade_to_32`\n"
        self.assertFalse(u.reads_english(u.plain(page)))


class W7GateTest(unittest.TestCase):
    """admin-manual-exapps-management-1 and -office-1."""

    def test_a_diagram_is_dropped_content_not_prose(self):
        rst = ("Intro.\n\n.. mermaid::\n\n   graph LR\n   classDef d background: url(https://raw.example/x.png)\n\n"
               "Text https://a.example/y here.\n")
        self.assertEqual(u.rst_links(rst), {"https://a.example/y"})
        self.assertEqual(u.rst_code_blocks(rst), [])

    def test_a_url_in_angle_brackets_is_read_whole(self):
        rst = "It has `fixed parameters <https://g.example/a.php#L52-L74)>`_:\n"
        self.assertEqual(u.rst_links(rst), {"https://g.example/a.php#L52-L74)"})
        page = "Tiene [parámetros fijos][A]:\n\n[A]: <https://g.example/a.php#L52-L74)>\n"
        self.assertEqual(u.myst_links(page), {"https://g.example/a.php#L52-L74)"})


class W8GateTest(unittest.TestCase):
    """admin-manual-installation-1 and -2."""

    def test_a_literal_block_ends_where_docutils_ends_it(self):
        # example_openbsd: the first line is indented 4, the closing brace 2; docutils keeps both
        rst = "Add a virtual host::\n\n    server \"domain.tld\" {\n        listen on *\n  }\n\nThen restart.\n"
        self.assertEqual(u.rst_code_blocks(rst), ['  server "domain.tld" {\n      listen on *\n}'])
        nested = "#. Edit it::\n\n      a = 1\n\n   More text.\n"
        self.assertEqual(u.rst_code_blocks(nested), ["a = 1"])

    def test_a_directive_may_space_its_colons(self):
        # developer debugging: «.. code-block :: sql» is a code block for docutils
        rst = "Log queries.\n\n.. code-block :: sql\n\n  SET GLOBAL general_log = 'ON';\n\nDone.\n"
        self.assertEqual(u.rst_code_blocks(rst), ["SET GLOBAL general_log = 'ON';"])

    def test_a_url_keeps_balanced_parentheses(self):
        url = "https://github.com/x/wiki/Managing-HTTP-encryption-(HTTPS)"
        rst = f"See `Managing <{url}>`_ (and https://a.example/b).\n"
        self.assertEqual(u.rst_links(rst), {url, "https://a.example/b"})
        self.assertEqual(u.myst_links(f"Ver [Gestionar]({url}) (y https://a.example/b).\n"), {url, "https://a.example/b"})


class Round4WarnTest(unittest.TestCase):
    """Round-4 audit: lead-in warnings that taught reviewers to ignore the check."""

    def leads(self, page):
        return [w for w in fidelity.warnings(page, u.rst_section("Title\n=====\n\nText.\n")) if "ends in «:»" in w]

    def test_a_list_of_code_spans_or_a_bold_label_is_introduced(self):
        self.assertEqual(self.leads("Claves disponibles:\n\n`displaynameScope`, `emailScope`, `phoneScope`.\n"), [])
        self.assertEqual(self.leads("La forma más sencilla es la línea de comandos:\n\n**MySQL**:\n\nTexto.\n"), [])
        self.assertTrue(self.leads("Los campos son:\n\nTexto sin nada más.\n"))


class GridTableCodeTest(unittest.TestCase):
    def test_code_inside_a_grid_table_cell_is_code(self):
        # developer WebDAV/basic: <d:supportedlock /> holds two code-blocks inside a table cell
        rst = ("Run::\n\n  ls\n\n"
               "+------------+---------------------------+\n"
               "| Name       | Value                     |\n"
               "+============+===========================+\n"
               "| lock       | .. code-block:: XML       |\n"
               "|            |                           |\n"
               "|            |   <d:lockentry>           |\n"
               "|            |   </d:lockentry>          |\n"
               "+------------+---------------------------+\n"
               "| plain      | ``value``                 |\n"
               "+------------+---------------------------+\n\n"
               "Then::\n\n  pwd\n")
        self.assertEqual(u.rst_code_blocks(rst), ["ls", "<d:lockentry>\n</d:lockentry>", "pwd"])


class BareRefTitleTest(unittest.TestCase):
    """configuration_server audit: a bare :ref: showed its raw label, so translators invented text."""

    def test_a_bare_ref_link_takes_its_sections_title(self):
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp, fixture_org(SUITE_ORG):
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "exclude_patterns = ['_out', '_dt']\n",
                encoding="utf-8",
            )
            (src / "index.md").write_text(
                "# Inicio\n\n```{toctree}\nuno\n```\n\n"
                "- {nc-ref}`use_https_label`\n- {nc-ref}`Texto propio <use_https_label>`\n",
                encoding="utf-8",
            )
            (src / "uno.md").write_text(
                "# Uno\n\n## Resumen\n\n````{upstream} admin_manual/x.rst@3ad9158\nTexto.\n\n"
                "(nc-use_https_label)=\n#### Usar HTTPS en Nextcloud\n\nMás texto.\n````\n", encoding="utf-8")
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "html", status=None, warning=None, freshenv=True)
            app.build()
            html = (src / "_out" / "index.html").read_text(encoding="utf-8")
            links = re.findall(r'<a class="reference external" href="([^"]+)"[^>]*>(.*?)</a>', html)
            # the std domain records the title before the rename: the link text is renamed here
            self.assertEqual([re.sub(r"<[^>]+>", "", t).strip() for _, t in links],
                             ["Usar HTTPS en APS Conecta Gestión", "Texto propio"])


class LabelScopeTest(unittest.TestCase):
    """Each upstream manual is its own Sphinx project: `critical-changes` is an admin and a
    developer label, so a developer ref must land in the developer manual (W-run 12)."""

    def cfg(self, prefix):
        import copy
        c = copy.deepcopy(CFG)
        c["source"]["label_prefix"] = prefix
        return c

    def test_a_manual_prefix_names_its_labels(self):
        self.assertEqual(u.label_prefix("developer_manual/basics/events", self.cfg({"developer_manual": "dev-"})), "dev-")
        self.assertEqual(u.label_prefix("admin_manual/release_notes/index", self.cfg({"developer_manual": "dev-"})), "")

    def test_fidelity_wants_the_prefixed_label(self):
        cfg = self.cfg({"user_manual": "u-"})
        source = "Title\n=====\n\nIntro.\n\n.. _sec-a:\n\nSection A\n---------\n\nText.\n"
        page = "Introducción.\n\n({label})=\n#### Sección A\n\nTexto.\n"
        found, _ = fidelity.check_block(block(page.format(label="nc-sec-a")), "usuario/interfaz-web.md", source, {}, cfg)
        self.assertTrue(any("labels" in f for f in found), found)
        found, _ = fidelity.check_block(block(page.format(label="nc-u-sec-a")), "usuario/interfaz-web.md", source, {}, cfg)
        self.assertFalse(any("labels" in f for f in found), found)

    def test_a_label_two_manuals_share_under_one_prefix_is_a_problem(self):
        texts = {"admin_manual/release_notes/index": ".. _critical-changes:\n\nX\n=\n",
                 "developer_manual/release_notes/critical_changes": ".. _critical-changes:\n\nY\n=\n"}
        self.assertEqual(len(u.label_collisions(texts, self.cfg({}))), 1)
        self.assertEqual(u.label_collisions(texts, self.cfg({"developer_manual": "dev-"})), [])

    def test_a_ref_resolves_inside_its_blocks_manual(self):
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp, fixture_org(SUITE_ORG):
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "exclude_patterns = ['_out', '_dt']\n",
                encoding="utf-8",
            )
            (src / "index.md").write_text("# Inicio\n\n```{toctree}\nadmin\ndev\n```\n", encoding="utf-8")
            (src / "admin.md").write_text(
                "# Admin\n\n````{upstream} admin_manual/release_notes/index.rst@3ad9158\n"
                "(nc-critical-changes)=\n## Cambios críticos\n\nVer {nc-ref}`critical-changes`.\n````\n", encoding="utf-8")
            (src / "dev.md").write_text(
                "# Dev\n\n````{upstream} developer_manual/release_notes/critical_changes.rst@3ad9158\n"
                "(nc-dev-critical-changes)=\n## Cambios críticos de la API\n\nVer {nc-ref}`critical-changes`.\n````\n", encoding="utf-8")
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "html", status=None, warning=None, freshenv=True)
            app.build()
            for page, want in [("admin", "#nc-critical-changes"), ("dev", "#nc-dev-critical-changes")]:
                html = (src / "_out" / f"{page}.html").read_text(encoding="utf-8")
                self.assertIn(f'href="{want}"', html)


class DifiereLinkTest(unittest.TestCase):
    def test_the_difiere_notice_links_to_the_aps_section(self):
        # admin collectives: the notice said «Ver la página de APS Conecta Gestión» and linked to its own page
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp, fixture_org(SUITE_ORG):
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "exclude_patterns = ['_out', '_dt']\n",
                encoding="utf-8",
            )
            (src / "index.md").write_text("# Inicio\n\n```{toctree}\nuno\ndos\n```\n", encoding="utf-8")
            block = "````{{upstream}} admin_manual/{d}.rst@3ad9158\n:difiere: {t}\nTexto.\n````\n"
            (src / "uno.md").write_text("# Uno\n\n## Resumen\n\n" + block.format(d="uno", t="uno")
                                        + "\n## En APS Conecta Gestión\n\nLa suite no lo instala.\n", encoding="utf-8")
            (src / "dos.md").write_text("# Dos\n\n## Resumen\n\n" + block.format(d="dos", t="index"), encoding="utf-8")
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "html", status=None, warning=None, freshenv=True)
            app.build()
            uno = (src / "_out" / "uno.html").read_text(encoding="utf-8")
            self.assertRegex(uno, r'<a [^>]*href="#en-aps-conecta-gestion"[^>]*>Ver «En APS Conecta Gestión»</a>')
            dos = (src / "_out" / "dos.html").read_text(encoding="utf-8")
            self.assertRegex(dos, r'<a [^>]*href="index.html"[^>]*>Ver la página de APS Conecta Gestión</a>')


class W9GateTest(unittest.TestCase):
    """admin-manual-ai-2: a malformed upstream role, vendor sub-hosts, anonymous labels."""

    def test_a_backtick_inside_a_role_does_not_close_it(self):
        rst = "See :ref:`other apps making use of the core `Text-To-Speech Task type<t2s-consumer-apps>`.\n"
        self.assertEqual(u.rst_xrefs(rst, "admin_manual/ai/x"), [("ref", "t2s-consumer-apps")])
        self.assertEqual(u.rst_xrefs("A :doc:`plain` and :ref:`Text <lab>`.\n", "admin_manual/x"),
                         [("doc", "admin_manual/plain"), ("ref", "lab")])

    def test_a_vendor_host_covers_its_subdomains(self):
        cfg = dict(CFG, rename=dict(CFG["rename"], keep_hosts=["nextcloud.com", "github.com/nextcloud"]))
        self.assertTrue(u.vendor_link("https://apps.nextcloud.com/apps/assistant", cfg))
        self.assertTrue(u.vendor_link("https://docs.nextcloud.com/server/34/x.html", cfg))
        self.assertFalse(u.vendor_link("https://notnextcloud.com/", cfg))
        self.assertFalse(u.vendor_link("https://github.com/nextcloudfoo/x", cfg))

    def test_vendor_product_names_keep_their_name(self):
        cfg = u.config()
        self.assertEqual(u.rename("Nextcloud-AIO y Nextcloud Mail en Nextcloud.", cfg),
                         "Nextcloud-AIO y Nextcloud Mail en APS Conecta Gestión.")

    def test_a_ref_to_a_label_before_a_paragraph_stays_on_the_site(self):
        import tempfile
        from sphinx.application import Sphinx

        with tempfile.TemporaryDirectory() as tmp, fixture_org(SUITE_ORG):
            src = Path(tmp)
            (src / "conf.py").write_text(
                "import sys\n"
                f"sys.path.insert(0, {str(TOOLS.parent / '_ext')!r})\n"
                "extensions = ['myst_parser', 'upstream']\n"
                "exclude_patterns = ['_out', '_dt']\n",
                encoding="utf-8",
            )
            (src / "index.md").write_text("# Inicio\n\n```{toctree}\nuno\n```\n\nVer {nc-ref}`las apps <t2s-consumer-apps>`.\n",
                                          encoding="utf-8")
            (src / "uno.md").write_text("# Uno\n\n## Resumen\n\n````{upstream} admin_manual/x.rst@3ad9158\nTexto.\n\n"
                                        "(nc-t2s-consumer-apps)=\nApps que usan la tarea.\n````\n", encoding="utf-8")
            app = Sphinx(str(src), str(src), str(src / "_out"), str(src / "_dt"),
                         "html", status=None, warning=None, freshenv=True)
            app.build()
            html = (src / "_out" / "index.html").read_text(encoding="utf-8")
            self.assertRegex(html, r'href="uno.html#nc-t2s-consumer-apps"[^>]*>las apps<')


class IncludeTest(unittest.TestCase):
    """Upstream renders an included file in place: the gate reads what renders (basics/events
    includes 164 OCP events; installation/nginx literalincludes both nginx configs)."""

    FILES = {
        "developer_manual/basics/_events.rst": "``OCP\\A\\Ev``\n**************\n\nFired when ``a`` happens.\n",
        "admin_manual/installation/root.conf.sample": "server {\n    listen 80;\n}\n",
    }

    def test_an_include_renders_in_place(self):
        rst = "Events\n======\n\nAvailable\n---------\n\n.. include:: _events.rst\n\nAfter.\n"
        out = u.expand_includes(rst, "developer_manual/basics/events", self.FILES.__getitem__)
        self.assertEqual([(lv, t) for lv, t, _ in u.rst_headings(out)],
                         [(1, "Events"), (2, "Available"), (3, "``OCP\\A\\Ev``")])
        self.assertEqual(u.rst_inline_literals(out), ["OCP\\A\\Ev", "a"])
        self.assertIn("Fired when ``a`` happens.", u.rst_paragraphs(out))

    def test_a_literalinclude_is_a_code_block(self):
        rst = "Root\n----\n\nUse this:\n\n.. literalinclude:: root.conf.sample\n   :language: nginx\n\nTips.\n"
        out = u.expand_includes(rst, "admin_manual/installation/nginx", self.FILES.__getitem__)
        self.assertEqual(u.rst_code_blocks(out), ["server {\n    listen 80;\n}"])
        self.assertIn("Tips.", u.rst_paragraphs(out))

    def test_an_option_that_changes_the_output_is_refused(self):
        rst = ".. literalinclude:: root.conf.sample\n   :lines: 1-2\n"
        with self.assertRaises(LookupError):
            u.expand_includes(rst, "admin_manual/installation/nginx", self.FILES.__getitem__)


class TitleLabelTest(unittest.TestCase):
    """A label above upstream's doc title (`.. _occ:` on line 1) names the whole doc; other docs'
    {nc-ref} land on it. The section the gate compares starts below the title, so 34 woven pages
    had dropped theirs and those refs left the site."""

    SRC = ".. _email-config:\n\n=====\nEmail\n=====\n\nIntro.\n\n.. _smtp:\n\nSMTP\n----\n\nText.\n"

    def test_title_labels_are_the_ones_above_the_first_title(self):
        self.assertEqual(u.title_labels(self.SRC), ["email-config"])

    def test_the_page_must_carry_its_title_label(self):
        blk = {"doc": "admin_manual/configuration_server/email_configuration", "anchor": ""}
        page = "---\ntipo: guia\n---\n\n# Correo\n\n````{upstream} x\n(nc-smtp)=\n### SMTP\n````\n"
        self.assertEqual(len(fidelity.title_label_problems(page, blk, self.SRC, CFG)), 1)
        fixed = page.replace("# Correo", "(nc-email-config)=\n# Correo")
        self.assertEqual(fidelity.title_label_problems(fixed, blk, self.SRC, CFG), [])
        # a block woven from an anchor is a section, not the doc: its title labels are not owed here
        self.assertEqual(fidelity.title_label_problems(page, dict(blk, anchor="smtp"), self.SRC, CFG), [])


class LinkTargetTest(unittest.TestCase):
    def test_a_url_stops_at_a_brace(self):
        # developer WebDAV/comments: docutils links {http://owncloud.org/ns}readMarker's namespace only
        self.assertEqual(u.rst_links("Use {http://owncloud.org/ns}readMarker here.\n"), {"http://owncloud.org/ns"})
        self.assertEqual(u.myst_links("Usar {http://owncloud.org/ns}readMarker aquí.\n"), {"http://owncloud.org/ns"})

    def test_a_relative_link_resolves_to_the_upstream_site(self):
        # developer client_apis/OCS/index: `here <../../_static/openapi.html>`_ points into upstream's
        # built site; the page links that address, and the gate must expect it
        import copy
        with fixture_org({"compose.yaml": "image: nextcloud:34\n"}):
            cfg = copy.deepcopy(CFG)
            cfg["source"]["version_from"] = {"file": "compose.yaml", "pattern": r"image:\s*nextcloud:(\d+)"}
            cfg["source"]["external"]["developer_manual"] = "https://docs.example/{major}/d/{path}.html"
            got = u.rst_links("Read it `here <../../_static/openapi.html>`_.\n",
                              "developer_manual/client_apis/OCS/index", cfg)
        self.assertEqual(got, {"https://docs.example/34/d/_static/openapi.html"})


class SuiteVersionTest(unittest.TestCase):
    def test_the_branch_follows_the_suites_image_not_the_image_it_builds_on(self):
        with fixture_org({"gestion-aio/Containers/nextcloud/Dockerfile": "ENV NEXTCLOUD_VERSION=34.0.5\n",
                          SUITE_DOCKERFILE: "ENV NEXTCLOUD_VERSION=35.0.1\n"}):
            self.assertEqual(u.branch(), "stable35")


class ToctreeUrlTest(unittest.TestCase):
    """developer-manual-app-publishing-maintenance-1: «Publishing App on the App Store <https://…>»."""

    def test_a_visible_toctree_url_entry_is_an_upstream_link(self):
        rst = ".. toctree::\n   :maxdepth: 2\n\n   code_signing\n   Store <https://store.example/dev.html>\n"
        self.assertEqual(u.rst_links(rst), {"https://store.example/dev.html"})
        self.assertEqual(u.rst_toctree(rst, "developer_manual/x/index"), ["developer_manual/x/code_signing"])

    def test_a_hidden_toctree_url_entry_shows_nothing(self):
        self.assertEqual(u.rst_links(".. toctree::\n   :hidden:\n\n   Store <https://store.example/dev.html>\n"), set())


class RstCommentTest(unittest.TestCase):
    """digging-deeper-4 publicpage: «.. code-block: php» (one colon) is a comment; docutils renders
    nothing for it or its indented body, so neither is upstream prose."""

    def test_a_comment_and_its_indented_body_are_not_prose(self):
        rst = ("Intro.\n\n.. code-block: php\n\n    <?php\n    class Shown {}\n\n"
               ".. note:  The log level is\n   ``2``. Read https://a.example/x\n\nMore.\n")
        self.assertEqual(u.rst_paragraphs(rst), ["Intro.", "More."])
        self.assertEqual(u.rst_links(rst), set())

    def test_a_myst_comment_is_not_prose_either(self):
        # general_troubleshooting: the page keeps «.. note:  … ``2``» as «% note: … `2`»
        page = "% note: el nivel es `2`. Ver https://a.example/x\n\nTexto con `x`.\n"
        self.assertEqual(u.myst_inline_literals(page), ["x"])
        self.assertEqual(u.myst_links(page), set())
        self.assertEqual(u.myst_paragraphs(page), ["Texto con `x`."])

    def test_directives_targets_and_an_empty_comment_are_not_comments(self):
        rst = (".. _label:\n\nIntro.\n\n.. note::\n\n   Shown note.\n\n..\n\n   Quoted text.\n")
        self.assertEqual(u.rst_paragraphs(rst), ["Intro.", "Shown note.", "Quoted text."])


class ServerUiStringsTest(unittest.TestCase):
    """S5 (5): labels of the apps the server bundles (user_ldap, settings, twofactor_*…) come from
    nextcloud/server stable<major> l10n, not only from the suite's own app tarballs."""

    def test_server_bundled_app_and_core_labels_are_ui_strings(self):
        import json, os, tempfile
        from unittest import mock

        with tempfile.TemporaryDirectory() as d:
            for rel, data in (("apps/user_ldap/l10n/es.json", {"Test Configuration": "Probar configuración"}),
                              ("core/l10n/es.json", {"Log in": "Iniciar sesión"})):
                f = Path(d) / rel
                f.parent.mkdir(parents=True)
                f.write_text(json.dumps({"translations": data}), encoding="utf-8")
            with mock.patch.dict(os.environ, {"SERVER_DIR": d, "APS_ORG_ROOT": "/nonexistent"}), \
                    mock.patch.object(u, "_UI", None):
                ui = u.ui_strings()
        self.assertEqual(ui["Test Configuration"], {"Probar configuración"})
        self.assertEqual(ui["Log in"], {"Iniciar sesión"})


class StoreUiStringsTest(unittest.TestCase):
    """The suite's store apps (spreed, calendar…) are not APS repositories: their Spanish UI
    strings come from their own upstream l10n, fetched next to the server's. Only
    upstream-fidelity reads them."""

    def test_the_manifest_store_apps_resolve_to_upstream_repos(self):
        # componentes.yml `kind: app` without a `fork:` field is the app-store set: each row
        # carries the upstream repo its l10n comes from (a fork ships its own Spanish)
        apps = dict(u.store_apps())
        self.assertEqual(apps["groupfolders"], "https://github.com/nextcloud/groupfolders")
        self.assertEqual(apps["spreed"], "https://github.com/nextcloud/spreed")
        # The custom menu and Euro-Office's connector left the store set for the manifest's forks
        # (APS-Conecta/gestion-aio#199, APS-Conecta/gestion-aio#286): their Spanish ships from the
        # organization's checkout, as every own or fork app's does.
        self.assertNotIn("side_menu", apps)
        self.assertNotIn("eurooffice", apps)

    def test_a_malformed_l10n_file_degrades_to_a_note_not_a_crash(self):
        """A roster repo can push a broken l10n/es.json; the site's vocabulary degrades
        (that repo contributes nothing) instead of failing the whole build."""
        import os, tempfile
        from unittest import mock

        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "groupfolders" / "l10n" / "es.json"
            f.parent.mkdir(parents=True)
            f.write_text('{"translations": {"Shared items": "Elementos compartidos"},}', encoding="utf-8")
            with mock.patch.dict(os.environ, {"APPS_DIR": d, "APS_ORG_ROOT": "/nonexistent"}), \
                    mock.patch.object(u, "_UI", None), \
                    mock.patch("sys.stderr") as err:
                ui = u.ui_strings()
        self.assertNotIn("Shared items", ui)
        self.assertTrue(err.write.called)   # the omission is reported, never silent

    def test_a_store_app_l10n_file_is_a_ui_string_source(self):
        import json, os, tempfile
        from unittest import mock

        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "groupfolders" / "l10n" / "es.json"
            f.parent.mkdir(parents=True)
            f.write_text(json.dumps({"translations": {"Shared items": "Elementos compartidos"}}),
                         encoding="utf-8")
            with mock.patch.dict(os.environ, {"APPS_DIR": d, "APS_ORG_ROOT": "/nonexistent"}), \
                    mock.patch.object(u, "_UI", None):
                ui = u.ui_strings()
        self.assertEqual(ui["Shared items"], {"Elementos compartidos"})


class EnglishWordTest(unittest.TestCase):
    """S5 (4): one English word left in Spanish prose is a leftover; the 15 % ratio missed it."""

    def test_one_leftover_word_reads_as_english(self):
        self.assertTrue(u.reads_english("Para activar el botón, ir a la página de ajustes and hacer clic en guardar el archivo."))

    def test_command_line_flags_are_not_words(self):
        self.assertFalse(u.reads_english("- docker exec -it ONLYOFFICEDOCKER /bin/bash y luego apt-get install vim -y para editar."))

    def test_names_titles_and_italics_are_not_leftovers(self):
        for ok in ("Instalar el repositorio Extra Packages for Enterprise Linux (EPEL) y después ClamAV.",
                   "Ver [PHP Session Locking and How to Prevent It](https://a.example/x) para más detalles.",
                   "- *Bruteforce attempt from* [...] en el registro.",
                   "El AWS SDK for PHP se actualizó."):
            self.assertFalse(u.reads_english(ok), ok)


class CatalogTest(unittest.TestCase):
    def test_reads_multiline_msgid_and_msgstr(self):
        import tempfile

        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "user_manual/locale/es/LC_MESSAGES"
            p.mkdir(parents=True)
            (p / "webinterface.pot").write_text(
                'msgid ""\nmsgstr ""\n"Language: es\\n"\n\n#: ../../webinterface.rst:3\n'
                'msgid ""\n"You can access your Nextcloud files "\n"with it."\n'
                'msgstr ""\n"Puede acceder "\n"con ella."\n',
                encoding="utf-8",
            )
            self.assertEqual(
                u.catalog(Path(d), "user_manual/webinterface", CFG),
                {
                    "You can access your Nextcloud files with it.": "Puede acceder con ella."
                },
            )



class SiblingTitleTest(unittest.TestCase):
    """Upstream reuses a title for sibling docs («Database configuration» ×2) or opens a doc with a
    generic one («Introduction»); woven verbatim, the menu shows two identical entries."""

    def test_two_pages_in_one_folder_with_one_title_are_reported(self):
        titles = {"a/x.md": "Introducción", "a/y.md": "Introducción", "a/z.md": "Navegación"}
        self.assertEqual(
            fidelity.sibling_title_problems(titles),
            ["a/: «Introducción» titles 2 pages (a/x.md, a/y.md); the menu cannot tell them apart"],
        )

    def test_the_same_title_in_different_folders_is_fine(self):
        titles = {"administracion/seguridad.md": "Seguridad", "desarrollo/seguridad.md": "Seguridad"}
        self.assertEqual(fidelity.sibling_title_problems(titles), [])

    def test_a_folder_index_is_listed_beside_its_parent_folder_pages(self):
        titles = {"a/gui.md": "Almacenamiento externo", "a/ext/index.md": "Almacenamiento externo"}
        self.assertEqual(
            fidelity.sibling_title_problems(titles),
            ["a/: «Almacenamiento externo» titles 2 pages (a/ext/index.md, a/gui.md); the menu cannot tell them apart"],
        )

    def test_page_title_is_the_first_h1(self):
        text = "---\ntipo: referencia\n---\n(nc-label)=\n# Navegación\n\n## Resumen\n# not a title\n"
        self.assertEqual(fidelity.page_title(text), "Navegación")


if __name__ == "__main__":
    unittest.main()
