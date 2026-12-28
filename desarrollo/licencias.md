---
tipo: guia
audiencia: desarrollo
apps: [.github, gestion-aio, documentation]
resumen: "La licencia del código de la organización, cómo se declara en cada repositorio, la reserva de las marcas y las compuertas que verifican todo eso."
---
# Licencias

## Objetivo

Contribuir bajo la licencia de la organización y mantener coherente su declaración en cada repositorio. Todo lo que produce APS-Conecta es AGPL-3.0-or-later, salvo el fork de IntraVox, que mantiene la AGPL-3.0 de su upstream; quien contribuye licencia su trabajo en los términos de cada repositorio.

La obligación se hereda, no se elige: las aplicaciones compilan `@nextcloud/vue` (AGPL-3.0-or-later) en los paquetes que sirven al personal, junto a otras bibliotecas de Nextcloud bajo GPL-3.0-or-later, como `@nextcloud/initial-state`. La cláusula de red de la AGPL, la sección 13, hace la obligación real aunque nada se publique: quien usa la intranet tiene derecho a pedir el código fuente.

La composición de la suite es otra cosa: una agregación, no una obra derivada. Los componentes copyleft corren como servicios de red separados, desde imágenes oficiales sin modificar —el fork de AIO publica sus propias imágenes, pero los componentes que la suite combina no los reconstruye—, y el código propio de la organización solo los alcanza a través de fronteras de proceso o de red (`occ`, HTTP, WOPI). Bajo esa lectura, la AGPL de la plataforma no obliga al código propio: es AGPL por elección, no por obligación. Lo que la rompería: modificar el código fuente de un componente AGPL y distribuir el resultado, o empaquetar y ofrecer a terceros una versión parchada de uno de ellos. Es un análisis propio, pendiente de validación legal.

La tabla de componentes de terceros que distribuye la suite, con su origen, versión, licencia y lo que APS cambia en cada uno, se genera en cada compilación de este sitio: {doc}`/_generated/componentes`.

### La licencia de cada repositorio

| Repositorio | Archivo | Licencia |
|---|---|---|
| farmacia, estadistica, epidemiologia, territorio, aps-common, Databases, `.github` | `LICENSE` | El mismo texto de la GNU AGPL v3 en todos; la organización la declara AGPL-3.0-or-later |
| IntraVox | `LICENSE`, `composer.json` y `package.json` | El mismo texto de la GNU AGPL v3; `composer.json` y `package.json` declaran AGPL-3.0, como los de upstream |
| documentation | `LICENSE` y `COPYING` | AGPL-3.0-or-later para las herramientas de compilación; CC BY 3.0 para el texto y las capturas del sitio |
| gestion-aio, el fork de AIO | `LICENSE` de upstream, la portada `.github/README.md` y los encabezados SPDX | El texto de la GNU AGPL v3 de upstream, sin cambios; declaran AGPL-3.0-or-later la sección «Licencia» de la portada, el encabezado SPDX que su `AGENTS.md` pide en cada archivo nuevo y el de archivos de upstream como `php/src/Data/OfficeSuite.php` |

En este sitio, `REUSE.toml` asigna cada ruta: la prosa de las páginas es CC-BY-3.0; `conf.py`, el `Makefile`, `tools/` y `_templates/` son AGPL-3.0-or-later; y `_static/css/aps-brand.css`, el mapeo de la marca, está reservado.

## Requisitos

- Saber quién es dueño de cada hecho: esta página fija la regla de la organización y el análisis de agregación; el ADR de AGPL en toda la organización registra la decisión; la tabla de componentes lleva el inventario de terceros; y `componentes.yml` alimenta la tabla publicada.

## Pasos

1. Mantener en cada aplicación propia un `LICENSE` idéntico al de la organización.
2. Declarar el mismo identificador, `AGPL-3.0-or-later`, en `appinfo/info.xml`, `composer.json` y `package.json`, donde existan.
3. Dejar fuera de la licencia las marcas: el logotipo, el logotipo monocromo, el logotipo con nombre y el favicon están reservados según la sección 7(e) de la AGPL. Las fichas de color siguen bajo la AGPL, como el código.
4. Adoptar el paquete oficial compatible de cada aplicación de terceros, conservar su licencia y declararlo en la lista de aplicaciones de la suite. Registrar las adaptaciones necesarias en una decisión de arquitectura.
5. Declarar el componente en `componentes.yml` de este repositorio, con su licencia SPDX leída del propio componente y, si APS lo modifica, qué cambia.
6. Atribuir en `THIRD-PARTY-NOTICES.md` los paquetes de terceros que compila una aplicación.
7. En un repositorio con documentación en español, enlazar el {doc}`aviso legal </aviso>` de este sitio desde la sección «Licencia» del `README.md`.

## Verificación

Lo que hoy comprueba el sitio: `make structure` sobre las páginas, `make linkcheck` sobre los enlaces, y `make html` — que falla si la suite distribuye un componente que `componentes.yml` no declara, o si declara uno que ya no distribuye. Las reglas `license-posture`, `licence-declaration`, `licence-prose` y `licence-inventory` eran las del verificador retirado y ya no corren: la declaración de licencias se revisa al compilar la tabla, y su palabra en español es esta página.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| Un `info.xml` declara `agpl` | Nada que corregir: el esquema de aplicaciones todavía acepta ese alias, marcado como obsoleto. La {doc}`referencia de info.xml </desarrollo/plataforma/app-development/info>` lo lee como AGPL-3.0; la tienda de aplicaciones lo nombra «AGPLv3+». |
| Un componente es AGPL-3.0-only | Nada que corregir en el conector `eurooffice`, el servidor de documentos Euro-Office ni OnlyOffice Document Server: no tienen la cláusula «o posterior». |
| Redis 8 ofrece tres licencias | Nada que corregir: APS Conecta elige la AGPL v3, la única de las tres aprobada por la OSI. |
| Las tipografías de la marca se distribuyen bajo la OFL-1.1 | Nada que corregir: se sirven como `.woff2`, una conversión de formato del `.ttf` original. |
| Las coordenadas del registro DEIS no declaran licencia | Donde muestres los puntos, escribe el crédito «Puntos: MINSAL/DEIS, Geoportal de Chile». Para cualquier uso más allá del propio de los centros, pregunta a ideminsal@minsal.cl. |

El registro de establecimientos (`sites/establecimientos-deis-<fecha>.csv` del instalador) añade `latitud` y `longitud` desde el conjunto «Establecimientos de salud de Chile Junio 2026» del Geoportal de Chile: catálogo 41966, publicado por el Ministerio de Salud — DEIS con la georreferenciación de atención primaria por DIVAP, el 2026-06-12, en CRS84; el archivo fuente es la descarga GeoJSON del catálogo (5.295 puntos, sha256 `9403ba2c…`), unido por `cod_vig`: las 2.655 filas del registro emparejan. Solo se toman las dos propiedades de coordenadas, tal como se publican. Los metadatos del conjunto dejan vacías las restricciones de uso.

### Deuda y pendientes

- La reserva de las marcas se mantiene a mano: un SVG nuevo en `mu-plugins/assets/brand/` del repositorio aps-conecta-web queda bajo la AGPL hasta que alguien lo agregue a la lista de su `LICENSE` de marcas.
- Esta página y la tabla de componentes marcan los puntos que requieren revisión legal: el titular de los derechos es una persona natural mientras no exista una entidad legal, la disputa pública sobre los términos de la sección 7 que afecta a Euro-Office, y los términos de uso de las coordenadas del Geoportal de Chile.
