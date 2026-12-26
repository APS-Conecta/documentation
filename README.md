# documentation

Documentación de APS Conecta: manuales de usuario, administración y desarrollo

[![Estado de CI](https://github.com/APS-Conecta/documentation/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/APS-Conecta/documentation/actions/workflows/build.yml)
[![Licencia](https://img.shields.io/badge/licencia-AGPL--3.0--or--later%20AND%20CC--BY--3.0-blue)](LICENSE)

## Qué hace

- Publica el sitio de documentación de APS Conecta en GitHub Pages, <https://aps-conecta.github.io/documentation/>, compilado con Sphinx y MyST desde `main`.
- Reúne en español los manuales de cuatro audiencias: el personal del centro de salud, la administración de una instalación, el desarrollo y el seguimiento público del proyecto.
- Genera en cada compilación el catálogo de repositorios, la referencia de cada aplicación, los mapas de módulos y el glosario, a partir de `catalogo.yml`, `glosario.yml` y los repositorios del catálogo.
- Teje en sus páginas los manuales oficiales de la plataforma base y cita la fuente de cada bloque.
- Comprueba cada pull request con las compuertas de los flujos `build`, `docs`, `aps-agent-rules` y `aps-voice-check`, definidas en `.github/workflows/`.

## Estructura

```text
.github/            flujos de CI: build, docs, aps-agent-rules, aps-voice-check, about-sync, ia-check y guide-review
.githooks/          hook de commit que rechaza los archivos con secretos
_ext/               extensiones de Sphinx: tejido, nombre del producto y filtros de búsqueda
_static/            hoja de estilos de la marca sobre Furo y Pagefind
_templates/         plantillas de Furo
LICENSES/           texto de la licencia AGPL-3.0-or-later
administracion/     manuales para la administración de una instalación
capturas/           capturas de pantalla de los manuales y de cada aplicación con pantalla
desarrollo/         manuales de desarrollo, con una página por repositorio
docs/               instrucciones para agentes (en inglés)
locales/            textos en español de la interfaz de Furo
proyecto/           catálogo de repositorios, novedades y seguimiento público
recursos/           planillas CSV para descargar
tools/              generadores, comprobaciones y sus pruebas
usuario/            guías para el personal del centro de salud
catalogo.yml        repositorios de la organización: tipo, rol, manuales y pantalla
glosario.yml        términos aprobados y variantes que se evitan
upstream.yml        fuentes del texto de la plataforma base
conf.py             configuración de Sphinx
Makefile            compilación, generadores y compuertas
requirements.txt    dependencias de Python con versión fijada
LICENSE             licencia del código de compilación
COPYING             licencia del texto y las capturas
```

## Requisitos

- Python 3.12, la versión de `.github/workflows/build.yml`.
- Las dependencias de `requirements.txt`: Sphinx 9.1.0, myst-parser 5.1.0, Furo 2025.12.19, Pagefind 1.5.2 y graphifyy 0.8.33; además, PyYAML y Playwright con Chromium, que CI instala sin versión fijada.
- actionlint 1.7.12, la versión que instala CI.
- Git, curl y la CLI `gh` autenticada con lectura de los repositorios de `catalogo.yml`.

## Inicio rápido de desarrollo

1. Crear un entorno virtual de Python y activarlo:

   ```console
   python3 -m venv .venv
   . .venv/bin/activate
   ```

2. Clonar el repositorio, entrar en él y activar el hook de commit:

   ```console
   git clone https://github.com/APS-Conecta/documentation.git
   cd documentation
   git config core.hooksPath .githooks
   ```

3. Instalar las dependencias y el navegador de las pruebas del sitio:

   ```console
   pip install -r requirements.txt pyyaml playwright
   playwright install --only-shell chromium
   ```

4. Clonar los repositorios del catálogo junto al sitio:

   ```console
   export APS_ORG_ROOT="$PWD/../aps-conecta-org"
   export SUITE_SRC="$APS_ORG_ROOT/gestion-aio"
   tools/roster.sh
   ```

5. Revisar los flujos de CI, compilar el sitio en `_build/html` y correr las compuertas:

   ```console
   actionlint
   make html test fidelity term-check readme-check rebrand-check linkcheck check-site structure
   ```

## Publicación de versiones

El sitio no publica versiones numeradas: cada fusión en `main` y la ejecución diaria del flujo `build` compilan el sitio, y su trabajo `deploy` lo publica en GitHub Pages.

1. Fusionar el pull request en `main`.
2. Seguir la publicación:

   ```console
   gh run list --workflow build.yml --branch main --limit 1
   ```

## Documentación

- [documentation](https://aps-conecta.github.io/documentation/desarrollo/documentation.html): cómo se construye el sitio, sus archivos fuente únicos, el tejido, los generadores y las compuertas.

## Licencia

El código de compilación del sitio está bajo `AGPL-3.0-or-later` (`LICENSE`) y su texto y sus capturas de pantalla bajo `CC-BY-3.0` (`COPYING`). Las marcas y el logotipo de APS Conecta quedan fuera de esas licencias; el detalle está en el [aviso legal](https://aps-conecta.github.io/documentation/aviso.html).
