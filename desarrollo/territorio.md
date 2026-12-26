---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [territorio, gestion-aio]
perfil: Desarrolladores
version: Territorio 0.84.2
resumen: "Desarrollo de Territorio: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# territorio

Territorio muestra en un mapa lo que atiende un CESFAM: las unidades vecinales, los sectores que dibuja el centro y los lugares de la comuna. Todo el personal edita el mismo mapa.

## Propósito y diseño

Es una aplicación propia, nativa de {vendor}`Nextcloud` 34 ([ADR-0001](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0001-standalone-app-not-nextcloud-maps.md)), con PHP en el servidor, Vue 3 y Leaflet en el navegador y licencia AGPL-3.0-or-later. Cada instalación atiende una sola comuna. La suite la trae en la versión que fija `aps/pins.json` de gestion-aio.

Esta página describe la versión 0.84.2 y dice qué cambia en la rama `main`, donde se trabaja.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Rutas | `appinfo/routes.php` y `lib/Controller/` | Reciben cada solicitud y responden. Un controlador llama a un servicio y nunca a la base de datos. |
| Reglas | `lib/Service/` y `lib/Domain/` | `FeatureService` valida y guarda un registro. `AssignmentService` calcula su sector y su unidad vecinal. `ImportService`, `OdsImportService`, `RevertService` y `ExportService` importan, deshacen y exportan. `TaxonomyService` cuida las categorías. |
| Datos | `lib/Db/` y `lib/Migration/` | Leen y escriben las tablas. `EnsureSeedData` crea las categorías iniciales. |
| Pantalla | `src/App.vue` y `src/components/` | `App.vue` guarda el estado y `TerritorioMap.vue` maneja el mapa. La lógica sin pantalla está en los archivos `src/*.js`. |
| Administración | `lib/Settings/` y `src/AdminSettings.vue` | La comuna y la lista de exportaciones con datos de contacto. |
| Programas | `lib/Command/Import.php` y `tools/` | La orden `occ territorio:import` y los programas que preparan calles y unidades vecinales fuera de la aplicación. |

Un cambio hecho en la pantalla sigue este camino: `FeatureController` lo recibe, `FeatureService` lo valida, `FeatureMapper` lo guarda con un número de revisión nuevo y los demás navegadores lo piden a `GET /changes`, cada cinco segundos.

El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/territorio/blob/main/CONTEXT.md): da el nombre que lleva cada cosa en el código, como `Feature` para un registro del mapa.

### Dónde están los datos

- **Registros.** Un lugar, una línea, un sector y una unidad vecinal son filas de una misma tabla, `territorio_feature`, con la geometría en texto GeoJSON. {doc}`/administracion/territorio` lista las tablas y sus datos personales.
- **Historial.** `territorio_revision` guarda cada cambio de un registro.
- **Comuna.** Son los ajustes `comuna_cut` y `comuna_name`; la comuna no está escrita en el código.
- **Mapa de fondo.** Lo carga cada navegador desde OpenStreetMap; el servidor no lo guarda.
- **Última vista de cada persona.** En la versión 0.84.2 está solo en su navegador. En `main` está además en el servidor, en los ajustes de esa persona (`last_extent`), y vale la más reciente.

El mapa abre en la última vista de la persona. La primera vez abre sobre los registros; si no abarcan un área, sobre la extensión de la comuna; y, por último, sobre el centro del país. Lo detalla «Dónde abre el mapa», en {doc}`/administracion/mapas-base`.

### Quién puede hacer qué

- Toda persona con sesión puede ver, editar, retirar, importar, deshacer y exportar. No hay rutas anónimas.
- Una ruta sin `#[NoAdminRequired]` es solo de la administración. Son dos: `PUT /settings/comuna` y `GET /export/history`.
- Los datos de contacto salen solo por `POST /export/contacts`, que pide la contraseña y anota la exportación.

Antes de cambiar un permiso, una ruta o la lectura de un archivo, lee el [modelo de amenazas](https://github.com/APS-Conecta/territorio/blob/main/docs/threat-model.md).

### Lo que se rompe con facilidad

- **Una escritura que evita `FeatureMapper`.** No toma número de revisión y los demás mapas abiertos no la ven.
- **Una lectura que olvida `retired`.** Los registros retirados vuelven al mapa: nunca se borran.
- **Un dato nuevo en el registro.** Pasa por muchos archivos; «Cambiar» los nombra.
- **Un evento o una propiedad entre `App.vue` y un componente.** Vue descarta en silencio el nombre que no conoce. `tests/js/appWiring.test.js` lo detecta.
- **Un objeto de Leaflet dentro de `data()`.** Vue lo envuelve y el mapa falla. Se crea en `created()`, como los demás de `TerritorioMap.vue`.
- **Un nombre escrito como HTML en el mapa.** Leaflet lo interpreta. Se pasa como nodo de texto, con `document.createTextNode()`.
- **La dirección del mapa de fondo.** Está en `src/basemap.js` y en `PageController`, y ambas deben coincidir.
- **La versión de `appinfo/info.xml`.** Al subirla, toda la instancia responde 503 hasta que corre `occ upgrade`.

### La decisión que debes leer

| Si cambias | Lee |
|---|---|
| Cómo llegan los cambios a los demás navegadores | [ADR-0002](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0002-collaboration-by-polling-a-change-cursor.md) |
| Quién edita, o cómo se retira un registro | [ADR-0005](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0005-open-editing-guarded-by-history-not-permissions.md) |
| Los sectores y las unidades vecinales | [ADR-0008](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0008-territorial-assignment-is-derived-from-geometry.md), [ADR-0010](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0010-a-sector-is-a-feature-not-a-table-of-its-own.md), [ADR-0015](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0015-a-division-renders-as-a-division-not-as-a-category.md) y [ADR-0023](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0023-custom-areas-do-not-change-clinical-sector-assignments.md) |
| La importación, o cómo se deshace | [ADR-0003](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0003-local-overrides-outrank-the-cadastre.md), [ADR-0009](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0009-no-backup-feature-imports-are-revertible-instead.md), [ADR-0022](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0022-a-row-without-a-coordinate-is-identified-by-its-name-and-address.md) y [ADR-0024](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0024-ods-imports-are-reviewed-registry-edits.md) |
| La exportación de datos de contacto | [ADR-0006](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0006-contact-exports-are-confirmed-and-recorded.md) y [ADR-0012](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0012-the-export-log-is-its-own-table-not-a-revision.md) |
| Las categorías, sus colores o sus pictogramas | [ADR-0013](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0013-hue-groups-categories-the-glyph-identifies-them.md), [ADR-0016](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0016-removing-a-category-is-refused-while-it-holds-records.md), [ADR-0017](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0017-the-app-assigns-a-categorys-colour-the-clinic-chooses-its-glyph.md) y [`map-legibility.md`](https://github.com/APS-Conecta/territorio/blob/main/docs/design/map-legibility.md) |
| El mapa de fondo, las calles o dónde abre el mapa | [ADR-0004](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0004-openstreetmap-is-tiles-and-offline-imports-only.md) y [ADR-0021](https://github.com/APS-Conecta/territorio/blob/main/docs/adr/0021-the-basemap-is-openstreetmaps-tile-service-used-as-its-policy-asks.md) |

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/territorio`.

## Deuda técnica y límites

- La página carga todos los registros de una vez, sin paginación (`FeatureMapper::findAll()`).
- Las escrituras de registros hacen cola detrás de una fila de `territorio_cursor`, también las de una importación. Las de categorías y ajustes no pasan por ella.
- Una categoría nueva no llega a los navegadores ya abiertos: hasta recargar, sus registros aparecen como «Clasificación desconocida».
- La validación de coordenadas solo revisa el rango: acepta una latitud y una longitud invertidas.
- El navegador importa archivos de hasta 8 MiB. `occ territorio:import` no limita el tamaño del archivo, salvo en un KMZ: el `.kml` que contiene no puede superar 8 MiB descomprimido.

Sus comandos `occ`, ajustes y rutas, leídos de `main`:

```{include} ../_generated/attach/territorio.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/territorio>
```

## Preparar el entorno

Necesitas Git, Docker con Compose, GNU Make, `jq`, Python 3.12 y Node.js en una versión de `engines` en `package.json`.

1. Crea un entorno de Python para la puerta del navegador: `python3 -m venv ~/.venvs/territorio`.
2. Actívalo: `. ~/.venvs/territorio/bin/activate`. Hazlo en cada terminal nueva.
3. Instala Playwright y su navegador: `pip install playwright==1.64.1 && playwright install --only-shell chromium`.
4. Sigue los pasos de {doc}`/_generated/inicio-rapido/territorio`, que vienen del `README`.

## Cambiar

Levanta la instancia, que el inicio rápido eliminó al terminar: `make instance-up`. La instancia sirve tu clon: lo que editas se ve en ella sin copiar nada. Un cambio de PHP puede tardar un minuto en verse.

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Si cambiaste `src/`, compila la interfaz: `make build`. Con `make watch` se compila al guardar.
5. Si cambiaste `appinfo/routes.php`, reinicia la instancia: `make instance-up`.
6. Si agregaste una migración, crea la instancia otra vez: `make instance-clean && make instance-up`.
7. Corrige el estilo: `make format`. Revisa `git diff` y deja fuera las líneas que no son de tu cambio.
8. Anota el cambio, en inglés, en un archivo nuevo, `changelog.d/<incidencia>.md`: el encabezado SPDX, un título `### Added`, `### Changed`, `### Fixed` o `### Removed` y una viñeta que termina en `(#<incidencia>)`.

**Una ruta nueva** se anota también en `tests/unit/RoutesTest.php` y en la tabla «Entry points» de `docs/threat-model.md`.

**Un dato nuevo del registro** pasa por estos archivos:

| Qué | Dónde |
|---|---|
| La columna | Una migración nueva en `lib/Migration/` |
| Lo que recibe el navegador y lo que guarda el historial | `toClient()` y `comparable()` en `lib/Db/Feature.php` |
| La validación | `lib/Service/FeatureService.php` |
| La importación y «Deshacer» | `ImportService.php`, `OdsImportService.php` y `RevertService.php`, en `lib/Service/` |
| La exportación | `ExportService.php`, `CsvWriter.php`, `GeoJsonWriter.php`, `OdsAssets.php` y `OdsWorkbook.php`, en `lib/Service/` |
| La ficha y el historial en pantalla | `src/draft.js`, `FeatureDetail.vue` y `FeatureHistory.vue` |

Estos archivos se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `vendor/aps/common/src/`, `src/aps/` y `tests/stubs/OC/Hooks/Emitter.php`, copias de aps-common | `make aps-sync` |
| `js/`, la interfaz compilada, que no se versiona | `make build` |
| `lib/Domain/ComunaExtentTable.php`, la extensión de cada comuna | `tools/comuna-extents.py`; su encabezado dice qué archivos pide |

Los textos que lee una persona se escriben en español y en «tú», directamente en el código.

## Probar

El comportamiento del servidor se prueba en `tests/integration/`, contra la base de datos de la instancia; el de la pantalla, en `tools/browser-check.py`, con un navegador real. La lógica sin pantalla ni base de datos se prueba en `tests/js/` y `tests/unit/`.

1. Corre las pruebas unitarias de PHP: `make test`.
2. Corre las de JavaScript: `make test-js`. Para un solo archivo: `npx vitest run tests/js/extent.test.js`.
3. Revisa el estilo: `make lint && make lint-js`. Los avisos (`warning`) no hacen fallar la orden.
4. Compila la interfaz y revisa los avisos de licencias: `make notices`.
5. Levanta la instancia: `make instance-up`.
6. Corre la integración: `make test-integration`.
7. Corre la puerta del navegador: `make test-browser`. Tarda unos 20 minutos y deja sus imágenes en `tools/.browser-check/`.
8. Elimina la instancia y sus datos: `make instance-clean`.

Para una sola clase de integración:

```console
docker compose -f compose.dev.yaml exec --user www-data -w /var/www/html/custom_apps/territorio nextcloud php vendor/bin/phpunit -c phpunit.integration.xml --filter SectorTest
```

Para una sola parte del navegador, `python3 tools/browser-check.py --only extent`. Las partes son `redesign`, `extent`, `tiles` y `analytics`.

Cada pull request repite estas suites y la comprobación de estilo de la organización en [`ci.yml`](https://github.com/APS-Conecta/territorio/blob/main/.github/workflows/ci.yml), que revisa además que las copias de aps-common estén al día. Las reglas para agentes y el uso del «tú» se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/territorio/blob/main/.github/workflows/aps-agent-rules.yml) y [`aps-voice-check.yml`](https://github.com/APS-Conecta/territorio/blob/main/.github/workflows/aps-voice-check.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/territorio#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Reúne las notas de `changelog.d/` en una sección nueva de `CHANGELOG.md` y borra esos archivos.
2. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
3. Escribe la versión nueva en `appinfo/info.xml`.
4. Fusiona el pull request con esos cambios.
5. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
6. Crea la etiqueta: `git tag v<versión>`.
7. Súbela: `git push origin v<versión>`.
8. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
9. Comprueba los archivos publicados: `gh release view -R APS-Conecta/territorio`. Son `territorio.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.

## Corregir una falla

1. Reproduce la falla en la instancia desechable (`make instance-up`).
2. Lee el registro de la instancia: `make instance-occ CMD="log:tail 20"`.
3. Escribe una prueba que falle por esa causa, en `tests/integration/` si es del servidor o en `tools/browser-check.py` si es de la pantalla.
4. Corrige la causa.
5. Corre todas las suites de «Probar».
6. Anota la corrección en `changelog.d/<incidencia>.md`, bajo `### Fixed`.
7. Abre un pull request que cierre la incidencia.

Para consultar la instancia con `occ`, usa `make instance-occ CMD="app:list"`.

| Si ves | Haz |
|---|---|
| Todas las páginas de la instancia responden 503 | `make instance-occ CMD="upgrade"` |
| La página abre sin mapa, o con la interfaz anterior | `make build` |
| La instancia quedó en mal estado | `make instance-clean` y `make instance-up` |
