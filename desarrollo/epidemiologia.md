---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [epidemiologia]
perfil: Desarrolladores
version: Epidemiología 0.13.1
resumen: "Desarrollo de Epidemiología: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# epidemiologia

Epidemiología muestra dentro de la intranet las alertas y los informes que publican el MINSAL, el ISP y la OPS/OMS.
Lee siete listas públicas, guarda una copia y enlaza los documentos oficiales. No toca datos de pacientes.

Esta página describe la versión 0.13.1. Al escribirla, la rama `main` solo agregaba un cambio en la prueba `scripts/layout.mjs`.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 y 35 para PHP 8.2 a 8.5, bajo AGPL-3.0-or-later. La suite la trae activa. El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/epidemiologia/blob/main/CONTEXT.md).

Cada lista que la aplicación lee, interpreta y guarda es una **fuente**. El catálogo es `Sources::ALL`, en `lib/Service/Sources.php`:

| Fuente | Qué publica | Sitio que se lee | Qué se guarda |
|---|---|---|---|
| `alerts` | Alertas vigentes del MINSAL | `degreyd.minsal.cl` | Solo lo vigente: cada lectura reemplaza la anterior. |
| `epi_alerts` | Alertas del Departamento de Epidemiología del MINSAL | `epi.minsal.cl` | Solo lo vigente. |
| `reports` | Informes semanales de Circulación de Virus Respiratorios del ISP | `www.ispch.gob.cl` | Una fila por semana y una copia del PDF. |
| `isp_anamed`, `isp_pharmacovigilance` e `isp_cosmetics` | Alertas de medicamentos, farmacovigilancia y cosméticos del ISP | `www.ispch.gob.cl` | Todo lo leído. |
| `paho_alerts` | Alertas y actualizaciones de la OPS/OMS | `www.paho.org` | Todo lo leído. |

El Tablero ETI e IRAG se incrusta y EPIVIGILA se enlaza: no son fuentes.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Interfaz | `src/` | Una página en Vue con tres pantallas: **Inicio**, **Alertas** y **Vigilancia**. Recibe todas las fuentes al abrirse. |
| Catálogo | `lib/Service/Sources.php` | La lista de fuentes que consultan las demás partes. |
| Fuentes de alertas | `lib/Service/AlertRepositories.php`, `lib/Service/AlertRepository.php` | `AlertRepositories` configura cada una y `AlertRepository` la lee, la guarda y la sirve. |
| Informes | `lib/Service/IspReportRepository.php` | Lee la serie semanal del ISP y guarda sus PDF. |
| Intérpretes | `lib/Service/Parser/` | Convierten la página o el feed de cada sitio en una lista de alertas. |
| Trabajos en segundo plano | `lib/BackgroundJob/` | `WarmJob` lee las fuentes cada hora. `ProbeJob`, el sondeo diario, comprueba que cada una se pueda leer. `RefreshJob` completa cada noche la historia y los PDF. |
| Avisos | `lib/Notification/`, `lib/SetupCheck/` | La notificación y la advertencia de {guilabel}`Vista general` por una fuente que no se lee. |
| Ruta OCS y búsqueda | `lib/Controller/ApiController.php`, `lib/Search/` | Sirven las fuentes a otras aplicaciones y a la búsqueda unificada. El contrato es [`openapi.json`](https://github.com/APS-Conecta/epidemiologia/blob/main/openapi.json). |

### Cómo se lee una fuente

La primera vez se lee el sitio al momento. Después se sirve siempre la copia guardada, y si tiene más de una hora, `RevalidateJob` lee el sitio en segundo plano.

Si el sitio responde con un error, el **freno** (`lib/Service/Freno.php`) deja de consultarlo entre 2 y 24 horas. Si no responde, la pausa es de 5 minutos. Mientras tanto la copia sale con `degraded: true`, y la pantalla lo avisa.

La copia está en la caché y, detrás de ella, en dos tablas y una carpeta, que describe {doc}`/administracion/epidemiologia`.

Todas las cuentas ven lo mismo y nadie edita. La página, la ruta OCS y los PDF exigen una sesión.

### Configuración

El único ajuste que se cambia es `notify_groups`, los grupos que reciben la notificación de una fuente que no se puede leer: {doc}`/administracion/epidemiologia` explica cómo. Los demás los escribe la aplicación.

### Antes de cambiar un área, lee su decisión

| Si cambias | Lee |
|---|---|
| Una fuente de alertas, el freno o los trabajos | [ADR-0017](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0017-six-alert-sectors-one-pipeline.md) |
| De qué sitio se lee una fuente | [ADR-0014](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0014-the-fuentes-follow-their-publishers.md) |
| Lo que se guarda, o cómo se identifica la aplicación ante cada sitio | [ADR-0015](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0015-the-fuentes-persist-and-the-fetcher-introduces-itself.md) |
| El certificado del ISP | [ADR-0018](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0018-the-app-renews-the-isps-intermediate.md) |
| La ruta OCS | [ADR-0006](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0006-one-ocs-route-keyed-by-source.md) |
| Las pantallas | [ADR-0019](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0019-one-alertas-screen-newest-first.md) |
| Cómo se muestra un informe | [ADR-0002](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0002-no-pdf-rasterisation.md) |
| Los textos de la interfaz | [ADR-0011](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0011-no-l10n-file-and-no-seam-without-an-adapter.md) |
| Qué clases llevan prueba | [ADR-0007](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0007-tests-follow-branching-not-layering.md) |
| Lo que entra desde un sitio externo | [Modelo de amenazas](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/threat-model.md) |

### Lo que se rompe con facilidad

- **Una lectura sin elementos.** Es una falla, nunca «no hay alertas». Si se guardara, borraría las alertas vigentes.
- **El freno compartido.** Es por sitio, no por fuente: un error del ISP detiene sus cuatro fuentes.
- **La búsqueda y la advertencia de {guilabel}`Vista general`.** Leen lo guardado. Si consultaran un sitio externo, la búsqueda de toda la suite lo esperaría.
- **La frecuencia de un trabajo.** {vendor}`Nextcloud` guarda en la base de datos si un trabajo espera la ventana de mantenimiento: cambiar la constante no corrige una instalación existente. Hace falta una clase nueva.

### Lo que se rompe desde afuera

Estas fallas llegan sin que nadie cambie el código. Tras el sondeo diario se ven en {guilabel}`Vista general`, en «Epidemiología: conexión con las fuentes».

| Qué cambia | Cómo se nota | Dónde está |
|---|---|---|
| El certificado del ISP | La advertencia agrega «No se pudo verificar el certificado del ISP ni renovarlo automáticamente.», y el registro dice `cURL error 60`. Fallan las cuatro fuentes del ISP. | `lib/Service/CertificateBundle.php` y `certs/` |
| El formato de una página | El registro dice `carried no …`, aunque el sitio abre bien. | Su intérprete, en `lib/Service/Parser/`; el de `reports`, en `lib/Service/IspReportRepository.php` |
| Un sitio que rechaza el servidor | El registro dice `answered 403`. `epi.minsal.cl` lo hace con servidores en centros de datos. | No se corrige en el código. |

El sitio del ISP no envía el certificado intermedio que completa el suyo. La aplicación trae uno en `certs/` y, si el ISP cambia de emisor, guarda el nuevo en su configuración (`isp_intermediate`). Actúa solo si esa renovación falla: [`certs/README.md`](https://github.com/APS-Conecta/epidemiologia/blob/main/certs/README.md) dice cómo ver el emisor de hoy y reemplazar el archivo.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/epidemiologia`.

## Deuda técnica y límites

- Un servidor que sale a internet por un proxy no puede renovar el certificado del ISP ([ADR-0018](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0018-the-app-renews-the-isps-intermediate.md)).
- La aplicación no notifica al personal las alertas nuevas ([ADR-0017](https://github.com/APS-Conecta/epidemiologia/blob/main/docs/adr/0017-six-alert-sectors-one-pipeline.md)).

Sus rutas, ajustes y trabajos declarados:

```{include} ../_generated/attach/epidemiologia.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/epidemiologia>
```

## Preparar el entorno

Necesitas Git, Docker, GNU Make y Node.js en una versión de `engines` en `package.json`. PHP corre dentro de los contenedores.

1. Crea una carpeta para el repositorio y su vecino `aps-common`, y entra en ella: `mkdir aps && cd aps`.
2. Sigue los pasos de {doc}`/_generated/inicio-rapido/epidemiologia`, que vienen del `README`.

(epidemiologia-instancia)=
### Levantar una instancia

El repositorio no trae una instancia. Esta es desechable y usa el nombre y el puerto que esperan sus scripts.

1. Desde la carpeta `epidemiologia`, crea el contenedor:

   ```console
   docker run -d --name aps-conecta-nextcloud --memory 2g -p 127.0.0.1:8180:80 -e SQLITE_DATABASE=nextcloud -e NEXTCLOUD_ADMIN_USER=admin -e NEXTCLOUD_ADMIN_PASSWORD=admin -v "$PWD":/var/www/html/custom_apps/epidemiologia nextcloud:34-apache
   ```

2. Espera a que responda, cerca de medio minuto: `until curl -sf http://localhost:8180/status.php; do sleep 3; done`.
3. Crea un atajo para sus comandos, que vale en esta terminal: `alias occ='docker exec -u www-data aps-conecta-nextcloud php occ'`.
4. Activa la aplicación: `occ app:enable epidemiologia`.
5. Desactiva la ventana de bienvenida, que hace fallar `scripts/layout.sh`: `occ app:disable firstrunwizard`.
6. Abre `http://localhost:8180` y entra con `admin` y `admin`.

La primera carga lee los sitios reales. Para borrar la instancia y sus datos: `docker rm -fv aps-conecta-nextcloud`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Llévalo a la instancia, según la tabla que sigue.
5. Corrige el estilo de JavaScript y PHP: `make format`.
6. Anota el cambio en `CHANGELOG.md`, en inglés, bajo `[Unreleased]`.

La instancia lee los archivos de tu clon:

| Si cambiaste | Haz |
|---|---|
| `src/` | `npm run build` y recarga la página. Con `npm run watch` se compila al guardar. |
| PHP en `lib/` | Espera un minuto y recarga: el servidor web revisa los archivos cada 60 segundos. |
| Una ruta | `docker restart aps-conecta-nextcloud`. Los procesos web guardan las rutas durante una hora. |
| `lib/Migration/` o los trabajos de `appinfo/info.xml` | Borra la instancia y créala otra vez. |

Tres partes del repositorio se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `src/aps/`, copia de aps-common | `make aps-sync` |
| `openapi.json`, después de cambiar `ApiController.php` | `scripts/openapi.sh`, con la instancia levantada |
| `js/` y `css/`, que no se versionan | `npm run build` |

Los textos que lee una persona se escriben en español y en «tú», dentro de `t('epidemiologia', '…')` en la interfaz y de `$l->t('…')` en PHP.

### Añadir una fuente

Para una fuente de alertas:

1. Guarda una respuesta real del sitio en `tests/unit/fixtures/` y prueba con ella su intérprete: `PageParser` para enlaces a PDF, `FeedParser` para un feed de WordPress o uno nuevo.
2. En `lib/Service/Sources.php`, agrega su constante, su lugar en `ALL` y en `SEARCHABLE`, en el mismo orden, y su rama en cada `match`, salvo el de `converge()`. Solo una fuente que conserva todo lo leído va también en `ACCUMULATING` y en el `match` de `converge()`.
3. En `AlertRepositories::fuente()`, escribe su dirección, su sitio y su intérprete. Las páginas anteriores, en `backfill`, son solo para una fuente que conserva todo lo leído. Una fuente del ISP usa `self::ISP_HOST` como sitio y lleva `bundle: $this->bundle`, porque ese sitio no envía su certificado intermedio.
4. En `src/panes.js`, agrégala a `SECTORS`. En `src/pure.js`, agrega su página oficial a `SITIOS` y, si la institución es nueva, a `FUENTES`.
5. En `scripts/smoke.sh`, agrega su nombre a la lista de fuentes.
6. Agrega la fuente a las listas que fijan las pruebas: su sitio en `tests/unit/AlertRepositoryTest.php`, su sector en `tests/unit/panes.test.js` y su institución en `tests/unit/attribution.test.js`.

Si olvidas una rama de un `match`, falla `SourcesTest` si es de `Sources.php`, o `AlertRepositoryTest` si es de `AlertRepositories.php`. No uses el nombre `sanitary_alerts`: cada actualización borra su conteo de fallas y sus notificaciones.

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| La lógica de la interfaz | `tests/unit/*.test.js`, con Vitest |
| Una regla de PHP o un intérprete | `tests/unit/*Test.php` |
| La lectura o la escritura de las tablas | `tests/integration/`, con una base de datos en memoria |
| Una ruta, un permiso o un trabajo declarado | `scripts/smoke.sh`, contra la instancia |
| La disposición de una pantalla | `scripts/layout.sh`, contra la instancia, en un navegador |

1. Corre las pruebas de la interfaz: `npm test`. Para un solo archivo: `npx vitest run tests/unit/filters.test.js`.
2. Revisa el estilo: `make style`.
3. Compila la interfaz: `npm run build`.
4. Levanta la instancia, como dice {ref}`epidemiologia-instancia`.
5. Corre las pruebas unitarias de PHP: `scripts/test.sh`. Para una sola clase: `scripts/test.sh --filter SourcesTest`.
6. Corre la integración: `scripts/test-integration.sh`.
7. Revisa el cableado: `scripts/smoke.sh`. Las líneas con `--` son comprobaciones que omite porque una fuente no respondió.
8. La primera vez, descarga el navegador de las pruebas: `npx playwright install chromium`.
9. Revisa las pantallas en siete tamaños: `scripts/layout.sh`. Con una letra ancha, como DejaVu Sans en un servidor sin escritorio, fallan dos comprobaciones a 374 × 836 aunque el cambio esté bien.
10. Elimina la instancia: `docker rm -fv aps-conecta-nextcloud`.

Cada pull request repite las pruebas unitarias y el estilo en [`ci.yml`](https://github.com/APS-Conecta/epidemiologia/blob/main/.github/workflows/ci.yml), y empaqueta la aplicación en [`release.yml`](https://github.com/APS-Conecta/epidemiologia/blob/main/.github/workflows/release.yml). Los pasos 6, 7 y 9 no corren ahí: hazlos antes de pedir la revisión.

## Publicar

Los comandos exactos están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/epidemiologia#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Corre todas las suites de «Probar».
2. Escribe la versión nueva en `appinfo/info.xml`.
3. Escribe la misma versión en `package.json` y `package-lock.json`: `npm version <versión> --no-git-tag-version`.
4. Con la instancia levantada, regenera `openapi.json`: `scripts/openapi.sh`.
5. Pasa las entradas de `[Unreleased]` de `CHANGELOG.md` a la sección de la versión nueva, con su fecha.
6. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
7. Fusiona el pull request.
8. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
9. Crea la etiqueta: `git tag v<versión>`.
10. Súbela: `git push origin v<versión>`.
11. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
12. Comprueba los archivos publicados: `gh release view -R APS-Conecta/epidemiologia`. Son `epidemiologia.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.

## Corregir una falla

1. Reproduce la falla en la instancia.
2. Lee sus últimos registros: `occ log:tail 20`.
3. Escribe una prueba que falle por esa causa. La tabla de «Probar» dice dónde.
4. Corrige la causa.
5. Corre todas las suites de «Probar».
6. Anota la corrección en `CHANGELOG.md`, en inglés, bajo `[Unreleased]`.
7. Abre un pull request que cierre la incidencia.

Si la falla es de una fuente, no esperes al sondeo diario:

1. Busca el número de `ProbeJob`: `occ background-job:list`.
2. Ejecútalo: `occ background-job:execute <número> --force-execute`.
3. Lee el resultado: `occ setupchecks`.

| Lo que ves | Qué hacer |
|---|---|
| La página se queda en «Cargando…» | Falta la interfaz compilada. Corre `npm run build`. |
| Falta un trabajo en `background-job:list` | `occ app:enable` no lo registra si la aplicación ya está activa. Desactívala con `occ app:disable epidemiologia` y actívala otra vez. |
| La instancia responde 503 después de cambiar `<version>` | Corre `occ upgrade`. |
| `curl` no recibe nada de `www.ispch.gob.cl`, y la aplicación sí | El ISP rechaza el nombre con que se presenta `curl`. Comprueba la fuente con el sondeo. |
