---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [IntraVox, gestion-aio]
resumen: "Contratos del fork APS de IntraVox: páginas en una carpeta de grupo, publicación, bloqueos, muros y errores."
---
# IntraVox

## Propósito y diseño

IntraVox es la intranet de la suite: el fork de APS Conecta de IntraVox, la aplicación de VoxCloud (`nextcloud/IntraVox`), que la suite instala como aplicación propia. Todo el personal lee las páginas de la intranet y edita casi todas: «Inicio», el menú y los avisos del establecimiento los cambian solo las jefaturas y quienes administran la suite. El personal la encuentra como «Inicio», la portada del establecimiento ({doc}`/usuario/inicio`).

Decisiones de diseño:

- **Una página es una carpeta.** La página `<pageId>/` contiene `<pageId>.json` (widgets y diseño) y `_media/`, dentro de una carpeta de grupo. La página hereda de la carpeta todo lo que Nextcloud da a una carpeta —compartir, ACL, versiones, papelera— e IntraVox no reimplementa nada de eso.
- **La identidad es el `uniqueId`, nunca la carpeta.** El nombre de la carpeta se deriva del título y solo es único entre hermanas (una colisión recibe el sufijo `-2`, `-3`); renombrar o sufijar una carpeta no rompe enlaces, compartidos ni grupos de traducción.
- **Doce widgets.** Texto, título, imagen, enlaces, separador, vídeo, noticias, personas, calendario, fuente, historia fotográfica e historia de archivos (`ALLOWED_WIDGET_TYPES` en `lib/Service/Sanitize/PageShapeSanitizer.php`); el saneador descarta cualquier otro tipo y admite como máximo cinco columnas.
- **Comunicación de la organización, no productividad personal.** IntraVox publica para un público amplio. En la suite es la única portada: el paso `0019-welcome` de la aplicación de la suite desactiva el Dashboard.

El repositorio se mantiene como fork con funciones locales ([ADR-0001](https://github.com/APS-Conecta/IntraVox/blob/main/docs/adr/0001-fork-with-local-features.md)): el upstream es el motor y se incorpora; las diferencias del fork son pocas y quedan registradas. Una incorporación desde el upstream que toca una de ellas vuelve a leer ese ADR antes de fusionarse.

| Diferencia del fork | Qué hace | Registro |
|---|---|---|
| Idiomas | El valor por defecto de idiomas habilitados es `['es', 'en']` con `es` como principal (`lib/Service/LanguageService.php`). | `lib/Service/LanguageService.php` |
| Raíz de almacenamiento | El nombre de la carpeta de grupo es un valor de la app, `groupfolder_name` (por defecto `IntraVox`), leído por una sola clase, `MountName`, que usan todas las resoluciones de rutas, el único recortador de rutas y los enlaces a Archivos. | `CHANGELOG.md`, `[3.2.0]` |
| Siembra gestionada | `occ intravox:import --skip-existing` (`ManagedTreeImporter`) nunca sobrescribe una página, un archivo ni una imagen existente. | `CHANGELOG.md`, `[3.2.0]` |
| Muros | Una página con `"protected": true` rechaza eliminarse y moverse en el servidor; se edita, título incluido. | `CHANGELOG.md`, `[3.2.0]` |
| Datos de demostración | Sin descarga remota: la única fuente es `demo-data/<lang>/` empaquetado, y el paso de reparación posterior a la migración solo converge la carpeta de grupo, los grupos y los permisos, sin contenido. | `CHANGELOG.md`, `[3.2.0]` |
| Plegado compartido | `slugifyHeading` pliega los títulos con la regla compartida de aps-common, escrita en línea en `src/utils/headingAnchors.js`: el fork no exige `aps/common`. `scripts/check-slug-parity.mjs` fija los anclajes byte a byte, porque están guardados en las páginas y en los enlaces compartidos. | `CHANGELOG.md`, `[3.2.0]` |
| Documentación | Los enlaces `<documentation>` de `appinfo/info.xml` apuntan a la documentación del fork; el corpus en neerlandés y las comparaciones comerciales del upstream están retirados. | ADR-0001 |

La suite instala el fork así:

1. La lista de aplicaciones de la suite (`aps/pins.json`) declara el fork (`source: fork`) y fija su versión, que viene en la imagen de la suite. Al construir la imagen, su publicación se verifica contra la clave de aplicaciones.
2. El paso `0019-welcome` de la aplicación de la suite (`aps/suite/lib/Steps/0019-welcome.php`), que se ejecuta al final de la instalación y después de cada actualización, fija `defaultapp` en `intravox`, de modo que un inicio de sesión aterriza en la intranet, y `groupfolder_name` en «Intranet» antes de `occ intravox:setup --skip-demo`.
3. El mismo paso concede la carpeta Intranet a todo el personal y a los administradores de Nextcloud, retira en ella los permisos de los grupos propios de IntraVox y entrega a `occ intravox:site` el establecimiento, sus equipos, las aplicaciones habilitadas y el enlace de «Efemérides Salud»: el comando escribe «Inicio», las demás páginas de la suite, el menú y la cabecera. La guía de la portada vive en {doc}`/usuario/inicio`.

## Contratos de componentes y API

La lista de rutas es la referencia generada, {doc}`/_generated/referencia/intravox`, y en el fork [`docs/route-table.md`](https://github.com/APS-Conecta/IntraVox/blob/main/docs/route-table.md), que `npm run route-table` genera y CI rechaza cuando queda desactualizada. Su resumen por exigencia de quien llama:

| Exigencia | Rutas | Ejemplos |
|---|---|---|
| Cualquier cuenta con sesión | 120 | Páginas, medios, navegación, comentarios |
| Administración | 12 | Datos de demostración, idiomas, datos huérfanos |
| Administración, comprobada en el cuerpo | 22 | Ajustes, licencia, operaciones masivas |
| Administración de la carpeta de equipo, comprobada en el cuerpo | 6 | Exportar e importar ZIP y Confluence |
| Anónima | 19 | `/feed/{token}`, `/api/share/{token}/…`, `/s/{shareToken}`, `/api/health` |

Entre esas 22, la tabla del fork cuenta `forceReleaseLock`, que libera un bloqueo ajeno; su guarda, `PermissionService::isAdmin()`, exige lectura, modificación, creación y eliminación en la carpeta de grupo, y en la suite todo el personal las tiene.

La superficie OCS externa (`/api/v1/pages` y sus medios) admite autenticación básica. `openapi.json` describe la API (OpenAPI 3.1.0, versión 3.2.2). La protección de fuerza bruta de la plataforma puede responder 429 en cualquier ruta autenticada tras credenciales erróneas repetidas, y sigue respondiendo 429 aunque las credenciales ya sean correctas, hasta que vence la ventana: un cliente trata el 401 como terminal y no reintenta.

Contrato de la página:

| Campo | Quién lo escribe | Contrato |
|---|---|---|
| `uniqueId` | El cliente al crear (`page-<uuid>`); el importador gestionado acuña uno si falta | Identidad estable; el servidor lo conserva en cada guardado. |
| `title` | El editor | Al crear, el nombre de la carpeta se deriva de él. |
| `status` | El editor | `draft` o `published`; una página nueva nace en `draft`. |
| `protected` | `occ intravox:protect`, y la creación o la importación de una página que lo trae | Un guardado conserva el valor almacenado, nunca el del cliente. |
| `layout` | El editor | Filas, columnas y widgets del conjunto permitido; el saneador vuelve a aplicarse en cada lectura. |
| `baseVersion` | El cliente, solo en el transporte | El mtime del archivo que el cliente cargó; nunca se persiste. |
| `filesFolderUrl` | El servidor, en la respuesta | El enlace a la carpeta de la página en Archivos; lo usan «Abrir en Archivos» y el enlace de ubicación de la barra lateral. |

El importador gestionado tiene su propio contrato de árbol: `home.json`, `navigation.json`, `footer.json`, `images/` y una carpeta `<page>/<page>.json` por página, en forma recursiva. Una carpeta que no contiene su propio `<folder>/<folder>.json` no se importa ni se recorre, y los medios de una página van en `<page>/images/`. La importación de los editores (ZIP o Confluence, `ImportService`) usa la convención `_media/`: dos públicos, dos convenciones, sin fusión por diseño. Con `--skip-existing`, un nodo existente se informa como `Skipped (exists)` y el recorrido sigue bajando, de modo que una nueva ejecución agrega lo que falta sin aplanar lo editado.

```{include} ../_generated/attach/intravox.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/intravox>
```

## Transiciones de estado

**Publicación.** `PublicationStateService::effectivePublishState()` combina la marca manual con los campos de fecha de MetaVox y devuelve uno de cuatro estados. Se evalúa al leer, sin cron.

| Estado | Condición | Lo ven |
|---|---|---|
| `draft` | Marca manual en borrador y sin fecha de publicación | Quienes pueden escribir en la página |
| `published` | Marca manual publicada, o fecha de publicación pasada, sin vencimiento cumplido | Todo lector con acceso |
| `scheduled` | Fecha de publicación futura | Quienes pueden escribir en la página |
| `expired` | Fecha de vencimiento pasada | Quienes pueden escribir en la página |

Sin MetaVox, o sin campos de fecha configurados, solo existen `draft` y `published`. La suite no instala MetaVox: en ella, una página está en `draft` o en `published`.

**Bloqueo de edición.** `PageLockService` es un bloqueo pesimista por página en la tabla `intravox_page_locks`:

| Desde | Evento | Hacia |
|---|---|---|
| Libre | `acquireLock()` | Tomado por la cuenta |
| Tomado | `acquireLock()` de la misma cuenta, o latido (`refreshLock()`) | Tomado, con el plazo renovado |
| Tomado | `acquireLock()` de otra cuenta | Sin cambio; la respuesta devuelve quién lo tiene |
| Tomado | `releaseLock()` de su dueño | Libre |
| Tomado | `forceReleaseLock()` de una cuenta con lectura, modificación, creación y eliminación en la carpeta de grupo | Libre |
| Tomado | 15 minutos sin latido | Vencido; se borra en la siguiente consulta del bloqueo o el siguiente intento de tomarlo |

**Muro.** Una página pasa de normal a muro por el comando `intravox:protect` de la administración, o al crearse o importarse con `"protected": true`; retirarlo es el paso deliberado antes de eliminar o mover un muro. El cambio es idempotente: una página que ya está en el estado pedido no se reescribe; si cambia, primero se guarda una versión, de modo que el historial de la página lo revierte.

### Muro

Un muro es estructura fija, no contenido congelado. El motor rechaza eliminar o mover una página con `"protected": true`: el menú de la página y el árbol no la ofrecen, y una petición directa responde `PAGE_PROTECTED`. Un muro sigue siendo editable, título incluido; lo que no se puede es sacarlo del sitio por accidente. La carpeta de un muro tampoco se puede renombrar, y restaurar una versión anterior conserva el muro. La marca es por página, nunca una regla de carpeta. Retirar un muro son dos pasos deliberados de la administración: `occ intravox:protect <uniqueId> --off --user admin` (se guarda una versión primero) y después eliminar o mover la página; `--on` lo restablece y `--status` muestra el estado. La portada que escribe `occ intravox:site` no lleva la marca; una página existente se alza como muro con `occ intravox:protect <uniqueId> --on --user admin`. La marca vive en el JSON de la página, así que las herramientas de administración que trabajan por debajo de la API de páginas la ignoran: la app Archivos (un administrador de la carpeta de grupo puede eliminar la carpeta), una importación ZIP con sobrescritura y el reinicio limpio.

## Taxonomía de errores

| Código o excepción | HTTP | Significado | Reintento | Remedio del cliente |
|---|---|---|---|---|
| `PAGE_PROTECTED` | 400 | Eliminar o mover un muro | No | Retirar el muro primero —un paso deliberado de la administración, descrito en «Muro» de esta página— y repetir |
| `HOMEPAGE_PROTECTED` | 400 | Eliminar o mover la página de inicio configurada | No | Asignar otra página de inicio primero |
| `ForbiddenException` | 403 | Escritura sobre una página o carpeta en la que la cuenta solo lee | No | Pedir permiso de escritura en la carpeta de grupo |
| `PageNotFoundException` | 404 | Ningún idioma contiene ese `uniqueId` ni ese identificador antiguo | No | Corregir el identificador |
| `PageConflictException` | 409 | Guardado obsoleto: el `baseVersion` enviado es anterior al mtime del archivo | Sí, después de recargar | Recargar la página y rehacer el cambio |
| `CrossLanguageMoveException` | — | Mover una página a la carpeta de otro idioma | No | Ninguno: el rechazo es deliberado; en una operación masiva se informa por página y el resto continúa |
| `InvalidImportException` | — | El ZIP de un editor no valida: `INVALID_ZIP`, `MISSING_EXPORT_JSON`, `INVALID_JSON`, `UNSUPPORTED_VERSION`, `INCOMPLETE_EXPORT` | No | Corregir el archivo; el código es estable y el mensaje en inglés es solo el respaldo |
| `MOUNT_NAME_INVALID` | — | `groupfolder_name` con `/`; un valor vacío vale `IntraVox` | No | Corregir el valor; el paso `0019-welcome` de la suite escribe «Intranet» en cada actualización |

Un `PageNotFoundException` o un `ForbiddenException` nunca se convierte en 400: ambas excepciones extienden `\RuntimeException` para que los bloques que traducen `\InvalidArgumentException` a 400 no las absorban.

## Concurrencia e invariantes

- **Guardado entero, dos guardas.** El JSON de una página se escribe completo, así que un guardado obsoleto no se mezcla: borra todo lo escrito después. El bloqueo pesimista cubre el caso común; el `baseVersion` cubre la pestaña que vuelve tras un bloqueo vencido. El token es el mtime del archivo, que el sistema de archivos fija en cada escritura, y no el campo `modified` del JSON, que es lo que el cliente envió. Un cliente que no envía `baseVersion` no se bloquea.
- **La carrera por el bloqueo la resuelve la base de datos.** Un índice UNIQUE sobre `page_unique_id` impide dos bloqueos; quien pierde la inserción recibe el bloqueo existente.
- **Los muros viven en el servidor.** Un guardado conserva la marca almacenada, nunca la del cliente, y ninguna refactorización retira la guarda del servidor.
- **Una sola raíz configurada.** Ningún código nombra la carpeta de almacenamiento con un literal; todo pasa por `MountName`.
- **La suite nunca sobrescribe lo que una persona editó en una página.** El paso `0019-welcome` ejecuta `occ intravox:site` en la instalación y después de cada actualización. El comando reemplaza «Inicio» (`es/inicio/inicio.json`) solo mientras su contenido es el último que escribió (`inicio_fingerprint`); si alguien lo editó, deja el nuevo en espera, avisa a los administradores y uno de ellos lo adopta. Las demás páginas las escribe solo cuando faltan; en la de un equipo que cambia de nombre, jefatura o carpeta, actualiza solo los valores que él escribió. La guía de administración dice {ref}`qué conserva una actualización <aprovisionamiento-inicio>`.
- **Los permisos de la carpeta Intranet los pone la suite.** En cada ejecución, el paso `0019-welcome` (`aps/suite/lib/Intranet.php`) concede la carpeta a todo el personal y a los administradores de Nextcloud, y retira en ella los permisos de `IntraVox Admins`, `IntraVox Editors` e `IntraVox Users`, quienquiera que los haya dado. Con los permisos avanzados de la carpeta, solo `cat-jefaturas` y `admin` cambian «Inicio», el menú y los avisos del establecimiento.

## Dominios de fallo

- **La carpeta de grupo.** Todo el contenido vive en una carpeta de grupo, y la app exige Team folders. Si `groupfolder_name` no coincide con la carpeta montada, cada página responde *IntraVox folder not found*.
- **La app desactivada.** `defaultapp` deja de nombrar una app activa: una persona que fijó su propio orden de apps en la barra de navegación aterriza en la primera app activa de ese orden; sin ese orden, la lista cae al valor fijo `dashboard,files` y, con el Dashboard desactivado, el inicio de sesión aterriza en Archivos. No se pierde contenido: las páginas son archivos.
- **Herramientas bajo la API de páginas.** La app Archivos (un administrador de la carpeta de grupo puede eliminar la carpeta), una importación ZIP con sobrescritura y el reinicio limpio de la administración ignoran la marca de muro.
- **MetaVox ausente.** Las funciones que lo usan, como la importación y el filtrado de historias fotográficas, se degradan sin fallar.

## Deuda técnica y límites

- **Presupuesto de páginas.** El motor declara un límite gratuito de 50 páginas por idioma (`LicenseService.php`), que en el código actual solo se informa en las Configuraciones de administración: `checkPageLimit()` tiene un único llamador, `getStats()`.
- **Telemetría.** La suite no escribe `telemetry_enabled`, que en el motor vale `true` por defecto (`lib/Service/TelemetryService.php`).
- **Idioma de fuentes y pie.** Las fuentes y el pie de página consultan el idioma propio del lector; las cuentas de la planilla sin `core/lang` reciben `en` en esas dos superficies hasta que el motor consolide su fuente de idioma.
- **Evolución de la portada.** Un «Inicio» editado no recibe los cambios de una versión nueva hasta que un administrador adopta el nuevo, que lo reemplaza entero: lo editado queda en las versiones de la página.
- **Tamaño.** El tarball pesa 41 MB y trae 990 archivos: la forma de envío del upstream, con traducciones automáticas y datos de demostración.
- **Traducción y nombre.** Las pestañas del panel «Estructura de páginas» (`Pages`, `On this page`) no tienen traducción en `l10n/es.json` y se muestran en inglés. La entrada de la barra de aplicaciones dice «IntraVox», mientras que el instalador y la portada la llaman «Inicio».
- **Análisis estático.** La línea base de PHPStan (`phpstan-baseline.neon`) tiene 157 entradas; la regla del fork es que solo se reduce.
