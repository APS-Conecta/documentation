---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [recursos-humanos]
perfil: Desarrolladores
version: Recursos Humanos 0.4.0
resumen: "Desarrollo de Recursos Humanos: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# recursos-humanos

Recursos Humanos es el registro oficial del feriado legal, los días administrativos y los demás permisos del personal, según la Ley 19.378.
Una persona pide sus días, su jefatura directa decide y Recursos Humanos registra: solo entonces cambia el saldo.

Esta página describe la versión 0.4.0. Al escribirla, la rama `main` agregaba estos cambios sin publicar:

- La vista previa de «Carga inicial» nombra la jefatura que cambia.
- Cada tarea en segundo plano vuelve a leer los días feriados.
- La descarga de la planilla de respaldo termina completa aunque la aplicación la vuelva a escribir mientras tanto.
- La instancia desechable usa el puerto 8086, y `make` escribe en el clon a nombre de quien lo ejecuta.
- Para publicar, la versión necesita su sección en `NOVEDADES.md`.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 para PHP 8.2 a 8.5, bajo AGPL-3.0-or-later. En la suite es opcional y está desactivada por omisión. El glosario del dominio, con el nombre de cada cosa en el código y en la pantalla, es [`CONTEXT.md`](https://github.com/APS-Conecta/recursos-humanos/blob/main/CONTEXT.md).

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Interfaz | `src/` | Una página en Vue. La lista `PAGES` de `src/App.vue` dice qué rol ve cada vista. |
| API OCS | `lib/Controller/ApiController.php` | La usan la interfaz y otros sistemas. Su contrato es [`openapi.json`](https://github.com/APS-Conecta/recursos-humanos/blob/main/openapi.json). |
| Permisos | `lib/Access/`, `lib/Requests/Deciders.php` | `Access` lee los roles de los grupos. `Deciders` dice quién decide las solicitudes de una persona. |
| Fichas | `lib/People/` | La ficha de cada cuenta y sus correcciones. |
| Solicitudes | `lib/Requests/` | Revisan, guardan y mueven cada solicitud, desde que se pide hasta que se registra o se anula. |
| Saldos | `lib/Ledger/` | `Ledger` escribe y suma los movimientos. `Grants` concede los días, `YearClose` cierra el año y `Recount` recalcula. |
| Normas y días hábiles | `lib/RuleBook/`, `lib/WorkingDays/`, `seeds/` | Las cifras de la ley y los días feriados, que llegan como datos. |
| Documentos | `lib/RecordSheet/`, `lib/Receipts/`, `lib/Statements/` | La planilla de respaldo y la carga inicial, el comprobante y la cartola. |
| Trabajos y órdenes | `lib/BackgroundJob/`, `lib/Command/` | Lo que la aplicación hace sola, y las órdenes `occ` que lo hacen de inmediato. |

El comentario que abre cada clase enumera sus reglas: léelo antes de cambiarla. Las más largas son `Requests.php` y `People.php`.

### Cómo cambia un saldo

Un saldo es la suma de **movimientos** fechados. Al registrar una solicitud, `Requests` entrega a `Ledger` un movimiento por cada año que toca. `Ledger` lo escribe, emite un evento y pone en cola la planilla de respaldo.

Las cifras de la ley son **versiones de la norma**, cada una con la fecha desde la que rige.

### Los datos personales

La aplicación guarda la ficha, las solicitudes con su firma escrita y los movimientos de cada persona. No guarda su RUT; de una licencia médica guarda solo las fechas, nunca el diagnóstico ni el documento.
Leen una ficha la propia persona, su jefatura directa o quien la subroga, Recursos Humanos y los grupos con vista general. Para todos los demás, la API responde que no existe.

{doc}`/administracion/recursos-humanos` dice qué contiene cada tabla, qué lee cada rol y cómo se configura la aplicación.

### La API para otros sistemas

Un sistema externo entra con una {nc-ref}`contraseña de aplicación <managing_devices>` y tiene los permisos de esa cuenta. Envía siempre la cabecera `OCS-APIRequest: true`.
En cada operación, una cuenta puede hacer 120 lecturas o 30 escrituras por minuto. Un rechazo responde 403, 404 o 422, y `message` lleva el motivo que muestra la pantalla.

La versión 1 solo crece. Un cambio que rompe se publica como versión 2, y la 1 sigue funcionando al menos 12 meses. Los eventos que recibe otro sistema están en {ref}`recursos-humanos-eventos`.

### Antes de cambiar un área, lee su decisión

| Si cambias | Lee |
|---|---|
| Cómo se calcula, se corrige o se cierra un saldo | [ADR-0001](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0001-balances-are-the-sum-of-dated-movements.md) |
| Una cifra de la ley o un permiso local | [ADR-0002](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0002-legal-rules-are-dated-versions-shipped-in-updates.md) y las [reglas con sus fuentes](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/research/aps-hr-law.md) |
| La planilla de respaldo o la carga inicial | [ADR-0003](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0003-the-record-sheet-is-a-copy.md) |
| Lo que «IA» puede leer | [ADR-0004](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0004-ia-never-reads-recursos-humanos-data.md) |
| El rechazo del feriado legal, una licencia médica, los turnos o la subrogación | [ADR-0005](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0005-two-establishment-rules-depart-from-ley-19378.md) |
| Cómo se identifica a una persona | [ADR-0007](https://github.com/APS-Conecta/recursos-humanos/blob/main/docs/adr/0007-the-account-is-the-person-key.md) |

### Lo que se rompe con facilidad

- **Una ruta nueva.** Queda abierta a toda cuenta: ningún filtro común la protege. Quien rechaza es el servicio que llama, con `Access` o `Deciders`. Escribe una prueba con una cuenta que no debe poder.
- **Una salida nueva de datos.** Fuera de la persona y de Recursos Humanos, una licencia médica se lee «Ausente», solo con sus fechas. `Requests`, `Events`, `RecordSheet` y el calendario lo cuidan por separado.
- **Un movimiento escrito sin `Ledger`.** Se salta el año cerrado, el evento y la planilla de respaldo.
- **Una versión de la norma ya publicada.** Cambiar su cifra o su fecha en `seeds/rule-versions.json` no llega a una instalación existente, que solo toma sus textos. Agrega otra versión.
- **Lo que una clase guarda en memoria.** Un mismo proceso corre muchos trabajos en segundo plano: debe olvidarlo entre uno y otro, como `RuleBook` con `FilesystemTornDownEvent`.
- **La fecha de hoy.** Es la de Chile, no la del servidor: usa `Day::today()`.
- **Las clases internas de {vendor}`Nextcloud`.** `TeamFolder` usa una para la carpeta de equipo y `OutOfOffice`, otra para la respuesta de ausencia, porque no hay interfaz pública. El calendario «Ausencias del personal» (`AbsencesCalendar` y `CalendarPlugin`) usa otras, de la aplicación `dav`. Una versión nueva de la plataforma puede cambiarlas: `RecordSheetTest`, `OutOfOfficeTest` y `AbsencesCalendarTest` lo detectan.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/recursos-humanos`.

## Deuda técnica y límites

- Las solicitudes del Director/a se deciden fuera de la aplicación.
- La interfaz no tiene pruebas automáticas, solo la revisión de estilo.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/recursos-humanos.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/recursos-humanos>
```

## Preparar el entorno

Necesitas Git, Docker con Compose, GNU Make y Node.js en una versión de `engines` en `package.json`. PHP corre dentro de los contenedores.

1. Crea una carpeta para el repositorio y su vecino `aps-common`, y entra en ella: `mkdir aps && cd aps`.
2. Clona el repositorio: `git clone https://github.com/APS-Conecta/recursos-humanos.git`.
3. Entra en su carpeta: `cd recursos-humanos`.
4. Sigue los pasos de {doc}`/_generated/inicio-rapido/recursos-humanos`, que vienen del `README`. La batería, `make test-seam`, tarda entre 20 y 40 minutos.

### Preparar datos de ejemplo

La instancia empieza con una sola cuenta, `admin`, sin cargos ni carpeta de respaldo.

1. Levanta la instancia: `make instance-up`.
2. Crea la carpeta de respaldo: `make instance-occ CMD='groupfolders:create "Unidades/Recursos Humanos"'`.
3. Da a `admin` el cargo Recursos Humanos: `make instance-occ CMD="group:adduser role-recursos-humanos admin"`.
4. Dale también el cargo Director/a, para que decida: `make instance-occ CMD="group:adduser role-director-cesfam admin"`.
5. Crea una persona inventada:

   ```console
   docker compose -f compose.dev.yaml -p recursos-humanos-dev exec --user www-data -e OC_PASS=Clave-de-ejemplo-1 nextcloud php occ user:add --password-from-env --display-name "Camila Rojas" camila
   ```

6. Entra en `http://localhost:8086` con `admin` y `admin`, y abre Recursos Humanos.
7. En {guilabel}`Personal`, selecciona a Camila Rojas.
8. Presiona {guilabel}`Corregir fecha de ingreso`.
9. Escribe una de hace más de un año, para que tenga feriado legal, y un motivo.
10. Presiona {guilabel}`Ver recálculo` y luego {guilabel}`Confirmar`.

Para pedir días, entra como `camila` en una ventana privada. La planilla de respaldo aparece en la carpeta en menos de un minuto.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Llévalo a la instancia, según la tabla que sigue.
5. Corrige el estilo de JavaScript y PHP: `make format`.
6. Anota el cambio en `changelog.d/<incidencia>.md`, en inglés, bajo su título: `### Added`, `### Changed`, `### Fixed` o `### Removed`.

La instancia lee los archivos de tu clon:

| Si cambiaste | Haz |
|---|---|
| `src/` | `npm run build` y recarga la página. Con `npm run watch` se compila al guardar. |
| PHP en `lib/` | Espera un minuto y recarga: el servidor web revisa los archivos cada 60 segundos. |
| Una ruta, en el `#[ApiRoute]` de `ApiController` | `make instance-up` otra vez. Reinicia los procesos web, que guardan las rutas durante una hora. |
| `seeds/rule-versions.json` | `make instance-occ CMD="maintenance:repair"`. |
| `lib/Migration/` | `make instance-clean` y `make instance-up`. Borra los datos de la instancia y la crea con la migración nueva. |

Cuatro partes del repositorio se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `vendor/aps/common/src/`, `src/aps/` y `tests/stubs/OC/Hooks/Emitter.php`, copias de aps-common | `make aps-sync` |
| `openapi.json`, después de cambiar `ApiController.php` | `make openapi`, con la instancia levantada |
| `lib/Vendor/`, las bibliotecas y tipografías del comprobante | `scripts/vendor-receipt.sh`, que fija sus versiones |
| `js/`, la interfaz compilada, que no se versiona | `npm run build` |

Los textos que lee una persona se escriben en español y en «tú», directamente en el código, sin `t()` ni `$l->t()`. Los colores y las tipografías vienen del tema: usa las variables CSS de la plataforma.

### Cambiar una cifra de la ley

1. Anota la norma y su fuente en `docs/research/aps-hr-law.md`.
2. En `seeds/rule-versions.json`, agrega una versión después de la última de esa regla: el mismo `rule`, el `version` siguiente y, en `from`, la fecha desde la que rige.
3. Comprueba el archivo: `make test`.
4. Cárgala en la instancia: `make instance-occ CMD="maintenance:repair"`.
5. Léela en {guilabel}`Ajustes`, bajo «Normativa».

En los establecimientos se carga al actualizar la aplicación. Si `from` ya pasó y algún saldo cambia, Recursos Humanos recibe un recálculo que confirma o descarta.

Los días feriados nacionales de un año nuevo van en `seeds/holidays-<año>.json`.

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| Una regla, un permiso, una respuesta, un trabajo o un evento | `tests/seam/`, contra la instancia y solo por la API, `occ` y WebDAV |
| Los datos de `seeds/`, el manifiesto o los textos | `tests/unit/`, sin instancia |
| La interfaz | A mano, en la instancia. ESLint revisa su estilo. |

1. Corre el estilo y las pruebas sin instancia: `make test`. Los avisos (`warning`) de ESLint no la hacen fallar.
2. Compila la interfaz: `make bundles`.
3. Crea una instancia nueva: `make instance-clean && make instance-up`.
4. Corre la batería: `make test-seam`.
5. Comprueba que el contrato esté al día: `make openapi && git diff --exit-code openapi.json`.
6. Elimina la instancia y sus datos: `make instance-clean`.

La batería necesita una instancia recién creada y sin datos de ejemplo: registra la delegación, que no se deshace, y cierra el año en curso. Después de correrla completa, las pruebas que piden días fallan por falta de saldo. Para una sola clase, en una instancia donde no ha corrido completa:

```console
docker compose -f compose.dev.yaml -p recursos-humanos-dev exec --user www-data -w /var/www/html/custom_apps/recursos_humanos nextcloud php vendor/bin/phpunit --configuration phpunit.seam.xml --filter MeTest
```

Usa las funciones de `tests/seam/SeamTestCase.php` para crear cuentas, cargos y solicitudes, y arma las fechas desde el año en curso. Un archivo nuevo corre en `part-2` de `phpunit.seam.xml`, sin anotarlo.

Cada pull request repite estas suites y la comprobación de estilo de la organización en [`ci.yml`](https://github.com/APS-Conecta/recursos-humanos/blob/main/.github/workflows/ci.yml). En [`release.yml`](https://github.com/APS-Conecta/recursos-humanos/blob/main/.github/workflows/release.yml) comprueba que `NOVEDADES.md` tenga la sección de la versión y empaqueta la aplicación. Las reglas para agentes y el uso del «tú» se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/recursos-humanos/blob/main/.github/workflows/aps-agent-rules.yml) y [`aps-voice-check.yml`](https://github.com/APS-Conecta/recursos-humanos/blob/main/.github/workflows/aps-voice-check.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/recursos-humanos#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Pasa las notas de `changelog.d/` a la sección de la versión nueva en `CHANGELOG.md`, y borra esos archivos.
2. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
3. Escribe la versión nueva en `appinfo/info.xml`.
4. Escribe la misma versión en `package.json` y `package-lock.json`: `npm version <versión> --no-git-tag-version`.
5. Con la instancia levantada, regenera `openapi.json`: `make openapi`.
6. Fusiona el pull request con esos cambios.
7. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
8. Crea la etiqueta: `git tag -a v<versión> -m 'Recursos Humanos <versión>'`.
9. Súbela: `git push origin v<versión>`.
10. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
11. Comprueba los archivos publicados: `gh release view -R APS-Conecta/recursos-humanos`. Son `recursos_humanos.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
12. Agrega la versión a {doc}`/proyecto/novedades/recursos-humanos`, en este sitio.

## Corregir una falla

1. Reproduce la falla en la instancia, con personas inventadas.
2. Lee sus últimos registros: `make instance-occ CMD="log:tail 20"`.
3. Escribe una prueba que falle por esa causa. La tabla de «Probar» dice dónde.
4. Corrige la causa.
5. Corre todas las suites de «Probar».
6. Anota la corrección en `changelog.d/<incidencia>.md`, bajo `### Fixed`.
7. Abre un pull request que cierre la incidencia, sin datos de personas reales.

Si la falla es de una tarea automática, ejecútala de inmediato con su orden, por ejemplo `make instance-occ CMD="recursos_humanos:reminders"`.

| Lo que ves | Qué hacer |
|---|---|
| «aps-common not found at …» | Falta el repositorio vecino. Clónalo junto a `recursos-humanos`. |
| «Permission denied» en `make aps-sync` o `make aps-drift` | El clon guarda archivos de `root` en `vendor/`, de cuando `make` los escribía a ese nombre. `make` escribe como quien lo ejecuta, así que basta con correr una vez `sudo chown -R "$USER" vendor`. |
| «port is already allocated» al levantar la instancia | Otro programa usa el puerto 8086. Corre `export DEV_PORT=8095`, levántala otra vez y entra por ese puerto. |
| «Si este mensaje no desaparece, «Recursos Humanos» no pudo cargar: avisa al administrador.» | Falta la interfaz compilada. Corre `npm run build`. |
| `git status` muestra cambios en `seeds/rule-versions.json` que no hiciste | Se interrumpió `RecountOfferTest`, que escribe en ese archivo. Corre `git checkout seeds/rule-versions.json`. |
| La planilla de respaldo no se reescribe | Falta la carpeta, o nadie tiene el cargo Recursos Humanos. Si reiniciaste el contenedor, corre `make instance-up`, que vuelve a lanzar el proceso que la escribe. |
| La instancia responde 503 después de cambiar `<version>` | Corre `make instance-occ CMD="upgrade"`. |
