# APS-Conecta — sitio de documentación (Sphinx + MyST).
#
# `html` y `linkcheck` siempre obtienen la marca y ejecutan los generadores
# antes de compilar: un `sphinx-build -W` sin `make brand` falla en la ruta
# estática ausente (_generated/brand). Obtener-antes-de-compilar es estructural.
#
# `generate` es el gancho que las fases de generadores van poblando
# (catálogo, referencia, mapas, inicio rápido); hoy es un no-op.

.PHONY: html linkcheck brand upstream generate fidelity rebrand-check test clean structure term-check capture-check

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
	python3 tools/gen-problemas.py
	python3 tools/gen-errores.py
	python3 tools/gen-novedades.py

# Cada bloque tejido dice lo que dice su fuente upstream (estructura, código, enlaces, texto oficial).
fidelity: upstream
	python3 tools/upstream-fidelity.py --require-coverage

# La estructura del sitio: cada página bajo usuario/…/proyecto/ lleva su encabezado tipado
# y el esqueleto H2 de su tipo (el puerto del canon site-structure, ya sin marcador).
structure:
	python3 tools/check-structure.py

# Un solo español: formas aprobadas de glosario.yml, sin «usted», «Ud.» ni vosotros, sin formas de España.
term-check: upstream
	python3 tools/term-check.py

# El sitio compilado nombra el producto «APS Conecta Gestión» (lee _build/html; correr tras html).
rebrand-check:
	python3 tools/rebrand-check.py

# No RUT and no listed phrase in a capture added or changed since BASE (needs tesseract with spa).
BASE ?= origin/main
capture-check:
	python3 -m unittest discover -s tools/tests -p 'ocr_*.py'
	python3 tools/check-structure.py --captures $(BASE)

test:
	python3 -m unittest discover -s tools/tests
	python3 tools/gen-componentes.py --selftest
	python3 tools/ia-check.py --selftest

clean:
	rm -rf _build _generated

# Served-site gate: depends on the html build, serves _build/html at a
# /documentation/ subpath, and asserts the families of tools/check-site.py's
# header via Playwright.
check-site: html
	python3 tools/check-site.py

.PHONY: check-site

# The catalogue READMEs (APS-Conecta/.github#22), read from APS_ORG_ROOT: shape, capture and
# images (check-structure), glossary, register and English (term-check); gen-inicio-rapido
# reports the missing section inside html. Any finding fails (upstreamlib.report_readme).
readme-check:
	python3 tools/check-structure.py --readmes
	python3 tools/term-check.py --readmes

.PHONY: readme-check

# The capture set is frozen: committed files, hand-renewed when a screen truly changes (#474);
# html publishes every file of capturas/ under _images/, the URL a README embeds.
