# Documentación APS-Conecta — configuración de Sphinx.
#
# The brand is transplanted, never redrawn: the palette and the fonts come from the suite's brand token file
# (APS-Conecta/gestion-aio aps/brand/tokens.css), and this file and _static/css/aps-brand.css only name its roles as
# var(--aps-…). The token file, the fonts, the logos and the favicon are never committed: `make brand` fetches them
# into _generated/brand/ (ignored).
#
# html_baseurl está ausente A PROPÓSITO: emitiría etiquetas
# <link rel="canonical" href="https://…"> con host externo, que la regla de
# aislamiento del sitio (sin terceros) prohíbe. Las URLs relativas de los
# activos ya cubren el subdirectorio de GitHub Pages.

project = 'Documentación APS-Conecta'
language = 'es'

import os as _os
import sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), '_ext'))

# upstream: los bloques tejidos de la documentación oficial de Nextcloud y sus referencias;
# rebrand: el nombre del producto en todo el sitio (iniciativa scribe; regla en upstream.yml).
extensions = ['myst_parser', 'upstream', 'rebrand', 'pagefind_meta']

# colon_fence: dentro de un bloque {upstream}, las directivas (avisos, tablas) usan «:::» y las
# vallas de acentos graves quedan solo para código (tools/weave-contract.md).
myst_enable_extensions = ['colon_fence']

# Furo (iniciativa scribe, Q22): diseño pensado primero para pantallas angostas, índice
# «En esta página» a la derecha y tipografía legible en capítulos largos. La marca entra por
# las variables CSS del tema; solo modo claro (las variables oscuras repiten las claras y
# _templates/base.html fija data-theme="light"); sin solicitudes a terceros.
html_theme = 'furo'

# La segunda entrada existe solo tras `make brand`; sin ella, sphinx-build -W
# falla en la ruta estática ausente — obtener la marca antes de compilar es
# estructural, no advisory.
html_static_path = ['_static', '_generated/brand']
html_css_files = ['brand/tokens.css', 'css/aps-brand.css']
html_logo = '_generated/brand/img/logo/logo-header.svg'
html_favicon = '_generated/brand/img/favicon.svg'
html_title = 'Documentación APS Conecta'
html_show_sphinx = False
html_show_copyright = False
# Textos de la interfaz de Furo en español: locales/es/LC_MESSAGES/sphinx.po.
locale_dirs = ['locales']

_APS = {
    # The roles of the brand token file (desarrollo/marca), which html_css_files loads first.
    'color-brand-primary': 'var(--aps-violet-dark)',
    'color-brand-content': 'var(--aps-warning-text)',  # links
    'color-brand-visited': 'var(--aps-violet)',
    'color-sidebar-background': 'var(--aps-violet-dark)',
    'color-sidebar-background-border': 'var(--aps-violet-dark)',
    'color-sidebar-brand-text': 'var(--aps-paper)',
    'color-sidebar-caption-text': 'var(--aps-paper)',
    'color-sidebar-link-text': 'var(--aps-paper)',
    'color-sidebar-link-text--top-level': 'var(--aps-paper)',
    'color-sidebar-item-background--current': 'var(--aps-warning)',
    'color-sidebar-item-background--hover': 'color-mix(in srgb, var(--aps-paper) 26%, transparent)',
    'color-sidebar-item-expander-background--hover': 'color-mix(in srgb, var(--aps-paper) 26%, transparent)',
    'color-sidebar-search-background': 'var(--aps-paper)',
    'color-sidebar-search-text': 'var(--aps-ink)',
    'color-foreground-primary': 'var(--aps-ink)',
    'color-foreground-secondary': 'var(--aps-muted)',
    'color-background-primary': 'var(--aps-paper)',
    'color-background-secondary': 'var(--aps-violet-wash)',
    'font-stack': 'var(--aps-font-body)',
    'font-stack--headings': 'var(--aps-font-display)',
}
html_theme_options = {
    'light_css_variables': _APS,
    'dark_css_variables': _APS,
    'sidebar_hide_name': True,
    'navigation_with_keys': True,
    'top_of_page_buttons': [],
}
pygments_style = 'friendly'
pygments_dark_style = 'friendly'

templates_path = ['_templates']

# En esta fase _generated se excluye al completo (solo activos de marca); las
# fases de generadores lo estrechan a las hojas que no son documentos.
exclude_patterns = [
    'README.md',
    'CHANGELOG.md',
    'changelog.d',        # fragments of CHANGELOG.md: not site pages
    'AGENTS.md',          # reglas para agentes de IA: no son páginas del sitio
    'docs/agents',
    '.git',
    '.github',
    '.rpiv',
    '_generated/brand',
    '_generated/upstream',   # el clon de nextcloud/documentation: fuente, no páginas
    '_generated/attach',
    '_generated/problemas.md',   # included by proyecto/resolver-un-problema
    '_generated/errores.md',   # included by proyecto/errores-conocidos
    '_generated/novedades',   # included by proyecto/novedades/*
    '_build',
    '_static',
    '_templates',
    'tools',
]

# linkcheck: URLs de repos privados, sembradas por tools/gen-catalogo.py en cada
# `make generate` (una URL raíz por fila privada de catalogo.yml; 9 líneas a la
# fecha). La lista queda vacía cuando la semilla aún no existe.
from pathlib import Path as _Path

_seed = _Path(__file__).with_name('_generated') / 'linkcheck-private.txt'
linkcheck_ignore = (
    [line.strip() for line in _seed.read_text(encoding='utf-8').splitlines() if line.strip()]
    if _seed.exists() else []
)

# linkcheck: anclas blob de GitHub (respaldo anclado del riesgo r2), sembradas
# por tools/gen-mapa.py en cada `make generate`. Las páginas blob de GitHub no
# exponen anclas #L<n> a un GET simple y el volumen de anclas por mapa vive
# bajo limitación de tasa de GitHub; las rutas ya se verifican localmente al
# generarse desde los checkouts de la organización. La semilla privada de
# gen-catalogo (9 URL raíz) queda intacta.
_blob_seed = _Path(__file__).with_name('_generated') / 'linkcheck-blob.txt'
linkcheck_ignore += (
    [line.strip() for line in _blob_seed.read_text(encoding='utf-8').splitlines() if line.strip()]
    if _blob_seed.exists() else []
)


# linkcheck: el texto tejido de Nextcloud cita miles de URL de terceros que deben quedar byte a byte
# (fidelidad). Mantenerlas vivas es tarea de upstream, y su disponibilidad (límites de tasa, muros
# anti-bots, enlaces rotos) no debe frenar la fusión de un lote. linkcheck omite las URL que solo
# aparecen dentro de bloques {upstream}, la línea «Fuente» (enlace a GitHub por SHA, que
# upstream-fidelity ya prueba) y el respaldo a docs.nextcloud.com de los documentos aún no tejidos.
# Toda URL que escribe la prosa de APS se sigue comprobando.
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), 'tools'))
import re as _re
import upstreamlib as _upstreamlib

_pages = [_p.read_text(encoding='utf-8') for _d in ('usuario', 'administracion', 'desarrollo', 'proyecto')
          for _p in _Path(__file__).with_name(_d).rglob('*.md')]
linkcheck_ignore += [_re.escape(_url) + '$' for _url in sorted(_upstreamlib.woven_urls(_pages))]
linkcheck_ignore += [r'https://github\.com/nextcloud/documentation/blob/[0-9a-f]{40}/',
                     r'https://docs\.nextcloud\.com/server/\d+/']
# deis.minsal.cl responde 403 a los runners de GitHub de forma intermitente (muro anti-bots del
# MINSAL; 2 de ~40 builds el 2026-10-10). La URL es la correcta y se sigue citando en componentes.yml.
linkcheck_ignore += [r'https://deis\.minsal\.cl/']
# gitnet.fr (forja del componente side_menu) no responde a los runners de GitHub dentro de 30 s de
# forma intermitente (2 de 3 builds el 2026-10-10: read timeout y connect timeout). Desde la VPS
# responde 200 en ~8 s. La URL es la correcta y se sigue citando en componentes.yml.
linkcheck_ignore += [r'https://gitnet\.fr/']

# linkcheck: GitHub arma las anclas de un README o un archivo con JavaScript, así que una URL
# github.com/...#seccion nunca muestra su ancla a un GET (falso «Anchor not found»). La URL sí
# se comprueba; solo se omite el ancla. Los textos tejidos de Nextcloud citan anclas de README
# (p. ej. github.com/42wim/matterbridge#features) y deben conservar la URL byte a byte.
linkcheck_anchors_ignore_for_url = [r'https://github\.com/.+']

# linkcheck: on a 429 Sphinx waits 60 s and doubles the wait at each further 429 in a row from the host, whichever
# worker meets it; past the last wait the link is broken. Over 480 s that is five waits, one per worker, and then
# two more tries at once (run 51694864134 failed at the fifth 429 with the default of 300 s).
linkcheck_rate_limit_timeout = 500
linkcheck_retries = 3

# Sin comillas tipográficas automáticas: con language='es' docutils cambia "…" por «…» también en
# texto técnico que no es código (QT_LOGGING_RULES="qt.*=true" en un texto tejido de Nextcloud),
# y un valor de configuración debe leerse tal cual. La prosa de APS escribe «…» a mano.
smartquotes = False

# Un toctree con glob en una carpeta que el tejido aún no llena no es un error: la carpeta
# existe para recibir páginas (iniciativa scribe). Sphinx 9 emite ese aviso sin `type`
# (sphinx/directives/other.py, subtype='empty_glob'), así que suppress_warnings no lo alcanza;
# un filtro de logging descarta exactamente ese mensaje y deja intactos todos los demás.
def setup(app):
    import logging as _logging

    class _EmptyGlob(_logging.Filter):
        def filter(self, record):
            return "didn't match any documents" not in str(record.msg)

    _logging.getLogger('sphinx.sphinx.directives.other').addFilter(_EmptyGlob())
