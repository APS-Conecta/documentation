# APS-Conecta — sitio de documentación (Sphinx + MyST).
#
# `html` y `linkcheck` siempre obtienen la marca y ejecutan los generadores
# antes de compilar: un `sphinx-build -W` sin `make brand` falla en la ruta
# estática ausente (_generated/brand). Obtener-antes-de-compilar es estructural.
#
# `generate` es el gancho que las fases de generadores van poblando
# (catálogo, referencia, mapas, inicio rápido); hoy es un no-op.

.PHONY: html linkcheck brand upstream generate fidelity rebrand-check test clean structure term-check

html: brand upstream generate
	sphinx-build -W --keep-going -b html . _build/html
	cp capturas/* _build/html/_images/
	python3 -m pagefind

linkcheck: brand upstream generate
	sphinx-build -W --keep-going -b linkcheck . _build/linkcheck

brand:
	tools/fetch-brand.sh

# La plataforma base: clon parcial de nextcloud/documentation en la rama de la suite.
upstream:
	tools/fetch-upstream.sh

generate:
	python3 tools/gen-catalogo.py
	python3 tools/gen-referencia.py
	python3 tools/gen-mapa.py
	python3 tools/gen-inicio-rapido.py
	python3 tools/gen-glosario.py
	python3 tools/gen-componentes.py
	python3 tools/gen-ia.py
	python3 tools/gen-marca.py
	python3 tools/gen-contribuir.py

# Cada bloque tejido dice lo que dice su fuente upstream (estructura, código, enlaces, texto oficial).
fidelity: upstream
	python3 tools/upstream-fidelity.py --require-coverage

# La estructura del sitio: cada página bajo usuario/…/proyecto/ lleva su encabezado tipado
# y el esqueleto H2 de su tipo (el puerto del canon site-structure, ya sin marcador).
structure:
	python3 tools/check-structure.py

# Un solo español: formas aprobadas de glosario.yml, registro «usted»/impersonal, sin formas de España.
term-check: upstream
	python3 tools/term-check.py

# El sitio compilado nombra el producto «APS Conecta Gestión» (lee _build/html; correr tras html).
rebrand-check:
	python3 tools/rebrand-check.py

test:
	python3 -m unittest discover -s tools/tests
	python3 tools/gen-componentes.py --selftest
	python3 tools/ia-check.py --selftest

clean:
	rm -rf _build _generated

# Served-site gate: depends on the html build, serves _build/html at a
# /documentation/ subpath, and asserts the families of tools/check-site.py's
# header via Playwright.
# Separate .PHONY declaration: the Makefile chain is append-only, so this
# stanza never edits any line an earlier phase wrote.
check-site: html
	python3 tools/check-site.py

.PHONY: check-site

# The catalogue READMEs (APS-Conecta/.github#22), read from APS_ORG_ROOT: shape, capture and
# images (check-structure), glossary, register and English (term-check); gen-inicio-rapido
# reports the missing section inside html. Report mode until upstreamlib.README_ENFORCED is on.
readme-check:
	python3 tools/check-structure.py --readmes
	python3 tools/term-check.py --readmes

.PHONY: readme-check

# Each screen-flagged app's capture, fetched into capturas/<slug>.png from the newest release that
# carries it (tools/fetch-captures.py); html publishes every file of capturas/ under _images/, the
# URL a README embeds. Run it before html; gh reads its own session or GH_TOKEN.
captures:
	python3 tools/fetch-captures.py

.PHONY: captures
