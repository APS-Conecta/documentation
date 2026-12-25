---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [territorio, gestion-aio]
resumen: "Contratos de territorio: rutas, ciclo de vida de registros y lotes, cursor de revisiones, errores, fallos y deuda técnica."
---
# territorio

## Propósito y diseño

Territorio es la base de conocimiento territorial que un CESFAM mantiene sobre la población que atiende: qué subdivisiones oficiales existen, cómo el establecimiento las reparte entre sus equipos y qué hay físicamente en el territorio.
Es una aplicación de Nextcloud 34 de APS Conecta, con el código en el repositorio público `territorio`; su vocabulario está en `CONTEXT.md` y sus decisiones en `docs/adr/`.
Una instalación sirve a una comuna y al territorio de un CESFAM dentro de ella; qué comuna es, es configuración y no código.
La aplicación no guarda información de pacientes, pero sí nombres, teléfonos y correos de dirigentes de juntas de vecinos, que son datos personales según la ley chilena.

El modelo tiene un solo tipo de registro con geometría (`Feature`), y su forma decide su clase: un `Point` es un lugar, un `LineString` una ruta y un `Polygon` una zona.
Los sectores y las unidades vecinales son registros de ese mismo tipo, archivados en la categoría «División territorial»: historial, retiro, cursor de cambios, listas y reversión de importaciones se aplican a ellos sin una segunda implementación.
La geometría se guarda como texto GeoJSON con su caja envolvente al lado, porque la base de datos no tiene PostGIS ni índice espacial.

Al habilitar la aplicación corre el paso de reparación `EnsureSeedData`, que `appinfo/info.xml` registra para la instalación y para después de cada migración ([`appinfo/info.xml:42-54`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/appinfo/info.xml#L42-L54)).
El paso escribe el cursor de revisiones, las once categorías iniciales con sus subcategorías, la categoría «División territorial» con sus subcategorías y la rampa de colores ([`EnsureSeedData.php:247-253`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Migration/EnsureSeedData.php#L247-L253)).
El paso es idempotente, porque cada escritura tiene su propia guarda: el cursor y las once categorías se escriben solo cuando su tabla está vacía, así que una categoría renombrada o quitada no reaparece ([`EnsureSeedData.php:255-318`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Migration/EnsureSeedData.php#L255-L318)); «División territorial» y cada una de sus subcategorías se agregan solo si falta su slug ([`EnsureSeedData.php:351-382`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Migration/EnsureSeedData.php#L351-L382)); y la rampa cambia el color de una categoría sembrada solo mientras conserva el color anterior de la semilla ([`EnsureSeedData.php:319-350`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Migration/EnsureSeedData.php#L319-L350)).

| ADR | Decisión | Consecuencia en el código |
|---|---|---|
| 0001 | Aplicación propia y no una capa de la app Maps, que modela geografía personal. | La suite no instala `maps`. |
| 0002 | Colaboración por sondeo de un cursor de cambios cada cinco segundos, no por push. | Toda mutación de un registro avanza el cursor. |
| 0003 | Una edición local de un registro catastral prevalece sobre la reimportación. | El valor oficial entrante se guarda junto a la edición. |
| 0004 | OpenStreetMap aporta solo el mapa base y fuentes de importación fuera de línea; el mapa base es el que decide el ADR 0021. | La aplicación no consulta Overpass ni escribe en OpenStreetMap, y el navegador necesita internet para ver el mapa base. |
| 0005 | Toda persona usuaria edita; el historial y el retiro reemplazan a los permisos. | No existe `DELETE` físico de un registro. |
| 0006, 0012 | Exportar datos de contacto exige confirmar la contraseña y se anota en `territorio_export`. | La exportación no toma revisión. |
| 0008 | El sector y la unidad vecinal de un lugar se derivan de la geometría y se guardan. | No son campos editables. |
| 0009 | No hay función de respaldo; cada importación es un lote reversible. | La pérdida catastrófica corresponde al respaldo de PostgreSQL de la suite. |
| 0010 | Un sector es un registro como los demás, no una tabla propia. | Historial, retiro, cursor y reversión de importaciones se le aplican. |
| 0013, 0017 | El color agrupa categorías, el pictograma las identifica y la aplicación asigna el color. | `tools/ramp-check.py`, que corre en el lint del repositorio, verifica contraste y separación. |
| 0015 | Una división territorial se dibuja como división, no como categoría. | La unidad vecinal va con línea discontinua y sin relleno. |
| 0016 | Quitar una categoría se rechaza mientras tenga registros. | «División territorial» y «Sin clasificar · Otro» no se pueden quitar. |
| 0021 | El mapa base es el servicio de teselas de OpenStreetMap, que el navegador de cada persona carga directamente bajo su política de uso. | La dirección es una constante del código, sin ajuste: un bloqueo de OpenStreetMap se corrige con una versión nueva. {doc}`/administracion/mapas-base` describe la operación. |
| 0022 | Una fila sin coordenada se identifica por su nombre y su dirección; sin dirección, por sus notas. | Reimportar un archivo reconoce cada lugar sin juntar los que comparten nombre. |
| 0023 | Un área personalizada no asigna equipos clínicos ni reemplaza a los sectores. | Análisis cuenta los registros dentro de cualquier zona viva; fuera de Análisis, el sector de un registro es la asignación guardada. |
| 0024 | Las importaciones ODS son ediciones del registro que una persona revisa. | ODS intercambia lugares y sectores; un sector solo se actualiza con su ID exportado. |

### En APS Conecta Gestión

APS Conecta Gestión instala Territorio entre sus aplicaciones propias: viene en la imagen de Nextcloud de la suite, en la versión que fija `aps/pins.json` de gestion-aio.
La instalación no elige la comuna: la administración la elige en los ajustes de Territorio, que guardan `comuna_cut` y `comuna_name`; un `comuna_cut` vacío se lee como «sin elegir» y desarma el rechazo de archivos de otra comuna.
El mapa base no se configura: Territorio carga las teselas de OpenStreetMap directamente y deriva la vista inicial del código CUT de la comuna elegida.
{doc}`/administracion/aprovisionamiento` describe los pasos de instalación del Provisionador.

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/territorio>
```

## Contratos de componentes y API

El contrato de Territorio son las rutas de la aplicación, que llama su propia página: cada cambio es un acto de una persona hecho desde las pantallas que muestran lo que cambia.

### Rutas de la aplicación

Una ruta sin `#[NoAdminRequired]` queda solo para la administración: así están `GET /export/history` y `PUT /settings/comuna`.
Las demás rutas, escrituras incluidas, están abiertas a toda persona usuaria autenticada; solo la página `GET /` omite la verificación CSRF.
La exportación tiene dos rutas para una sola operación: `POST /export/contacts` lleva `#[PasswordConfirmationRequired(strict: true)]` y es la única que puede llevar datos de contacto, mientras que `POST /export` no puede llevarlos.
Las categorías y subcategorías se direccionan por slug, que es lo que un cambio de nombre conserva; el slug de una subcategoría es único solo dentro de su categoría.
La lista completa de rutas, ajustes y comandos `occ` es la referencia generada:

```{include} ../_generated/attach/territorio.md
```

### Carga de las líneas de límite

Las líneas de límite, es decir, las calles, canales y vías férreas con nombre, vienen de OpenStreetMap mediante una herramienta del repositorio, nunca mediante una llamada de la aplicación (ADR 0004; [`tools/boundary-features.php:5-16`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/tools/boundary-features.php#L5-L16)):

```bash
php tools/boundary-features.php --bbox=<sur,oeste,norte,este> --source=<slug> > limites.geojson
occ territorio:import limites.geojson --dataset=<slug> --label="Límites" --boundary
```

`--source` es opcional y vale `osm` si se omite ([`tools/boundary-features.php:182-184`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/tools/boundary-features.php#L182-L184)), y `--label` nombra el conjunto de datos cuando es nuevo ([`lib/Command/Import.php:39-40`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Command/Import.php#L39-L40)).
`--boundary` marca el conjunto de datos como de líneas de límite ([`lib/Command/Import.php:49-54`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Command/Import.php#L49-L54)), y `FeatureMapper::withoutBoundaries()` lo deja fuera de las lecturas ordinarias del registro, `findAll()`, `findChangedSince()` y `findByIds()`: el mapa, la lista y el cursor de cambios no lo ven ([`lib/Db/FeatureMapper.php:411-428`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Db/FeatureMapper.php#L411-L428)).
El mapa lee con `findBoundariesIn()` las formas de la vista, para ajustar el dibujo, y la búsqueda de calles lee con `boundaryNames()` sus nombres y cajas, nunca su forma ([`lib/Db/FeatureMapper.php:282-364`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Db/FeatureMapper.php#L282-L364)).
Para actualizarlas se repiten ambos comandos: cada línea lleva el id de OpenStreetMap (`way/<id>`) ([`tools/boundary-features.php:152-155`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/tools/boundary-features.php#L152-L155)), y la importación empareja cada fila con el registro del mismo conjunto de datos e id externo, así que una línea redibujada en OpenStreetMap actualiza el registro que ya existe (ADR 0003; [`lib/Service/ImportService.php:481-503`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Service/ImportService.php#L481-L503)).

### Arquitectura de interfaz y componentes Vue

La interfaz usa la disposición de aplicación de Nextcloud: la navegación a la izquierda, el mapa, la tabla o el análisis en el contenido y la ficha de un registro en la barra lateral derecha.

#### Componentes principales

| Componente | Archivo | Responsabilidad |
|---|---|---|
| `OmniboxControl` | `src/components/OmniboxControl.vue` | Cuadro de búsqueda flotante que sugiere registros y calles; lo escrito filtra solo la tabla. |
| `FeatureList` | `src/components/FeatureList.vue` | Lista de los registros en la vista, agrupados por categoría, con orden y filtro de sector. |
| `TerritorioMap` | `src/components/TerritorioMap.vue` | Envoltorio del mapa Leaflet y Geoman: marcadores, tarjeta del registro, dibujo, medición y movimiento de pines. |
| `CapasControl` | `src/components/CapasControl.vue` | Control «Capas» del mapa: un interruptor por división territorial y por categoría, con sus cuentas. |
| `TaxonomyDrawer`, `CapasPanel` | `src/components/TaxonomyDrawer.vue`, `src/components/CapasPanel.vue` | Edición de categorías y subcategorías. |
| `FeatureDetail`, `FeatureHistory` | `src/components/FeatureDetail.vue`, `src/components/FeatureHistory.vue` | Pestañas «Detalles» e «Historial» de la barra lateral. |
| `PrintForm` | `src/components/PrintForm.vue` | Título, papel y orientación de la impresión. |
| `AnalysisView`, `TablaView` | `src/components/AnalysisView.vue`, `src/components/TablaView.vue` | Análisis estadístico y tabla a pantalla completa. |

#### Invariantes de ingeniería en el frontend

- **Instancias Leaflet no reactivas**: los objetos `map`, capas, marcadores y manejadores de Geoman se asignan en `created()` directamente en `this` y nunca dentro del objeto `data()`, evitando que los Proxies profundos de Vue 3 degraden el rendimiento o produzcan bucles de eventos. La misma regla vale para listas grandes de solo lectura, como las calles de la comuna.
- **El cableado entre `App.vue` y sus componentes se verifica por fuente**: ninguna prueba monta componentes, y Vue descarta en silencio un evento que el hijo no declara y convierte en atributo un prop que no declara. `tests/js/appWiring.test.js` lee `App.vue` y cada componente que usa, y falla ante un `@evento` que el hijo no emite, un prop que no declara o un prop obligatorio sin enlazar. El comportamiento real lo mide `tools/browser-check.py`.
- **Contraste accesible verificado (WCAG 1.4.11)**: la paleta de colores y el anillo oscuro de los marcadores (`2px #171717`) se auditan de forma automatizada mediante `tools/ramp-check.py`, garantizando un contraste superior a 3:1 sobre fondos claros y ortofotos.
- **Puertas de cada cambio**: pruebas (`make test`, `make test-js`), lint (`make lint`, `make lint-js`) y la puerta del navegador (`make build` y `make test-browser` en la instancia desechable) antes de integrar, como las lista la sección «This repo» del [`AGENTS.md`](https://github.com/APS-Conecta/territorio/blob/ae67e88534a7e5e1f7c7e1f6e9bcbff2eff81992/AGENTS.md#L26) de Territorio. CI corre en cada pull request las pruebas, el lint, la {doc}`revisión de estilo compartida <tema>` en el job `style` de `.github/workflows/ci.yml`, fijada por el SHA de un commit, y, en el job `instance`, la puerta del navegador. El conjunto de reglas (ruleset) de `main` exige esas comprobaciones de CI en verde, así que un pull request con una comprobación roja o pendiente no se integra. Los pasos están en la sección «This repo» del [`AGENTS.md`](https://github.com/APS-Conecta/territorio/blob/ae67e88534a7e5e1f7c7e1f6e9bcbff2eff81992/AGENTS.md#L24) del repositorio de Territorio.
- **Código y pruebas en inglés**: la totalidad del código fuente, identificadores, componentes y pruebas unitarias se escribe en inglés técnico, mientras que el texto dirigido al usuario final utiliza español de Chile y le habla de «tú».

## Transiciones de estado

### Registro

Las acciones que se escriben en el historial son `created`, `updated`, `retired` y `restored`.

| Estado | Evento | Estado siguiente | Efecto |
|---|---|---|---|
| — | crear | visible | Revisión `created` |
| visible | guardar | visible | Revisión `updated`; si cambió la geometría, se recalcula la asignación |
| visible | retirar | retirado | Sale del mapa y de toda lista; conserva su historial |
| retirado | «Deshacer» | visible | Revisión `restored` |

Redibujar un sector reasigna cada lugar que cubre, y ese cambio queda en el historial como cualquier otro.
Retirar o restaurar dentro de una reversión pasa por `FeatureService` y no por el mapper, porque el servicio también reasigna lo que el límite cubría.

### Lote de importación

Una importación sigue este orden:

1. Rechaza el archivo si declara otra comuna, antes de escribir nada.
2. Colapsa las filas que nombran el mismo lugar: gana la última.
3. Valida el archivo completo contra la taxonomía: una fila inválida rechaza el archivo entero, y una fila con un tipo de geometría no admitido se omite y se cuenta.
4. Busca o crea el conjunto de datos: es la primera escritura.
5. Escribe el lote (`ImportBatch`) antes de la primera fila.
6. Aplica las filas, cada una en su propia transacción.
7. Guarda las cuentas del lote en un `finally`, también cuando la ejecución falla.

Revertir un lote crea un lote nuevo que apunta al revertido y aplica la inversa de cada acción, de la más nueva a la más antigua.
Ese lote nuevo también se puede revertir.
Revertir un lote ya deshecho se rechaza con «Ese lote ya está deshecho.».
Un registro modificado después del lote queda como está y se cuenta como intacto.

## Taxonomía de errores

| Código | Significado | Reintento | Remedio del cliente |
|---|---|---|---|
| 422 `{"message": …}` | Rechazo: la solicitud se entendió y no se guarda. Lo lanzan las subclases de `RefusedException`: `InvalidFeatureException`, `InvalidGeometryException`, `InvalidImportException`, `InvalidTaxonomyException` e `InvalidComunaException`. | La misma solicitud se rechaza otra vez. | Corregir lo que nombra el mensaje, que está en español. |
| 404 `{"message": …}` | Registro inexistente (`DoesNotExistException`) en las rutas de la aplicación. | No. | Volver a leer el estado. |
| 500 con una frase en español | Falla del servidor (`ServerFaultException`), como un disco lleno o un directorio temporal sin escritura. | Sí, después de que se corrige el servidor. | Avisar a la administración. |

Una importación falla entera ante un archivo inválido: lo rechaza completo antes de escribir una sola fila.
Una reversión falla registro a registro: deja como está cada registro que no puede deshacer y lo cuenta.

## Concurrencia e invariantes

- **Cursor único.** Cada revisión sale de una sola fila de `territorio_cursor`, incrementada con un `UPDATE` que toma un bloqueo de fila hasta el commit de la transacción. Las escrituras hacen cola, y el orden de commit es el orden de emisión: ningún cliente que sondea guarda un cursor por encima de un cambio aún no visible.
- **Toda mutación de un registro avanza el cursor.** La excepción está registrada: crear, renombrar o quitar categorías y subcategorías, y los ajustes, no lo avanzan, porque el contador cuelga de un id de registro.
- **Sondeo.** Cada mapa abierto consulta `GET /changes` cada cinco segundos y se detiene con la pestaña oculta. Cuando nada cambió, la respuesta sale de una lectura por clave primaria.
- **Arranque.** La página lee el cursor antes que los registros: un cambio que cae entre ambas lecturas llega otra vez en el primer sondeo, y aplicarlo dos veces en el navegador es inocuo.
- **Lotes por id.** Una reversión lee las revisiones de su lote por `import_id`, nunca por un rango, porque un rango arrastraría lo que otra persona guardó durante la importación.
- **Idempotencia.** La importación empareja por conjunto de datos e id externo; reimportar un archivo sin cambios no genera revisiones.
- **Edición local.** Una importación no sobrescribe un registro que una persona editó: el valor oficial se guarda aparte y sin tomar revisión.
- **Exportaciones.** Exportar no toma revisión ni despierta a los clientes que sondean.
- **Historial.** No hay `DELETE` físico de un registro, y el historial solo crece: nunca se edita para corregir un error.

## Dominios de fallo

- **Mapa base.** Si el mapa base no carga, por falta de internet o porque OpenStreetMap no responde, el mapa sigue usable con todos los registros y sus formas sobre un fondo liso, y muestra un aviso. Un bloqueo de OpenStreetMap es la excepción: llega como una imagen válida («acceso bloqueado»), el navegador no informa error y no hay aviso; se corrige con una versión que cambia la constante de la dirección (ADR 0021).
- **Sin líneas de límite.** Sin el conjunto de calles, canales y vías importado, la búsqueda de calles queda vacía y el dibujo no se ajusta a ellas; dibujar sigue funcionando.
- **Cambio de versión.** Subir la versión en `appinfo/info.xml` deja toda la instancia en «requiere actualización», con 503 en todas las páginas y no solo en esta aplicación, hasta que corre `occ upgrade`.
- **APCu.** La caché local es por proceso: un ajuste escrito con `occ config:app:set` no llega al proceso web hasta su reinicio. Un ajuste guardado desde la interfaz no tiene ese retraso.
- **Importación interrumpida.** Si una importación falla después de empezar a escribir, las filas ya escritas quedan; el lote existe desde antes y las revierte.
- **Pérdida catastrófica.** Un disco perdido o tablas borradas corresponden al respaldo de PostgreSQL de la suite, no a la aplicación.
- **Sin push.** La instancia corre `nextcloud:34-apache`, donde cada conexión abierta ocupa un worker de PHP; por eso no hay SSE ni WebSocket, y la frescura queda acotada por el intervalo de sondeo.

## Deuda técnica y límites

- **Sin paginación.** `FeatureMapper::findAll()` y `findChangedSince()` devuelven el conjunto entero: un cliente que estuvo ausente mucho tiempo recibe la comuna completa en una respuesta.
- **Índice de caja envolvente parcial.** La tabla de registros indexa solo `min_lat` (`terr_feat_bbox_idx`). La consulta de las líneas de la vista hace cuatro comparaciones de rango y el índice sirve solo la primera; las otras tres filtran lo que el índice devuelve.
- **Escrituras serializadas.** Todas las escrituras de la aplicación hacen cola detrás de una fila; si una importación masiva lo vuelve un cuello de botella, el camino previsto es reservar un bloque de revisiones por lote.
- **Reversión.** Deshacer cuesta dos consultas por entrada, unas mil idas y vueltas para un lote de 500 filas. La verificación de «modificado después» lee fuera de la transacción que escribe, y una escritura que cae en esos milisegundos no se ve.
- **Calles.** Los nombres de calles se leen sin caché, unas once mil filas por sesión, y el mapa recibe un tope fijo de líneas por vista, sin paginación.
- **Taxonomía y cursor.** Agregar una subcategoría no avisa a los navegadores ya abiertos: un registro archivado en ella aparece allí como «Clasificación desconocida» hasta recargar.
- **Coordenadas.** La validación solo revisa rangos: una coordenada chilena con latitud y longitud invertidas se acepta y cae en el Atlántico Sur.
- **Geometrías.** Solo se guardan `Point`, `LineString` y `Polygon`; una importación omite y cuenta las filas con otro tipo, como `MultiPolygon`.
- **GeoJSON sin ids.** En un archivo sin ids externos, una corrección de nombre o coordenada en el origen entra como un registro nuevo.
- **Paleta.** Con la paleta actual quedan ocho colores de reserva; agotados, una categoría nueva toma el color neutro y se distingue solo por su pictograma.
- **Dos registros de actividad.** Los cambios y las exportaciones viven en tablas distintas, y un informe de «todo lo ocurrido» tiene que leer ambas. Una exportación anota cuántos registros salieron y si llevaba contactos, no cuáles.
- **Historial sin límite.** El historial crece sin tope, por diseño.
- **Tamaño de importación.** Desde el navegador, un archivo admite hasta 8 MiB; `occ territorio:import` no tiene tope.
