---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [farmacia]
resumen: "Contratos de farmacia: diseño, permisos, superficie OCS, importación Excel o CSV por etapas, errores, invariantes, fallos y deuda técnica."
---
# farmacia

## Propósito y diseño

Farmacia es la aplicación del vademécum del CESFAM: la lista de medicamentos con su cobertura y su información de seguridad clínica, sin datos de pacientes y sin stock. Es una app de Nextcloud 34 para PHP 8.2 a 8.5, con licencia AGPL-3.0-or-later. El uso diario está en {doc}`/usuario/farmacia`.

APS Conecta Gestión la ofrece como aplicación opcional del asistente, desactivada por omisión: quien la elige recibe la versión que trae la imagen de la suite, sin contactar la tienda de aplicaciones; `main` sigue siendo el tronco de desarrollo (ADR-0005). La fase de aplicaciones la habilita sin restricción de grupos: toda cuenta del establecimiento la ve. La aplicación no tiene ajustes; sus datos de instancia editables son tres vocabularios (categorías, canales de abastece y niveles de lactancia), que se editan en la propia aplicación.

| Decisión | Registro en el repositorio | Consecuencia de diseño |
|---|---|---|
| La planilla es una proyección, no el dato | `docs/adr/0001-the-planilla-is-a-projection-not-the-data.md` | La base de datos es la fuente de verdad. La exportación es la lista activa completa y la importación etapa y juzga cada fila antes de escribir. Una importación retira o restaura solo lo que una persona marca. |
| Desplegables sobre un solo conjunto | `docs/adr/0007-dropdown-filters-over-one-dataset-replace-the-lentes.md` | Los filtros son funciones puras en el navegador sobre una sola lista, uno por desplegable y combinables; vacío significa «sin dato». La API OCS filtra por su cuenta en el servidor. |
| Farmacia edita, todos leen | `docs/adr/0006-pharmacy-edits-everyone-reads.md` | Un solo middleware, `EditorsOnly`, protege cada escritura, la importación completa y la exportación: integrantes de `role-jefe-farmacia` y `role-quimico-farmaceutico` y administradores. |
| Retirar y restaurar son lógicos | `docs/adr/0003-retirar-and-restaurar-are-logical-nothing-is-deleted.md` | `DELETE /medications/{id}` marca `retired`; nada se borra, y una importación restaura un registro retirado solo si una persona lo marca. |
| La lista es un vademécum, no un stock | `docs/adr/0004-the-arsenal-is-a-vademecum-not-a-stock.md` | `farmacia_medication` no tiene columnas de cantidad ni vencimiento; «Sin disponibilidad» es una marca con su fecha. Convertirla en un sistema de stock exige una migración con su propio ADR. |
| Una acción auditada deja una línea en `nextcloud.log` | `docs/adr/0005-an-audited-action-leaves-one-line-in-nextcloud-log.md` | Alta, edición, retiro, restauración y marca de disponibilidad desde la aplicación; alta, edición y lectura de un medicamento por OCS; y aplicación y reversión de un lote: cada una escribe una línea `FARMACIA_AUDIT` por el logger de la aplicación, en nivel `warning`, el más bajo que conserva una instancia con el `loglevel` 2 predeterminado. |

Hay una sola vía de escritura: el formulario, la API OCS y un lote aplicado escriben a través de `MedicationService`, de modo que ninguna puerta puede discrepar sobre qué es un registro. La carga desde el navegador y el comando occ `farmacia:import` terminan en el mismo `ImportService`; un `.xlsx` y un CSV dan las mismas filas de celdas, y el `.xlsx` se lee y escribe con `XlsxReader` y `XlsxWriter` de {doc}`aps-common <aps-common>`. La impresión la arma el navegador, con las hojas a tamaño real y sin biblioteca PDF. La planilla lleva etiquetas que se pliegan a slugs con `Text` de aps-common, y el contrato OCS lleva ids. El servidor, en `Access`, decide quién edita, y la página recibe ese dato para no ofrecer lo que rechazaría; a quien solo lee no le llegan registros retirados. Las categorías y los canales se direccionan por slug, porque el slug sobrevive a un cambio de nombre; los niveles de lactancia, por su id.

Las 16 categorías terapéuticas se siembran en el paso de reparación `EnsureSeedData`, registrado para la instalación y para después de cada migración: el `postSchemaChange` de una migración no corre en la primera habilitación. El paso solo escribe en una tabla vacía, así que una categoría renombrada o quitada no reaparece. Los niveles «Evitar», «Precaución» y «Compatible» se siembran en el mismo paso, una sola vez y solo en una tabla vacía. `farmacia_abastece` empieza vacía, porque los canales de abastece son configuración de cada establecimiento (ADR-0009).

El esquema son nueve tablas: `farmacia_medication`, `farmacia_category`, `farmacia_breastfeeding`, `farmacia_abastece`, `farmacia_medication_abastece`, `farmacia_medication_ges`, `farmacia_medication_restriction`, `farmacia_import` y `farmacia_import_row`.

## Contratos de componentes y API

Las rutas internas de `appinfo/routes.php`, el comando occ, los ajustes y los trabajos en segundo plano se generan al compilar desde `appinfo/`:

```{include} ../_generated/attach/farmacia.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/farmacia>
```

**Rutas internas.** Responden JSON. Toda ruta salvo `GET /` es para editores: a otra cuenta responden 403 con `{"message": "<frase en español>"}`. Una solicitud entendida y rechazada responde 422 con `{"message": …}`, y un registro inexistente, 404 con `{"message": "no existe"}`. Las escrituras llevan protección CSRF; `GET /export` y `GET /export/template` la omiten, porque una descarga por navegación no envía el token. Cada escritura de vocabulario responde con la lista completa, no con la fila cambiada. `POST /import` recibe el archivo `.xlsx` o CSV en el campo `file` y rechaza más de 8 MiB antes de leerlo; el lector de Excel tiene además los topes que describe {doc}`aps-common <aps-common>`. `PUT /import/rows/{id}` corrige una fila entera, y `POST /import/{id}/apply` recibe los medicamentos por retirar (`retire`, con los que la revisión mostró en `shown`), las filas por restaurar (`restore`) y, por cada fila que cambia o restaura un medicamento, la marca `mark` que entregó la revisión (`marks`).

**Superficie OCS.** Se registra por atributo en `ApiController`, no en `appinfo/routes.php`. Su contrato es el archivo `openapi.json` del repositorio, que `scripts/openapi.sh` genera desde el controlador; no se edita a mano.

| Verbo | Ruta bajo `/ocs/v2.php/apps/farmacia` | Parámetros | Respuestas | Límite por usuario |
|---|---|---|---|---|
| `GET` | `/api/v1/medicamentos` | `search`, `categoria` (slug), `gestacion` (`A`–`X`), `renal_ajuste` (`1` o `0`) | 200, 400, 404 | 120 por minuto |
| `GET` | `/api/v1/medicamentos/{id}` | — | 200, 404 | 120 por minuto |
| `POST` | `/api/v1/medicamentos` | payload completo | 201, 403, 422 | 20 por minuto |
| `PUT` | `/api/v1/medicamentos/{id}` | payload parcial | 200, 403, 404, 422 | 20 por minuto |

- **Encabezado.** `OCS-APIRequest: true` es obligatorio: sin él, Nextcloud responde 412 antes de que corra el controlador. El encabezado es la protección CSRF de la API, así que `POST` y `PUT` no llevan `#[NoCSRFRequired]`.
- **Filtros.** Un parámetro omitido y uno vacío significan lo mismo: no se preguntó. `search` compara el texto plegado contra producto, fármaco (DCI), código, la etiqueta de la categoría, indicación y programa, igual que la búsqueda de la interfaz. Un slug de `categoria` desconocido responde 404.
- **Lectura de un retirado.** `GET /api/v1/medicamentos/{id}` responde un registro retirado con `retired: true`, no con 404.
- **Codificación de escrituras.** Los parámetros viajan como formulario o en la cadena de consulta; las listas viajan como claves repetidas (`ges[]=…`).
- **Escritura parcial.** En `PUT`, una clave ausente deja el campo como está. En `POST`, `codigo`, `producto` y `categoryId` son obligatorios. `mg` y `unit` van juntos: uno sin el otro responde 422, y «µg» y «cc» se guardan como «mcg» y «mL».
- **Permisos.** Las lecturas están abiertas a toda cuenta, registros retirados por id incluidos; las escrituras son de editores.
- **Idempotencia.** El contrato no define claves de idempotencia. El índice único `farm_med_codigo_idx` hace que un `POST` repetido con el mismo código responda 422 con «El código «…» ya existe.».
- **Sin revisión.** Las escrituras OCS cambian el medicamento directamente, sin la revisión por etapas de la importación.

El payload es el mismo que renderiza la interfaz: las 25 claves de `Medication::toClient()` más las tres listas hijas.

| Claves | Tipo |
|---|---|
| `id`, `categoryId` | entero |
| `breastfeedingLevelId` | entero o `null` |
| `codigo`, `producto` | texto, obligatorio |
| `farmaco`, `mg`, `unit`, `presentacion`, `programa`, `indicacion`, `dosificacion`, `precauciones`, `observaciones`, `ajusteRenal`, `pregnancyNote`, `breastfeedingLevel`, `breastfeedingNote`, `updatedBy` | texto o `null`; `breastfeedingLevel` es el nombre del nivel y `updatedBy` el nombre visible de la cuenta |
| `trazador`, `riesgoColinergicoAm`, `retired` | booleano |
| `fdaEmbarazo` | `A`, `B`, `C`, `D`, `X` o `null` (sin dato, no lo mismo que segura) |
| `updatedAt`, `unavailableSince` | `Y-m-d H:i:s` o `null` |
| `ges`, `restricciones`, `abastece` | listas: números de problema GES, textos libres e ids de canal |

## Transiciones de estado

**Lote de importación** (`farmacia_import`). Tiene tres estados; una reversión es un lote nuevo que nace aplicado.

```text
POST /import · occ farmacia:import
            │
            ▼
         staged ◀── PUT /import/rows/{id} (corregir una fila)
          │   │
          │   └── POST /import/{id}/discard ──▶ discarded
          │
          │  POST /import/{id}/apply · --apply
          ▼
        applied ── POST /import/{id}/revert ──▶ lote nuevo: applied, reverts_id = id
```

| Transición | Guarda | Efectos |
|---|---|---|
| → `staged` | El archivo tiene encabezado con la columna «Código» y al menos una fila. | El lote y sus filas se insertan en una transacción, con el SHA-256 del archivo, el actor y los contadores por disposición. Ninguna tabla de medicamentos cambia. |
| `staged`, corrección de fila | Lote `staged`. | Reemplaza las celdas de la fila y la juzga de nuevo, igual que a una carga, junto con las filas que comparten su código. |
| `staged` → `applied` | Lote `staged`; alguna fila crea o actualiza, o hay algo marcado para retirar o restaurar. | Cada fila `create` o `update` sin problemas escribe por `MedicationService` dentro de una transacción; las filas con problemas quedan fuera. Los marcados se retiran o se restauran con los valores de la planilla y quedan registrados en el lote; si un marcado cambió desde la revisión, o si hay marcados para retirar y otro medicamento pasó a faltar en la planilla, no se aplica nada. Tampoco se aplica nada si el medicamento de una fila que lo cambia o lo restaura se editó después de la revisión, o si falta su `mark`; `occ farmacia:import --apply` revisa y aplica en una sola ejecución y no compara marcas. Cada escritura sobre un registro existente guarda su imagen previa; los contadores se recalculan desde las filas recorridas; se marca `applied_at`. |
| `staged` → `discarded` | Lote `staged`. | El lote se cierra. Las filas quedan como registro de lo rechazado, y `correct()` y `apply()` rechazan un lote que ya no está en revisión. |
| `applied` → lote de reversión | Lote `applied`; no es una reversión; ningún lote lo revirtió antes. | Crea un lote `applied` con `reverts_id`. Lo creado se retira, lo actualizado recibe su imagen previa completa, lo retirado se restaura y lo restaurado vuelve a sus valores y se retira de nuevo; un medicamento cuya última escritura no es de ese lote (`last_batch_id`) queda como está y se cuenta como omitido. |

**Fila de importación** (`farmacia_import_row`). Lleva dos ejes. `status` es el triaje de la revisión (`staged`, `unresolved-vocabulary`, `invalid`) y `disposition` es lo que haría la aplicación hoy; una fila con `status` distinto de `staged` no entra. `before_values` queda en `null` mientras el lote está en revisión y se captura al aplicar.

| `disposition` | Condición |
|---|---|
| `create` | Ningún medicamento almacenado tiene el código. |
| `update` | Un medicamento activo tiene el código y la fila lo cambiaría; es provisional mientras la fila tenga problemas. |
| `unchanged` | Un medicamento activo tiene el código y la fila derivada coincide con él. |
| `skipped` | El medicamento con ese código está retirado: solo se restaura si la persona marca la fila. |
| `restore` | La fila de un retirado que la aplicación restauró; solo existe en un lote aplicado. |
| `duplicate` | La planilla repite el código; la primera fila es la dueña y la nota nombra su línea. |
| `unsupported` | La fila no se puede leer como medicamento; su `status` es `invalid` y la nota nombra la celda. |

**Medicamento.** Tiene dos estados, activo y retirado. `retire()` rechaza un registro ya retirado, `restore()` rechaza uno activo y `update()` rechaza uno retirado con «El registro está retirado. …», que pide restaurarlo antes de editarlo.

## Taxonomía de errores

| Código | Significado | Reintento | Remedio del cliente |
|---|---|---|---|
| 403 `{message}` | La cuenta no edita. | No. | Pedir un grupo de cargo de farmacia. |
| 422 `{message}` | Solicitud entendida y rechazada: validación, guarda de estado o guarda de uso de un vocabulario. | Repetirla igual devuelve lo mismo. | Corregir lo que nombra la frase. |
| 404 | El medicamento, el lote, la fila o el slug no existe. | No. | Releer la lista. |
| 400 (OCS) | Consulta ininteligible: `search` que no es UTF-8 válido, `gestacion` fuera de `A`–`X`, o `renal_ajuste` distinto de `0` y `1`. | No. | Corregir el parámetro. |
| 412 (OCS) | Falta el encabezado `OCS-APIRequest: true`. | Sí, con el encabezado. | Enviar el encabezado. |

- **Rechazo al aplicar.** Nombra la línea de la planilla («La línea N no se pudo aplicar: …»); la transacción se revierte entera y el lote sigue `staged`. Si un medicamento que el lote cambia, o uno marcado para retirar o restaurar, cambió desde la revisión, o si hay marcados para retirar y otro medicamento pasó a faltar en la planilla, tampoco se aplica nada y el mensaje dice cuáles.
- **Código desaparecido.** Si el código de una fila `update` dejó de existir entre la revisión y la aplicación, la aplicación se rechaza con la instrucción de importar la planilla de nuevo.
- **Reversión parcial.** La reversión no aborta por un registro que no puede restaurar (por ejemplo, una categoría quitada después de aplicar): lo deja como está y lo cuenta.
- **Frases en la interfaz.** Cuando el servidor responde con `message`, la interfaz muestra esa frase; sin respuesta, muestra una frase propia que termina en «Revisa la conexión e inténtalo de nuevo.». La consola registra una etiqueta estable, el mensaje y el estado HTTP, nunca el cuerpo de la solicitud.

## Concurrencia e invariantes

- **Etapa atómica.** El lote y sus filas se insertan en una sola transacción: no existe un lote sin filas ni filas sin lote.
- **Aplicación atómica.** Una transacción cubre todo el recorrido: si la fila 300 falla, no entra ninguna. Las transacciones anidadas de `MedicationService` no abren puntos de guardado en Nextcloud 34 (DBAL 3, con los puntos de guardado desactivados): el `commit()` anidado no hace nada y el `rollBack()` anidado marca la conexión para revertir, de modo que gana el `rollBack()` externo. `ApplyRollbackTest` fija este comportamiento.
- **Imagen previa.** Se lee dentro de la misma transacción que va a escribir: el guardado de un colega entre medio queda en la imagen y no debajo de ella.
- **Predicción igual a escritura.** `ImportService::derivedInput()` se declara una vez y la usan las dos fases: una fila `unchanged` se aplica sin escribir el medicamento, que conserva el `last_batch_id` de un lote anterior, y la reversión de ese lote no lo omite.
- **Disposición viva.** Cada corrección recalcula la disposición contra el registro tal como está en ese momento: un medicamento retirado entre la carga y la corrección se lee `skipped`.
- **Integridad referencial en el servicio.** El esquema no tiene claves foráneas. Quitar una palabra de vocabulario cuenta sus usos, retirados incluidos, y borra dentro de una sola transacción.
- **Unicidad por índice.** Los slugs, `codigo`, los pares medicamento–GES y medicamento–canal, y el par lote–línea tienen índices únicos. Una colisión de slug o de código se traduce a una frase que nombra lo que escribió la persona; las listas hijas se deduplican antes de insertar. Solo los vocabularios agregan una comprobación previa, porque la importación encuentra una palabra por el plegado de su etiqueta: al agregar y al renombrar, `VocabularyService::refuseIfNameTaken()` rechaza una etiqueta cuyo plegado coincide con el slug de otra palabra o con el plegado de su etiqueta, algo que el índice no ve. La comprobación corre después de `lockVocabulary()`, que bloquea las filas del vocabulario: un agregado o un renombre concurrente espera al anterior y ve su palabra. Dos agregados sobre un vocabulario vacío no tienen fila que bloquear, y ahí solo queda el índice.
- **Última escritura.** El formulario envía en `openedAt` el `updatedAt` con que se abrió, y `MedicationService::update()` rechaza el guardado con 422 si el registro tiene otro. Dos escrituras de un medicamento no comparten hora: `MedicationMapper` sube `updated_at` al menos un segundo sobre el valor guardado. El `PUT` de la API OCS no envía `openedAt`: dos escrituras concurrentes por OCS se resuelven por orden de llegada.
- **Sincronización entre pestañas.** Es una recarga completa al volver a la ventana, sin sondeo ni rutas nuevas. No se recarga mientras hay una ficha, la página de importación, una exportación, una vista de impresión o una página de configuración abierta, ni mientras falta una respuesta. Después de aplicar o deshacer un lote, la página vuelve a pedir las listas sin recargarse.
- **Orden de rutas.** `/import/batches` se declara antes de `/import/{id}`, y ninguna ruta `GET` de medicamentos recibe un `{id}`: `/medications/retired` no se confunde con un id.

## Dominios de fallo

- **La instancia.** Farmacia corre dentro de la instancia de Nextcloud y guarda sus tablas en su base de datos: cae con ella. La plataforma es dueña de la autenticación, las sesiones y los tokens CSRF.
- **Sin dependencias propias.** La instalación no necesita red, y la aplicación no declara trabajos en segundo plano ({doc}`referencia generada </_generated/referencia/farmacia>`): no hay cola ni servicio aparte que pueda fallar solo.
- **Caché de rutas.** Después de `occ app:enable`, los procesos del servidor web guardan en APCu las rutas y el estado de la app durante una hora: todas las rutas responden 404 hasta reiniciarlos.
- **Importación.** El radio de un fallo es un lote: un fallo al aplicar no deja filas escritas, y un fallo al revertir una fila no detiene las demás.
- **Integridad clínica.** El activo que protege la aplicación es la integridad de los datos de seguridad clínica: una categoría FDA, un ajuste renal o una restricción alterados que un clínico luego confía. Solo los editores los cambian (ADR-0006). Los textos almacenados se muestran con el escape de Vue; `src/` no usa `v-html`.
- **Exportación.** Es solo para editores y no deja registro de descargas, porque la aplicación no guarda datos de pacientes.

## Deuda técnica y límites

- **Sin segunda revisión.** Un cambio de un editor en el formulario o por OCS rige de inmediato; queda solo la línea de auditoría.
- **Sin ajuste de permisos.** Los dos grupos están fijos en el código: no hay ajuste ni delegación; quien administra esos grupos decide quién edita.
- **Escrituras directas.** El formulario y la API OCS cambian un medicamento sin paso de revisión.
- **Auditoría en el registro de la plataforma.** El lote existe para reabrir y deshacer una revisión. El registro guarda la cuenta del último cambio, pero no un historial: quién cambió qué y cuándo queda solo en la línea `FARMACIA_AUDIT` de `nextcloud.log`: la acción, el uid de quien la hizo, el `medication_id` y el código (o el `batch_id`), la IP remota y la hora UTC. Hasta v0.16.0 la etiqueta era `HIPAA_AUDIT`, y esas líneas siguen en el registro: una búsqueda o una alerta debe buscar las dos. Esa línea dura lo que dura `nextcloud.log`, que rota a los 10 MiB (`log_rotate_size`, que fija la suite) en un único archivo `.1`: una carga sostenida de lecturas OCS puede sacar las líneas antiguas en días, y conservarlas más exige enviar el registro de la plataforma a otro sistema. Estas acciones rutinarias aparecen como advertencias en el registro que ve la administración y en cualquier alerta que dependa de ellas.
- **Cómo distingue la reversión un medicamento editado.** `last_batch_id` guarda el lote cuya aplicación hizo la última escritura del medicamento, o 0 si la hizo otra cosa: el formulario, la API OCS o una reversión. `ApplyService::touchedSince()` omite el medicamento cuyo `last_batch_id` no es el lote que se revierte, sin mirar la hora. Queda un límite: un medicamento sin escrituras desde la actualización a la 0.17.1, que agregó la columna, la tiene en `null` y se distingue por sus fechas. Se omite si `updated_at` es posterior al `applied_at` del lote; como las columnas guardan segundos enteros, una edición hecha en el mismo segundo que esa aplicación se lee como intacta.
- **Deshacer un deshacer.** Se rechaza; la salida es importar la planilla de nuevo.
- **Lotes recientes.** `ImportBatchMapper::findRecent()` devuelve los 25 lotes más recientes; es el camino de vuelta a un lote, no un historial.
- **Escala.** La búsqueda es una subcadena sobre texto plegado, sin ranking, y la lista completa viaja como estado inicial de la página: el techo asumido es un vademécum de cientos de filas.
- **Separadores.** El lector CSV distingue solo punto y coma y coma; un archivo separado por tabuladores se rechaza por no tener la columna Código.
- **Límites de Excel.** Se lee la primera hoja y una celda con error cuenta como vacía. El lector no dice si una celda es número, así que un «Mg» con la forma de «3.125» queda con problemas hasta que se escriba cuál es, salvo que coincida con el valor ya guardado.
- **Ida y vuelta.** Una celda que empieza de verdad con «'=» no sobrevive a la exportación y la reimportación. Una restricción guardada que contiene «|» tampoco: la etapa marca esa fila con problemas. Una categoría o un canal renombrado tampoco: la exportación escribe el nombre nuevo, que ya no coincide con el slug conservado, y la fila queda con problemas.
- **Idioma.** La interfaz escribe sus textos como literales en español, sin `t()` ni catálogo de traducción.
- **Nombre de ruta.** `farmacia.medication.destroy` retira, no destruye; el nombre se conserva porque la ruta es contrato público.
- **Semilla.** Las 16 categorías sembradas tienen huecos conocidos, como la falta de una categoría oftálmica; se corrigen editando el vocabulario, no el código.
- **Versión instalada.** La suite trae la release firmada que fija `aps/pins.json` de gestion-aio. Los cambios visibles se registran en {doc}`/proyecto/novedades/farmacia`.
