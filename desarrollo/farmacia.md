---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [farmacia]
perfil: Desarrolladores
version: Farmacia 0.17.2
resumen: "Desarrollo de Farmacia: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# farmacia

Farmacia es la lista de medicamentos del centro: qué hay, qué cobertura tiene y con qué precauciones se usa.
No guarda datos de pacientes, cantidades ni vencimientos.

Esta página describe la versión 0.17.2. Al escribirla, la rama `main` agregaba cambios sin publicar: un indicador de carga al abrir la aplicación y al guardar, descrito en `changelog.d/341.md`, y una copia más reciente de aps-common.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 para PHP 8.2 a 8.5, bajo AGPL-3.0-or-later. En la suite es opcional y está desactivada por omisión. El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/farmacia/blob/main/CONTEXT.md); en el código, un medicamento se llama `Medication`.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Interfaz | `src/` | Una sola página en Vue. Recibe la lista completa al abrirse y filtra en el navegador, en `src/filters.js`. |
| Rutas de la interfaz | `appinfo/routes.php`, `lib/Controller/` | Reciben cada solicitud de la página. |
| API OCS | `lib/Controller/ApiController.php` | Atiende a otras aplicaciones. Su contrato es [`openapi.json`](https://github.com/APS-Conecta/farmacia/blob/main/openapi.json). |
| Permisos | `lib/Access/` | Deciden quién edita, antes de llegar a cualquier controlador. |
| Reglas | `lib/Service/` | `MedicationService` guarda medicamentos, `ImportService` revisa una planilla, `ApplyService` la aplica o la deshace, y `VocabularyService` cuida las categorías, los niveles de lactancia y los canales de abastece. |
| Base de datos | `lib/Db/`, `lib/Migration/` | Leen y escriben las tablas, las crean y siembran las categorías y los niveles. |
| Comando `occ` | `lib/Command/Import.php` | Importa una planilla desde la terminal con los mismos servicios que la página. |

El formulario, la API y las importaciones guardan un medicamento por el mismo camino, `MedicationService`. Una regla nueva sobre un medicamento va ahí.

Una importación tiene dos pasos. Al cargar la planilla, `ImportService` guarda un lote en revisión y no toca los medicamentos. Al aplicar, `ApplyService` deja fuera las filas con problemas y escribe las demás en una transacción: si una falla, no entra ninguna.

### Dónde están los datos

Todo está en la base de datos, en nueve tablas `farmacia_*`. {doc}`/administracion/farmacia` dice qué contiene cada una. Quién hizo cada cambio queda en `nextcloud.log`, en líneas que empiezan con `FARMACIA_AUDIT`.

### Quién puede hacer qué

| Quién | Qué puede hacer |
|---|---|
| Toda cuenta | Abrir la página y leer por la API, también un medicamento retirado si conoce su id. |
| Integrantes de `role-jefe-farmacia` y `role-quimico-farmaceutico`, y administradores | Además, todo cambio, la importación completa, la exportación y la lista de retirados. |
| Quien tiene acceso a la terminal del servidor | Importar con `occ farmacia:import`. |

`EditorsOnly` protege todas las rutas. Una ruta nueva nace cerrada para quien solo lee; para abrirla, agrégala a su lista `EVERYONE`.

### Antes de cambiar un área, lee su decisión

| Si cambias | Lee |
|---|---|
| La importación, la exportación o «Deshacer» | [ADR-0001](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0001-the-planilla-is-a-projection-not-the-data.md) |
| Cómo se retira o se restaura | [ADR-0003](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0003-retirar-and-restaurar-are-logical-nothing-is-deleted.md) |
| Los datos que se guardan de un medicamento | [ADR-0004](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0004-the-arsenal-is-a-vademecum-not-a-stock.md) |
| Una acción que debe quedar registrada | [ADR-0005](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0005-an-audited-action-leaves-one-line-in-nextcloud-log.md) |
| Los permisos | [ADR-0006](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0006-pharmacy-edits-everyone-reads.md) y el [modelo de amenazas](https://github.com/APS-Conecta/farmacia/blob/main/docs/threat-model.md) |
| Los filtros de la lista | [ADR-0007](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0007-dropdown-filters-over-one-dataset-replace-the-lentes.md) |

### Lo que se rompe con facilidad

- **Un campo nuevo en el medicamento.** Pasa por muchas partes: la migración, `lib/Db/Medication.php`, `MedicationService`, las columnas de `CsvReader` y `CsvWriter`, `ImportService`, el `@return` de `ApiController` (y después `make openapi`), la lista `SERVED` de `ApiContractTest` y, en `src/`, `payload.js`, `import.js`, `print.js`, `MedicationList.vue`, `MedicationDetail.vue` e `ImportPage.vue`, que nombra las columnas de la planilla. Un campo sin columna no viaja en la planilla, y la importación deja su valor guardado como está.
- **La revisión y la aplicación de una planilla.** Las dos calculan lo que se guardará con `ImportService::derivedInput()`. Si una deja de usarlo, la revisión promete algo distinto de lo que se escribe.
- **La hora del último cambio.** `MedicationMapper` hace que cada escritura suba `updated_at` al menos un segundo. El formulario lo compara para no pisar el cambio de otra persona. Una escritura directa en la tabla rompe esa protección.
- **El lote que escribió por última vez.** «Deshacer» deja como está un medicamento cuyo `last_batch_id` ya no es el del lote. También lo mantiene `MedicationMapper`.
- **Las transacciones anidadas.** Un `rollBack()` interior revierte también la exterior. `ApplyRollbackTest` lo comprueba.
- **Los nombres de categorías y canales.** El `slug` no cambia al renombrarlos, y la planilla se compara con el `slug`. Tras un cambio de nombre, una planilla exportada vuelve con problemas en esas filas.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/farmacia`.

## Deuda técnica y límites

- Un cambio en el formulario o por la API rige de inmediato, sin una segunda revisión ([modelo de amenazas](https://github.com/APS-Conecta/farmacia/blob/main/docs/threat-model.md)).
- Los dos grupos que editan están fijos en el código ([ADR-0006](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0006-pharmacy-edits-everyone-reads.md)).
- La API no detecta que otra persona cambió el medicamento entre la lectura y el `PUT`: queda la última escritura.
- El historial de cambios dura lo que dura `nextcloud.log` ([ADR-0005](https://github.com/APS-Conecta/farmacia/blob/main/docs/adr/0005-an-audited-action-leaves-one-line-in-nextcloud-log.md)), y una importación aplicada con `occ` no deja línea en él.
- La página carga la lista completa: está pensada para cientos de medicamentos.
- Una restricción que contiene «|» no sobrevive a exportar e importar: su fila vuelve con problemas.

Su comando `occ` y sus rutas:

```{include} ../_generated/attach/farmacia.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/farmacia>
```

## Preparar el entorno

Necesitas Git, Docker con Compose, GNU Make y Node.js en una versión de `engines` en `package.json`. PHP corre dentro de los contenedores.

1. Crea una carpeta para el repositorio y su vecino `aps-common`, y entra en ella: `mkdir aps && cd aps`.
2. Clona el repositorio: `git clone https://github.com/APS-Conecta/farmacia.git`.
3. Entra en su carpeta: `cd farmacia`.
4. Activa la revisión que impide subir archivos secretos: `git config core.hooksPath .githooks`.
5. Sigue los pasos de {doc}`/_generated/inicio-rapido/farmacia`, que vienen del `README`.

La instancia de desarrollo empieza sin medicamentos. Para tener datos de ejemplo, levántala con `make instance-up` e importa la planilla de las pruebas:

```console
make instance-occ CMD="farmacia:import custom_apps/farmacia/tests/fixtures/planilla.csv --apply"
```

Entra una fila. Las otras cuatro quedan con problemas, porque nombran canales de abastece que aún no existen, y el lote se puede abrir en «Lotes recientes».

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Lleva el cambio a la instancia, según la tabla que sigue.
5. Corrige el estilo de JavaScript y PHP: `make format`.
6. Anota el cambio en `changelog.d/<incidencia>.md`, en inglés, bajo su título: `### Added`, `### Changed`, `### Fixed` o `### Removed`.

La instancia lee los archivos de tu clon:

| Si cambiaste | Haz |
|---|---|
| `src/` | `npm run build` y recarga la página. Con `npm run watch` se compila al guardar. |
| `appinfo/routes.php` | `make instance-up` otra vez. Reinicia los procesos web, que guardan las rutas durante una hora. |
| `lib/Migration/` | `make instance-clean` y `make instance-up`. Borra los datos de la instancia y la crea con la migración nueva. |
| `lib/Controller/ApiController.php` | `make openapi`, con la instancia levantada, para regenerar `openapi.json`. |

Tres partes del repositorio se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `vendor/aps/common/src/`, `src/aps/` y `tests/stubs/OC/Hooks/Emitter.php`, copias de aps-common | `make aps-sync` |
| `openapi.json` | `make openapi` |
| `js/`, los bundles, que no se versionan | `npm run build` |

Los textos que lee una persona se escriben en español y en «tú», directamente en el código, sin `t()` ni `$l->t()`.

Los datos iniciales van en `lib/Migration/EnsureSeedData.php`, no en el `postSchemaChange` de una migración, que no corre en la primera instalación. Ese paso solo escribe en una tabla vacía.

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| La interfaz | `src/*.test.js` y `src/components/*.test.js`, con Vitest |
| Una regla de PHP que no necesita la base de datos | `tests/unit/` |
| La base de datos, la importación, los permisos o dos escrituras a la vez | `tests/integration/`, contra la instancia |
| Una respuesta de la API | `scripts/smoke.sh`, contra la instancia |

1. Corre las pruebas de la interfaz: `npm test`. Para un solo archivo: `npx vitest run src/filters.test.js`.
2. Corre el estilo y las pruebas unitarias de PHP: `make test`.
3. Compila la interfaz: `npm run build`.
4. Levanta la instancia: `make instance-up`.
5. Revisa el cableado y que `openapi.json` esté al día: `make smoke`.
6. Corre la integración: `make integration`.
7. Elimina la instancia y sus datos: `make instance-clean`.

El paso 2 instala las dependencias de PHP en `vendor/`, que también usa la integración. Si corres solo la integración, instálalas antes con `make deps`.

La integración necesita una lista sin medicamentos. Si cargaste datos de ejemplo, corre antes `make instance-clean` y `make instance-up`.

Para una sola clase de integración:

```console
docker compose -f compose.dev.yaml exec --user www-data -w /var/www/html/custom_apps/farmacia nextcloud php vendor/bin/phpunit --configuration phpunit.integration.xml --filter ApplyRollbackTest
```

Con `--configuration phpunit.xml`, la misma orden corre una clase de `tests/unit/`.

Cada pull request repite estas suites y las comprobaciones de estilo en [`ci.yml`](https://github.com/APS-Conecta/farmacia/blob/main/.github/workflows/ci.yml), y empaqueta la aplicación en [`release.yml`](https://github.com/APS-Conecta/farmacia/blob/main/.github/workflows/release.yml). Las reglas para agentes y el uso del «tú» se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/farmacia/blob/main/.github/workflows/aps-agent-rules.yml) y [`aps-voice-check.yml`](https://github.com/APS-Conecta/farmacia/blob/main/.github/workflows/aps-voice-check.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/farmacia#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Pasa las notas de `changelog.d/` a la sección de la versión nueva en `CHANGELOG.md`, y borra esos archivos.
2. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
3. Escribe la versión nueva en `appinfo/info.xml`.
4. Escribe la misma versión en `package.json` y `package-lock.json`: `npm version <versión> --no-git-tag-version`.
5. Con la instancia levantada, regenera `openapi.json`: `make openapi`.
6. Fusiona el pull request con esos cambios.
7. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
8. Crea la etiqueta: `git tag v<versión>`.
9. Súbela: `git push origin v<versión>`.
10. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
11. Comprueba los archivos publicados: `gh release view -R APS-Conecta/farmacia`. Son `farmacia.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
12. Agrega la versión a {doc}`/proyecto/novedades/farmacia`, en este sitio.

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
| Una ruta de Farmacia que existe en `appinfo/routes.php` responde 404 | Los procesos web guardan las rutas anteriores. Corre `make instance-up` otra vez. |
| «aps-common not found at …» | Falta el repositorio vecino. Clónalo junto a `farmacia`, como dice «Preparar el entorno». |
| «Si este mensaje no desaparece, la aplicación no pudo cargar: avisa al administrador.» | Falta la interfaz compilada. Corre `npm run build`. |
| La instancia quedó en mal estado | Corre `make instance-clean` y `make instance-up`. |

Para consultar la instancia con `occ`, usa `make instance-occ CMD="app:list"`.
