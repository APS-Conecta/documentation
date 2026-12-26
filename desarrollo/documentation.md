---
tipo: explicacion
audiencia: desarrollo
apps: [documentation]
resumen: "Cómo se construye este sitio: Sphinx y MyST, los archivos fuente únicos, el tejido de los manuales de la plataforma base, los generadores y las compuertas."
---
# documentation

## Contexto

[documentation](https://github.com/APS-Conecta/documentation) es el repositorio de este sitio: la fuente única, en español, de las guías para el personal de salud, la administración de las instalaciones y el desarrollo de la organización. No contiene código de producto: las aplicaciones, la distribución, las bibliotecas y los datos viven en sus propios repositorios, y el sitio solo los documenta y enlaza. La instalación y la operación de la plataforma se describen aquí, pero se ejecutan desde el repositorio de cada componente.

El sitio se compila con Sphinx y MyST, con el tema Furo y el idioma `es`, y se publica en GitHub Pages solo desde `main`. Las licencias del texto, del código de compilación y de las fuentes tipográficas, y la reserva de marcas, están en {doc}`/aviso`.

## Diseño

### Estructura del sitio

| Directorio | Audiencia | Contenido |
| --- | --- | --- |
| `usuario/` | Personal del centro de salud | Las guías de uso diario de la plataforma, de las aplicaciones propias y del inicio IntraVox |
| `administracion/` | Administración de una instalación | Instalación, arquitectura, aprovisionamiento, usuarios y grupos, oficina, mapas base, seguridad y operaciones |
| `desarrollo/` | Desarrollo | Entorno, desarrollo de aplicaciones, tema, calidad y licencias, con una página de referencia por repositorio de la organización |
| `proyecto/` | Seguimiento público | El catálogo de repositorios, las novedades, el glosario, los errores conocidos, los pendientes y la hoja de ruta |
| `_generated/` | — | Lo que escriben los generadores y los scripts de obtención en cada compilación; nunca se versiona (`.gitignore`) |

Cada página declara en su encabezado `tipo`, `audiencia`, `apps` y `resumen`, y lleva el esqueleto de secciones H2 de su `tipo`; `tools/check-structure.py` (`make structure`) lo exige con nivel de error. La extensión `_ext/pagefind_meta.py` convierte `audiencia` y `apps` en filtros de la búsqueda Pagefind, y `resumen` en la descripción de la página.

### Reglas de las guías

Una guía es una página de `usuario/`, `administracion/` o `desarrollo/` que se escribe o se reescribe con estas reglas; `tools/check-structure.py` (`make structure`) exige el encabezado y las secciones, y avisa sobre la extensión; `tools/gen-problemas.py` (`make generate`) exige la forma de la tabla «Problemas frecuentes»; las demás reglas las comprueba la revisión.

- **Encabezado.** `perfil` es el lector de la página y `version` es la aplicación y la versión con que se siguió, por ejemplo `Farmacia 0.16.0`. La página muestra bajo su título «Perfil del usuario final: …» y «Comprobada con …» (`show_reader` en `_ext/pagefind_meta.py`). `version` sin `perfil` es un error; `perfil` sin `version` es válido. Una página de varias aplicaciones las nombra todas en `version`, en el orden de `apps` y sin gestion-aio: `Custom Menu 6.2.2, Búsqueda en archivos 34.0.5 y Protección de cargas 0.1.4`. `Nextcloud Server 34.0.5` es la versión del servidor que distribuye la suite. Otra forma hace fallar `make test`.
- **Perfiles.** Guías de uso: «Personal clínico y administrativo». Páginas de administración: «Administradores de la suite en el establecimiento». Instalación y operación: «Equipo de informática municipal». Páginas de desarrollo: «Desarrolladores».
- **Secciones.** Una o dos frases dicen para qué sirve la aplicación; siguen «Requisitos», «Pasos» y «Problemas frecuentes». «Objetivo» y «Verificación» son opcionales. Las páginas de administración añaden «Qué datos guarda», entre «Pasos» y «Problemas frecuentes». Las páginas de desarrollo mantienen «Propósito y diseño» primero y pueden terminar con «Preparar el entorno», «Cambiar», «Probar», «Publicar» y «Corregir una falla», en ese orden.
- **Problemas frecuentes.** Una tabla de dos columnas, el síntoma (con un título como «Lo que ves») y «Qué hacer», o de tres, con «Qué significa» entre ambas, y ninguna celda vacía. `tools/gen-problemas.py` lleva cada fila a {doc}`/proyecto/resolver-un-problema`; por eso los enlaces de la tabla a otra página son absolutos, como `/usuario/ia.md`. Otra forma hace fallar la compilación con el nombre de la página.
- **Pasos.** Numerados, en voz activa y en imperativo de «tú», con una acción principal cada uno. El resultado esperado es una frase corta, solo donde ayuda. Los botones, campos y mensajes se citan tal como los muestra la aplicación publicada, y las personas ven nombres de cargo, nunca identificadores de grupo.
- **Extensión.** Hasta unas 2.000 palabras de texto propio por página. `make structure` imprime `WARN <archivo>: …` por cada página que las supera y no falla; las palabras de un bloque `{upstream}` (el texto de Nextcloud) no cuentan (`word_warnings`).
- **Prueba.** Cada paso se sigue en la suite de pruebas, en la versión publicada, antes de que el pull request esté listo, y el pull request lo dice.

### Idioma y registro

La organización escribe en español lo que su personal lee y en inglés lo que solo una máquina o quien desarrolla lee. Un solo reparto, sin lista de repositorios:

- **En español:** este sitio; el `README` de cada repositorio, con la forma que se fija más abajo; el Código de conducta, la guía Contribuir, la política de seguridad y la portada de la organización en `.github` (`CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md` y `profile/README.md`); y lo que el producto muestra a una persona: interfaz, mensajes y archivos sembrados. Los manuales viven solo en este sitio.
- **En inglés:** el código, los identificadores, los comentarios, los commits y los títulos de pull request —en inglés y con Conventional Commits—; los títulos y el cuerpo de las incidencias; la plantilla de pull request y los formularios de incidencias de `.github`; `AGENTS.md`, `CONTEXT.md` y `docs/agents`; los `README` de carpeta; los ADR; los modelos de amenazas; y el registro de cambios.
- **Quedan como están:** el texto de upstream, el `readme.md` de gestion-aio, los anclajes de encabezados ya publicados y la historia fechada. Los ADR existentes y las entradas de registro de cambios pasadas no se traducen.

El registro es directo: el texto habla de «tú» a quien lee y afirma los hechos verificados. El por qué es simple: quien lee este sitio y sus manuales es personal de salud que lee español.

Las decisiones que afectan a toda la organización viven como ADR en `docs/adr/` del repositorio de la suite; una decisión propia de un producto vive en el repositorio de ese producto. Un ADR no se borra ni se reescribe: solo cambia su estado, que enlaza a su reemplazo cuando lo hay, o se le agrega una línea de enmienda fechada.

Junto al código, cada repositorio conserva: `README`, `LICENSE`/`LICENSES`, `THIRD-PARTY-NOTICES` donde se empaqueta código, el registro de cambios, `AGENTS.md` —el único archivo de reglas para agentes; un fork conserva además el `CLAUDE.md` de upstream—, `CONTEXT.md`, `docs/adr/`, `docs/agents/` y, en repositorios privados, el modelo de amenazas; además de los `README` de carpeta que declaran el contrato de su carpeta. Todo en inglés salvo el `README`. La prosa dirigida a personas que no va con el código —manuales, guías de operación, notas de diseño, `CONTRIBUTING`— vive en este sitio: el hecho que falta aterriza aquí primero y después el repositorio borra su copia.

El `README` de cada fila de `catalogo.yml`, salvo la de tipo `org-defaults`, es la página de entrada del repositorio en GitHub y tiene una forma fija (APS-Conecta/.github#22):

1. Un título H1 con el nombre visible del repositorio y, debajo, una oración: el `role` de su fila.
2. Tres insignias: el estado del flujo principal de CI; la última versión publicada, que se omite cuando el repositorio no tiene versiones; y la licencia, una insignia estática con el identificador SPDX que enlaza a `LICENSE`.
3. En una aplicación con pantalla, una captura, según la regla de la imagen.
4. Las secciones H2, en este orden: «Qué hace», «Estructura», «Requisitos», «Instalación», «Inicio rápido de desarrollo», «Publicación de versiones», «Documentación» y «Licencia». Una sección se omite solo cuando no aplica —una biblioteca no tiene «Instalación»—; nunca se renombra ni cambia de lugar.

Lo que dice cada sección:

- **Qué hace:** de dos a cinco viñetas con hechos.
- **Estructura:** un árbol en un bloque de código con las carpetas y los archivos clave del primer nivel, una línea cada uno, sin niveles más profundos.
- **Requisitos:** las versiones exactas, leídas de los archivos de CI y de los manifiestos.
- **Instalación:** en una aplicación de {vendor}`Nextcloud`, dos caminos: «En la suite», una línea que remite a gestion-aio, y la instalación manual en un {vendor}`Nextcloud` 34 existente desde la versión firmada, con los comandos exactos. En gestion-aio, la instalación de la suite con un solo comando.
- **Inicio rápido de desarrollo:** pasos numerados en infinitivo con los comandos en código; sin enlaces, imágenes ni subtítulos. Lo lleva todo repositorio con código, es decir, con un flujo en `.github/workflows/`.
- **Publicación de versiones:** cómo se publica una versión en ese repositorio, con los comandos.
- **Documentación:** los enlaces a la página del repositorio en este sitio y a los manuales de la clave `manuals` de su fila.
- **Licencia:** el identificador SPDX y un enlace al {doc}`aviso legal </aviso>`.

Cada comando de «Instalación», «Inicio rápido de desarrollo» y «Publicación de versiones» se ejecuta en un clon nuevo antes de fusionar.

**Fork.** Un fork muestra su página de entrada en `.github/README.md`, que GitHub presenta antes que el `README` de la raíz, con enlaces absolutos; el `README` de upstream en la raíz no se modifica. Su fila registra ese archivo en la clave `readme`. La forma es la misma, con dos cambios: «Qué hace» incluye lo que APS cambia respecto del original, y una sección «Proyecto original», antes de «Licencia», enlaza el repositorio original y su `README`.

**Imagen.** Una fila con `screen: true` es una aplicación con pantalla: su `README` lleva, después de las insignias, una captura en español con texto alternativo en español. Una fila sin esa clave no lleva captura. Toda imagen del `README` que no es una insignia es una captura publicada del sitio, `https://aps-conecta.github.io/documentation/_images/<archivo>`, con `<archivo>` uno de los de `capturas/`. Una insignia es una imagen dentro de un enlace; la captura no lleva enlace.

**Comprobación.** La fila de tipo `org-defaults`, la de `.github`, no lleva `README`: APS-Conecta/.github#22 le asigna el perfil de la organización, los archivos comunitarios, los formularios de incidencia y la plantilla de pull request, y ninguna página de entrada. `make readme-check` lee el `README` de cada una de las demás filas: el de este sitio en su propio checkout y los demás en los clones de `APS_ORG_ROOT`. `tools/check-structure.py --readmes` informa el `README` que falta, las secciones H2 desordenadas, renombradas o desconocidas, la captura que falta en una fila con `screen: true` y la imagen que no es una captura publicada. `tools/term-check.py --readmes` informa el «usted», el «Ud.», el «vosotros», las variantes `evitar` de `glosario.yml` y los párrafos en inglés, sin contar el código. `tools/gen-inicio-rapido.py`, dentro de `make html`, informa cada una de esas filas con código cuyo `README` no tiene «Inicio rápido de desarrollo». Cada hallazgo se imprime como `ERROR <repositorio>/<archivo>: …` y hace fallar la compilación. Con `--readme <repositorio> <archivo>`, `tools/check-structure.py` y `tools/term-check.py` leen solo ese archivo, con las reglas de la fila de ese repositorio.

Un archivo que el código, una prueba, CI, el empaquetado o un artefacto publicado lee o enlaza se mueve solo en el pull request que repunta a ese lector; los enlaces públicos dentro de artefactos publicados dejan un ancla que siga resolviendo.

### Archivos fuente únicos

| Archivo | Dueño de | Lo consumen |
| --- | --- | --- |
| `catalogo.yml` | Los repositorios de la organización: tipo, rol, manuales, dependencias, estado y si la aplicación tiene pantalla | `tools/gen-catalogo.py`, que escribe {doc}`/_generated/catalogo`; `tools/about-sync.py`, que escribe la ficha de cada repositorio en GitHub: descripción, sitio web y temas |
| `upstream.yml` | De dónde sale el texto de la plataforma base y en qué rama, cómo se nombra el producto y en qué página se teje cada documento | `tools/upstreamlib.py`, su único lector, del que dependen la extensión `_ext/upstream.py`, `tools/upstream-fidelity.py` y el tejido por lotes |
| `glosario.yml` | Los términos de la interfaz y los términos técnicos aprobados, con sus variantes que se evitan | `tools/gen-glosario.py`, que escribe {doc}`/_generated/glosario`, y `tools/term-check.py` |
| `componentes.yml` | Origen, licencia SPDX y modificaciones de cada componente | `tools/gen-componentes.py`, que escribe la tabla de componentes del aviso legal y falla si un componente distribuido no tiene fila |
| `ia.yml` | Las herramientas y los modelos de inteligencia artificial declarados | `tools/gen-ia.py`, que escribe la tabla del aviso legal, y `tools/ia-check.py` |

### El tejido de la plataforma base

Las páginas de la plataforma base tejen los manuales oficiales que publica {vendor}`Nextcloud` (`nextcloud/documentation`). La rama sigue a la suite: `stable<mayor>`, con el mayor leído de la versión del servidor que distribuye la imagen de la suite (`aps/images/nextcloud/Dockerfile` en gestion-aio). `tools/fetch-upstream.sh` hace un clon parcial en `_generated/upstream`, con el historial completo para que el SHA de cada bloque resuelva y solo los archivos de texto, sin descargar imágenes.

Un bloque tejido es la directiva `{upstream}`, que actúa a la vez como marcador, atribución y contexto de lectura: muestra una línea «Fuente» y, con `:difiere:`, un aviso de que APS Conecta Gestión se aparta del original. Sus referencias cruzadas conservan los destinos originales y resuelven a la página de APS donde ese documento está tejido o, mientras no lo está, al sitio de documentación del fabricante, así que un sitio a medio tejer nunca tiene un enlace muerto.

`tools/weave.py` decide qué se teje y dónde, a partir de `upstream.yml`; el traductor con inteligencia artificial nunca lo decide. El contrato de traducción es [`tools/weave-contract.md`](https://github.com/APS-Conecta/documentation/blob/main/tools/weave-contract.md): solo se traduce la prosa, y el código, los comandos, las claves de configuración, las rutas y las URL quedan byte a byte. Los catálogos oficiales en español del manual de usuario cubren cerca del 20 % del texto vigente y se usan textuales donde el original todavía coincide.

`tools/upstream-fidelity.py` contrasta cada bloque con la sección original en el SHA del propio bloque: estructura de títulos, literales, enlaces, etiquetas, redacción oficial donde existe, idioma y marcador. La traducción puede cambiar las palabras, nunca los hechos sobre los que actúa quien lee. Un bloque puede recortar pasajes del original, como los que describen algo que la suite retira; lo que conserva debe coincidir con el original.

### El nombre del producto

`_ext/rebrand.py` reemplaza `Nextcloud` por «APS Conecta Gestión» en cada página al leerla, antes de que Sphinx reúna los títulos, así que el texto, los encabezados, la navegación y el índice de búsqueda llevan el nombre del producto. No reemplaza el código, el HTML crudo, el texto de las URL, las líneas de atribución, el rol `{vendor}`, el texto de los enlaces al sitio del fabricante, los nombres legales y de producto de `rename.keep` ni las páginas de `rename.exempt_pages`, que hoy son solo el aviso legal. Los clientes de escritorio, Android e iOS conservan su nombre de tienda mediante `{vendor}`, y también la imagen de contenedor del fabricante; la propia es «la imagen de la suite». `tools/rebrand-check.py` prueba la regla desde fuera sobre `_build/html`, de modo que también detecta una plantilla o un generador que se salte la transformación.

### Generadores

El objetivo `generate` del `Makefile` corre los generadores antes de cada compilación; todos escriben en `_generated/`.

| Generador | Escribe |
| --- | --- |
| `tools/gen-catalogo.py` | El catálogo de repositorios, con la tabla de dependencias y la semilla de URL privadas que `linkcheck` omite. Valida la nómina, la paridad con la lista de aplicaciones de la suite (`aps/provisionador/apps.json` de gestion-aio), que cada manual declarado exista y lleve su repositorio en `apps`, que cada fila tenga su página de desarrollo —su primer manual bajo `desarrollo/`—, que ninguna fila figure en `out_of_scope` y que `screen` solo valga `true`. |
| `tools/gen-referencia.py` | La referencia de cada aplicación (comandos `occ`, ajustes y rutas) desde `appinfo/info.xml` y `appinfo/routes.php`. Degrada, nunca omite: una superficie vacía se declara con una frase «Sin …», y una entrada que no se puede interpretar corta la compilación. |
| `tools/gen-mapa.py` | El mapa de módulos de cada repositorio, extraído con graphify, salvo los valores por defecto de la organización y este sitio. |
| `tools/gen-inicio-rapido.py` | La sección «Inicio rápido de desarrollo» del README de cada repositorio, incluida en {doc}`/_generated/inicio-rapido/index`. Informa cada fila con código cuyo README no la tiene. |
| `tools/gen-glosario.py` | El glosario. |
| `tools/gen-componentes.py` | La tabla de componentes del aviso legal y la compuerta de deriva que la respalda. |
| `tools/gen-ia.py` | La tabla de uso de inteligencia artificial del aviso legal. |
| `tools/gen-marca.py` | La tabla de la paleta de {doc}`/desarrollo/marca`, desde el archivo de tokens de marca de gestion-aio; falla si un rol de color no tiene uso o si un uso no tiene rol. |
| `tools/gen-contribuir.py` | La página {doc}`/_generated/contribuir`: un enlace simbólico al `CONTRIBUTING.md` del clon de `.github`, así que el sitio no guarda copia del texto; falla si el clon no tiene el archivo. |
| `tools/gen-problemas.py` | Las filas de «Problemas frecuentes» de cada guía, por síntoma y con el enlace a su guía, para {doc}`/proyecto/resolver-un-problema`; falla con el nombre de la página cuya sección no es una tabla con la forma de «Reglas de las guías». |
| `tools/gen-errores.py` | La tabla de {doc}`/proyecto/errores-conocidos`, por aplicación: los issues de los repositorios públicos del catálogo con la etiqueta `bug` y con «Qué pasa» y «Qué hacer mientras tanto» completos, y la versión que corrige cada uno. La etiqueta solo la pone la organización; el texto entra sin formato y con un largo máximo; un issue `security-critical` queda fuera. Falla si GitHub no responde. |
| `tools/gen-novedades.py` | El texto de cada página de {doc}`/proyecto/novedades/index`, desde el `NOVEDADES.md` del repositorio, con las versiones que ya están publicadas en GitHub; las versiones de la suite posteriores a su `NOVEDADES.md` traen las notas de su publicación. Falla con el repositorio y el número de una versión publicada sin sección. Una sección sin publicar queda fuera hasta que salga su versión, y una versión publicada después de clonar el repositorio espera a la próxima compilación. Falla si GitHub no responde. |

### Compuertas

El flujo `build` corre en cada pull request, en cada push a `main` y a diario, para que las páginas generadas sigan la rama `main` de cada repositorio. Clona los repositorios de `catalogo.yml` con un token de GitHub App de solo lectura y envuelve cada compuerta en un objetivo de `make`, así que `-W --keep-going` vive en un solo lugar, el `Makefile`:

| Compuerta | Qué prueba |
| --- | --- |
| `make html` | Obtiene la marca y el texto original, corre los generadores, compila con advertencias como errores, publica cada archivo de `capturas/` — el conjunto congelado (#474) — bajo `_images/` y construye el índice de Pagefind. |
| `make capture-check` | Que ninguna captura añadida o cambiada desde `BASE` (por omisión, `origin/main`) muestre un RUT o una frase de `tools/capture-phrases.txt`. Requiere `tesseract` con los datos en español. El flujo `build` lo corre en los pull requests que cambian una captura o la propia comprobación. |
| `make test` | Las pruebas unitarias de `tools/tests` y las autopruebas de `gen-componentes` e `ia-check`. |
| `make fidelity` | La fidelidad de cada bloque tejido y la cobertura de todos los documentos mapeados. |
| `make term-check` | Las formas aprobadas de `glosario.yml`, ningún «usted», «Ud.» ni vosotros, y ningún párrafo del sitio que se lea como inglés. |
| `make readme-check` | El `README` de cada fila de `catalogo.yml` salvo la de tipo `org-defaults`: la forma, la imagen, el registro y el idioma que fija la sección «Idioma y registro». |
| `make rebrand-check` | Ninguna mención del nombre de la plataforma base fuera de los lugares que la regla de nombre deja intactos. |
| `make linkcheck` | Los enlaces de la prosa de APS. |
| `make check-site` | El sitio servido bajo `/documentation/`, con Playwright: idioma, marca, capturas, las páginas de novedades que enlazan los README, fuentes, tema claro, diseño angosto, búsqueda y ausencia de solicitudes a terceros. |

El flujo `docs` corre `make structure` —la estructura de las páginas: encabezado tipado y esqueleto de secciones— y, mientras el escaneo nativo de secretos de GitHub no esté activado en este repositorio, el barrido `gitleaks` del rango de commits del pull request. El título del pull request, en inglés, es regla de esta página: la sección «Idioma y registro» la fija.

El flujo `aps-agent-rules` corre en cada pull request y en cada push a `main` la comprobación de las reglas de agentes de APS-Conecta/.github, en el commit que fija `.github/workflows/aps-agent-rules.yml`; la cabecera de `agent-rules.yml` en ese commit dice qué comprueba.

El flujo `aps-voice-check` corre en cada pull request y en cada push a `main` la comprobación de voz de APS-Conecta/.github, en el commit y sobre las rutas que fija `.github/workflows/aps-voice-check.yml`; la cabecera de `scripts/voice-check.sh` en ese commit dice qué lee.

Tres flujos más completan el repositorio. `about-sync` corre cuando cambian `catalogo.yml`, `tools/about-sync.py` o `tools/gen-catalogo.py`, o a pedido: en cada repositorio del catálogo que no esté archivado, `tools/about-sync.py` compara la descripción (el `role` de la fila), el sitio web (su página de desarrollo en este sitio) y los temas (`aps-conecta`, `atencion-primaria`, `salud` y `chile`, más `nextcloud` y `nextcloud-app` en las filas de tipo «Aplicación Nextcloud»), escribe los campos que difieren y los vuelve a leer para verificarlos; con `--dry-run` solo informa cada campo que difiere. `ia-check` comprueba cada lunes que ningún modelo ni bot escriba en los repositorios sin estar declarado en `ia.yml`. `guide-review` corre el primer día de cada mes: `tools/guide-review.py` compara la `version` de cada guía con la que trae la última versión publicada de la suite (`aps/pins.json` de gestion-aio) y reúne las guías atrasadas en un issue `ready-for-agent`; mientras ese issue sigue abierto, lo actualiza en vez de abrir otro. Una versión más nueva de la aplicación, que la suite todavía no trae, se muestra pero no atrasa la guía. La aplicación que no responde, o que `aps/pins.json` no nombra, figura como no comprobada. A pedido, el flujo solo imprime la lista.

Las capturas de pantalla del manual (el inicio de sesión, «Inicio» y los pasos del asistente de instalación) se guardan en `capturas/` y vienen del artefacto `acceptance-screenshots` de la ejecución que publica cada versión de APS Conecta Gestión. La actualización del manual de cada versión las renueva a mano; nada lo automatiza. Las capturas de «IA» (`capturas/ia-*.png`) vienen de la instancia desechable de desarrollo del repositorio ia, con su `main` y datos de ejemplo. Las de «Recursos Humanos» (`capturas/recursos-humanos-*.png`) vienen de la instancia desechable de desarrollo del repositorio recursos-humanos, con su `main` y datos de ejemplo.

La captura de cada aplicación con pantalla, una fila de `catalogo.yml` con `screen: true`, es un archivo `capturas/<slug>.png`, con `<slug>` el nombre del repositorio en minúsculas: se guarda en el repositorio y se renueva a mano cuando una pantalla cambia de verdad. `make html` la publica, así que `https://aps-conecta.github.io/documentation/_images/<slug>.png` es una URL estable, la que incrusta su `README`.

## Compromisos y límites

- **Enlaces que `linkcheck` omite.** Las URL que solo aparecen dentro de bloques tejidos no se comprueban: mantenerlas vivas es tarea del original. Tampoco se comprueban las URL de repositorios privados, las anclas de GitHub, que se arman con JavaScript, ni dos hosts que fallan de forma intermitente desde los runners de GitHub (deis.minsal.cl y gitnet.fr).
- **Traducción mayoritariamente automática.** Los catálogos oficiales en español cubren cerca del 20 % del texto vigente; el resto lo traduce un flujo con inteligencia artificial, acotado por `upstream-fidelity`.
- **Solo modo claro.** El tema fija el modo claro; las variables oscuras repiten las claras.
- **Sin URL canónica.** `html_baseurl` falta a propósito: emitiría etiquetas canónicas con un host externo, que la regla de aislamiento del sitio prohíbe.
- **La hoja de ruta fuera de CI.** `tools/hoja-de-ruta.sh` usa la sesión de GitHub del responsable, porque el token de CI no alcanza para crear ni actualizar el proyecto de la organización; por eso no es un objetivo de `make` ni corre en CI.
- **Uso de IA sin trailer.** `ia-check` solo ve los commits que llevan un trailer `Co-Authored-By` o un autor bot; el uso de inteligencia artificial que no deja trailer es invisible para la compuerta, y `ia.yml`, declarado por una persona, sigue siendo la fuente.
