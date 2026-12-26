---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [estadistica]
perfil: Desarrolladores
version: Estadística 0.6.0
resumen: "Desarrollo de Estadística: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# estadistica

Estadística reúne las cifras REM del centro y muestra el avance de sus Metas Sanitarias.
Lee las planillas que llena el centro y, en los meses sin planilla, lo que publica el DEIS.

Guarda solo cifras sumadas y, del REM, solo las del centro configurado. Rechaza entera la planilla de otro establecimiento. Rechaza también un archivo de FONASA con una columna de más, y un Archivo de la unidad con un RUT o con una columna de datos personales, como el nombre o el teléfono.

Esta página describe la versión 0.6.0. Al escribirla, la rama `main` agregaba dos correcciones ([`changelog.d/`](https://github.com/APS-Conecta/estadistica/tree/main/changelog.d)), copias nuevas de aps-common y `NOVEDADES.md`, que hoy se exige para publicar.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 para PHP 8.2 a 8.5 y PostgreSQL 18 o posterior, bajo AGPL-3.0-or-later. En la suite es opcional y está desactivada por omisión. El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/estadistica/blob/main/CONTEXT.md); en el código, una pregunta se llama `Question` y un tablero, `Dashboard`.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Interfaz | `src/` | La página (`App.vue`), sus vistas (`components/`) y la sección de administración (`AdminSettings.vue`). |
| API OCS | `lib/Controller/ApiController.php` | Sirve a la interfaz y a otras aplicaciones. Su contrato es [`openapi.json`](https://github.com/APS-Conecta/estadistica/blob/main/openapi.json). |
| Rutas de administración | `appinfo/routes.php`, `lib/Controller/AdminController.php` | Guardan los ajustes y reciben los archivos cargados a mano. |
| Trabajos en segundo plano | `lib/BackgroundJob/` | `RemJob` corre cada hora; los demás, cuando algo cambia. |
| Cifras del DEIS | `lib/Rem/` | `DeisRepository` busca lo que cambió y `RemImporter` lo carga. |
| Planillas | `lib/Service/Planillas.php`, `lib/Rem/PlanillaReader.php` | Leen las carpetas y cada planilla. |
| Formularios y diccionarios | `lib/Form/`, `lib/Catalog/` | Dicen qué significa cada código del REM. |
| Consultas | `lib/Query/` | `QuerySpec` revisa cada consulta, `QueryCompiler` la convierte en SQL y `QueryExecutor` la corre en solo lectura. |
| Metas | `lib/Goals/`, `seeds/` | Calculan cada meta desde el archivo de su año. |
| Población de FONASA | `lib/Piv/` | Da los denominadores de las metas. |
| Archivos de la unidad | `lib/Archivo/`, `lib/Service/Archivos.php` | Leen un CSV o un Excel del centro. `IdentifierGuard` rechaza los datos de personas. |

### Cómo llega una cifra

`RemJob` lee las planillas y los Archivos de la unidad que cambiaron. Después hace a lo más una de estas tareas, la primera que corresponda:

1. Olvida un año que quedó fuera de los años de historia.
2. Carga una serie de un año, si hay alguna en cola.
3. Revisa el DEIS, una vez al día, y pone en cola lo que cambió.

Las consultas, las metas y el Resumen leen las cifras por un mismo camino, `QueryCompiler::local()`: por cada serie y mes, la planilla más reciente y, si no hay, el DEIS.

### Configuración

La suite escribe el establecimiento en tres claves, que la aplicación solo lee ({doc}`/administracion/aprovisionamiento`): `deis_code`, el código DEIS de seis dígitos; `establishment_type`, su tipo, y `comuna_cut`, el código de cinco dígitos de su comuna. Sin un `deis_code` válido no se carga ninguna cifra REM.

Las metas, quién llena las planillas y los formularios se ajustan en la aplicación, como explica {doc}`su guía de uso </usuario/estadistica>`. La carpeta de las planillas es la carpeta de equipo «REM». Si la instalación no la tiene, se elige en {guilabel}`Configuración`, con {guilabel}`Elegir la carpeta en Archivos…`.

Quién ve y quién edita está en {ref}`Permisos <permisos-estadistica>`. En el código, el atributo `#[AuthorizedAdminSetting]` de cada método decide quién administra, sin nombrar ningún grupo.

### Antes de cambiar un área, lee su decisión

| Si cambias | Lee |
|---|---|
| El motor de base de datos o una migración | [ADR-0002](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0002-postgresql-only.md) |
| Una ruta de administración | [ADR-0003](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0003-every-admin-write-declares-its-delegation.md) |
| La tabla del REM o los años que se guardan | [ADR-0004](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0004-rem-is-a-lean-typed-table-over-a-window.md) y [ADR-0014](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0014-only-our-centres-figures-are-kept.md) |
| La descarga desde el DEIS | [ADR-0005](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0005-the-app-calls-deis-at-run-time.md) |
| Las consultas o la API | [ADR-0006](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0006-one-consulta-spec-compiled-to-bound-sql.md) |
| La población de FONASA | [ADR-0007](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0007-piv-is-uploaded-and-pro-rated.md) |
| Las metas de un año | [ADR-0008](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0008-metas-are-a-yearly-seed.md) |
| El Resumen | [ADR-0009](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0009-the-resumen-asks-the-newest-metas-over-every-comparable-year.md) |
| Las planillas o su carpeta | [ADR-0010](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0010-the-planilla-is-the-local-series.md) y [ADR-0013](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0013-the-rem-folder-is-a-team-folder-read-as-no-person.md) |
| Los Archivos de la unidad | [ADR-0011](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0011-an-archivo-de-la-unidad-is-a-long-table-behind-a-whole-file-guard.md) |
| Los formularios del DEIS | [ADR-0012](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0012-a-form-version-is-a-checked-pair-kept-as-published.md) |
| La lectura de cualquier archivo o una ruta | [Modelo de amenazas](https://github.com/APS-Conecta/estadistica/blob/main/docs/threat-model.md) |

### Lo que se rompe con facilidad

- **Una consulta guardada.** `QuerySpec::from()` revisa otra vez cada pregunta y cada meta al usarla. El contrato solo crece: quitar o renombrar una clave rompe las guardadas.
- **Una celda vacía.** Es «sin informar» (`NULL`), nunca 0.
- **La carga de una serie.** Sus filas y su estado van en una sola transacción. Si algo falla, sigue la carga anterior.
- **La corrección de unas metas ya publicadas.** Si no subes `version` en su archivo de `seeds/`, las instalaciones existentes conservan las anteriores.
- **La frecuencia de `RemJob`.** {vendor}`Nextcloud` guarda en la base de datos si un trabajo espera la ventana de mantenimiento. Para cambiarlo hace falta una clase nueva.
- **El peso de la interfaz.** `make bundles` falla si el paquete principal supera `MAIN_BUDGET`, en el `Makefile`.

### Lo que se rompe desde afuera

Estas fallas llegan sin que nadie cambie el código. Las tres primeras y las de un formulario que no entra en uso se ven en la sección **Estadística** de la administración, bajo «Cifras REM cargadas»; el cambio de nombre de una sola serie no da aviso. Mientras tanto, siguen las cifras anteriores.

| Qué cambia | Cómo se nota | Dónde está |
|---|---|---|
| La dirección de los archivos del DEIS, o el DEIS no responde | «La última revisión del DEIS no pudo revisar todos los años.», con el motivo de cada año | `lib/Rem/DeisRepository.php` |
| El nombre de las series dentro del ZIP | Si no se reconoce ninguna serie: «Puede que el DEIS haya cambiado el nombre de sus archivos.» Si cambia el nombre de una sola, no hay aviso: su «Fecha de corte» deja de avanzar en la tabla de «Cifras REM cargadas» | `lib/Rem/ZipDirectory.php` |
| La página de los formularios | «La página del REM del DEIS no trae enlaces a formularios.» | `lib/Form/FormCheck.php` |
| Un formulario que no calza con su diccionario | «… no está en uso.», con el motivo. Sus planillas se rechazan con «No hay diccionario de la versión …» | `lib/Form/FormVersions.php` |
| La hoja NOMBRE de un formulario | Si se mueven las celdas de la serie, el año o la versión: «… no está en uso.», con «… dice ser … (hoja NOMBRE).» Si se mueven las del código o el mes: las planillas nuevas se rechazan, aunque estén bien llenadas | `lib/Form/FormVersions.php`, `lib/Rem/PlanillaReader.php` |
| Las columnas del archivo de FONASA | Se rechaza al cargarlo, y el mensaje nombra las columnas | `lib/Piv/PivReader.php` |

Un formulario nuevo con la forma de siempre no pide cambiar el código: `RemJob` lo descarga.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/estadistica`.

## Deuda técnica y límites

- La población de FONASA se carga a mano una vez al año, y da el denominador solo a tramos de edad enteros ([ADR-0007](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0007-piv-is-uploaded-and-pro-rated.md)).
- Las metas 2026 usan los pesos de 2025, y las Metas II y VI se leen con un criterio propio ([ADR-0008](https://github.com/APS-Conecta/estadistica/blob/main/docs/adr/0008-metas-are-a-yearly-seed.md)).
- La 0.6.0 confía en el tamaño que un Excel declara de sí mismo. `main` ya rechaza el que se expande más de lo declarado.

Sus rutas, ajustes y trabajos declarados:

```{include} ../_generated/attach/estadistica.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/estadistica>
```

## Preparar el entorno

Necesitas Git, Docker con Compose, GNU Make, Python 3.12 y Node.js en una versión de `engines` en `package.json`. PHP corre dentro de los contenedores.

1. Crea un entorno de Python para la prueba del navegador: `python3 -m venv ~/.venvs/estadistica`.
2. Actívalo: `. ~/.venvs/estadistica/bin/activate`. Hazlo en cada terminal nueva.
3. Instala Playwright y sus navegadores: `pip install playwright==1.64.1 && playwright install --only-shell chromium firefox`.
4. Crea una carpeta para el repositorio y su vecino `aps-common`, y entra en ella: `mkdir aps && cd aps`.
5. Clona el repositorio: `git clone https://github.com/APS-Conecta/estadistica.git`.
6. Entra en su carpeta: `cd estadistica`.
7. Activa la revisión que impide subir archivos secretos: `git config core.hooksPath .githooks`.
8. Sigue los pasos de {doc}`/_generated/inicio-rapido/estadistica`, que vienen del `README`.

### Ver cifras en la instancia

La instancia parte sin establecimiento y sin cifras. Para cargarlas desde el DEIS:

1. Levántala: `make instance-up`.
2. Escribe el código DEIS de tu centro: `make instance-occ CMD="config:app:set estadistica deis_code --value=<código>"`.
3. Busca el número de `RemJob`: `make instance-occ CMD="background-job:list"`.
4. Ejecútalo: `make instance-occ CMD="background-job:execute <número> --force-execute"`. La primera vez revisa el DEIS y pone los años en cola.
5. Repite el paso 4. Cada vez carga una serie de un año, la más nueva primero.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Llévalo a la instancia, según la tabla que sigue.
5. Corrige el estilo de JavaScript, PHP y Python: `make format`. También completa comentarios en archivos que no tocaste: déjalos fuera de tu commit.
6. Anota el cambio en `changelog.d/<incidencia>.md`, en inglés, bajo su título: `### Added`, `### Changed`, `### Fixed` o `### Removed`.

La instancia lee los archivos de tu clon:

| Si cambiaste | Haz |
|---|---|
| `src/` | `npm run build` y recarga la página. Con `npm run watch` se compila al guardar. |
| PHP en `lib/` o `templates/` | Espera un minuto y recarga: el servidor web revisa los archivos cada 60 segundos. |
| Una ruta | `make instance-up` otra vez. Reinicia los procesos web, que guardan las rutas durante una hora. |
| `lib/Migration/` o `seeds/` | `make instance-clean` y `make instance-up`. Borra los datos de la instancia y la crea de nuevo. |
| `lib/Controller/ApiController.php` | `make openapi`, con la instancia levantada, para regenerar `openapi.json`. |

Tres partes del repositorio se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `vendor/aps/common/src/`, `src/aps/` y `tests/stubs/OC/Hooks/Emitter.php`, copias de aps-common | `make aps-sync` |
| `openapi.json` | `make openapi` |
| `js/`, la interfaz compilada, que no se versiona | `npm run build` |

Los textos que lee una persona se escriben en español y en «tú», directamente en el código, sin `t()` ni `$l->t()`.

### Agregar las metas de un año

1. Crea `seeds/metas-<año>.json` a partir del último, con `version` en 1. `lib/Goals/GoalSeed.php` explica cada clave.
2. Agrega a `tests/fixtures/` los diccionarios del DEIS de ese año, con su `SHA256SUMS`.
3. Agrega a `tests/unit/Goals/GoalSeedTest.php` la prueba que busca en ellos cada código, como la de 2027.

Un centro puede cargar ese archivo sin esperar una versión: en la sección **Estadística** de la administración, bajo «Cargar un archivo a mano».

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| El servidor | `tests/integration/`, contra PostgreSQL en la instancia |
| Una ruta o quién la puede usar | `scripts/smoke.sh`, contra la instancia |
| Una pantalla | `tools/browser-check.py`, en Chromium y Firefox |
| Una regla sin base de datos ni pantalla | `tests/unit/` en PHP, `src/*.test.js` y `src/components/*.test.js` en JavaScript |

1. Corre las pruebas de la interfaz: `npm test`. Para un solo archivo: `npx vitest run src/query.test.js`.
2. Corre el estilo y las pruebas unitarias de PHP: `make test`.
3. Compila la interfaz y revisa sus paquetes: `make bundles`.
4. Levanta la instancia: `make instance-up`.
5. Corre la integración: `make test-integration`.
6. Créala otra vez, para partir de una limpia: `make instance-clean && make instance-up`.
7. Revisa el cableado y que `openapi.json` esté al día: `make smoke`.
8. Corre la prueba del navegador: `make test-browser`. Deja sus imágenes en `tools/.browser-check/`.
9. Elimina la instancia y sus datos: `make instance-clean`.

La integración y el navegador tardan varios minutos cada uno. Si corres solo la integración, instala antes las dependencias de PHP con `make deps`; el paso 2 ya lo hace.

Para una sola clase de integración:

```console
docker compose -f compose.dev.yaml exec --user www-data -w /var/www/html/custom_apps/estadistica nextcloud php vendor/bin/phpunit --configuration phpunit.integration.xml --filter PlanillasTest
```

Con `--configuration phpunit.xml`, la misma orden corre una clase de `tests/unit/`.

Cada pull request repite estas suites en [`ci.yml`](https://github.com/APS-Conecta/estadistica/blob/main/.github/workflows/ci.yml) y empaqueta la aplicación en [`release.yml`](https://github.com/APS-Conecta/estadistica/blob/main/.github/workflows/release.yml). Otros dos flujos revisan las reglas para agentes y el uso del «tú».

## Publicar

Solo una persona administradora de la organización puede crear la etiqueta.

1. Pasa las notas de `changelog.d/` a `[Unreleased]`, en `CHANGELOG.md`, y borra esos archivos.
2. Sigue los pasos de [«Publicación de versiones»](https://github.com/APS-Conecta/estadistica#publicaci%C3%B3n-de-versiones), en el `README`. El flujo «Release» falla si `NOVEDADES.md` no tiene la sección de la versión.
3. Comprueba los archivos publicados: `gh release view -R APS-Conecta/estadistica`. Son `estadistica.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
4. Agrega la versión a {doc}`/proyecto/novedades/estadistica`, en este sitio.

## Corregir una falla

1. Reproduce la falla en la instancia de desarrollo.
2. Lee sus últimos registros: `make instance-occ CMD="log:tail 20"`.
3. Escribe una prueba que falle por esa causa. La tabla de «Probar» dice dónde.
4. Corrige la causa.
5. Corre todas las suites de «Probar».
6. Anota la corrección en `changelog.d/<incidencia>.md`, bajo `### Fixed`.
7. Abre un pull request que cierre la incidencia.

| Lo que ves | Qué hacer |
|---|---|
| No hay cifras REM en la instancia | Sigue «Ver cifras en la instancia». |
| Una ruta que existe en el código responde 404 | Los procesos web guardan las rutas anteriores. Corre `make instance-up` otra vez. |
| «aps-common not found at …» | Falta el repositorio vecino. Clónalo junto a `estadistica`, como dice el inicio rápido. |
| «Si este mensaje no desaparece, la aplicación no pudo cargar: avisa al administrador.» | Falta la interfaz compilada. Corre `npm run build`. |
| La instancia quedó en mal estado | Corre `make instance-clean` y `make instance-up`. |
