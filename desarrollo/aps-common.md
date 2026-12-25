---
tipo: explicacion
audiencia: desarrollo
apps: [aps-common]
resumen: "Las reglas de texto y las planillas Excel que comparten las aplicaciones propias (CSV, plegado, slugs, rechazo y error), cómo llegan a cada una y su cerco."
---
# aps-common

## Contexto

aps-common enuncia una sola vez las reglas de texto compartidas por las aplicaciones propias de APS Conecta: el dialecto CSV (`Csv`), la familia de plegado y slugs (`Text` y su mitad JS en `js/`), la postura de rechazo (`Refusal`, `Refuses` y `RefusesOcs`) y la única forma del error en el cliente (`js/api.js`). También ordena los textos en español (`compareText`), nombra los meses (`js/dates.js`) y lee y escribe planillas Excel (`XlsxReader` y `XlsxWriter`).

El paquete existe porque, sin él, dos aplicaciones copiarían y adaptarían el mismo código hasta que las copias divergieran. Su doctrina es «idéntico byte a byte»: lo que las aplicaciones copian se extrajo literal de ellas, los mismos bytes que ya corrían, no una reescritura inspirada en ellos, porque las copias que reemplaza ya habían empezado a divergir. Las clases de planilla Excel son la excepción: el lector y el escritor de recursos-humanos, recortados a filas de celdas.

Es una biblioteca de Composer, no una aplicación: no tiene `appinfo`, rutas ni base de datos, y no depende de ninguna clase OCP salvo dos traits deliberadamente ligados a OCP (`Refuses` y `RefusesOcs`), que la batería de pruebas del propio paquete nunca carga. Su estado es estable, `composer.json` declara la versión 1.0.0 y la copian seis aplicaciones propias.

`composer.json` declara la licencia AGPL-3.0-or-later: la obligación viene de lo que enlazan las aplicaciones, no de una elección del paquete. El paquete exige PHP `^8.1` y las extensiones `dom`, `xmlreader` y `zip` de PHP (el `require` de [`composer.json`](https://github.com/APS-Conecta/aps-common/blob/55231cc86c863afb0e709ad1d1a2386a410a5e28/composer.json)); no requiere ninguna biblioteca, así que no hay terceros que atribuir.

Una regla pertenece aquí cuando dos o más aplicaciones deben coincidir en su comportamiento y una divergencia rompe en silencio búsquedas o viajes de ida y vuelta: el dialecto CSV de es-CL, el plegado de acentos, los slugs, la neutralización de fórmulas y la forma del mensaje de error. Las formas propias de cada aplicación no se mueven: la exportación con pérdida de territorio y la planilla de ida y vuelta de farmacia son distintas a propósito.

## Diseño

### Las cuatro superficies

La superficie pública es el código fuente: `src/` para la mitad PHP y `js/` para la mitad JS. Las firmas no se repiten en la documentación, porque quedarían desactualizadas; el mapa de módulos se genera al compilar:

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/aps-common>
```

#### Dialecto CSV (`src/Csv.php`)

| Regla | Por qué |
| --- | --- |
| Las exportaciones llevan marca de orden de bytes (BOM). | Excel adivina UTF-8 en lugar de Latin-1. |
| Un archivo que no es UTF-8 válido se lee como Windows-1252. | Es lo que escribe Excel cuando nadie pide UTF-8. Es una regla, no una heurística: un archivo UTF-8 válido nunca se toca. |
| El separador es `;` o `,`, según cuál aparece más en la primera línea. | Excel en es-CL escribe `;`, porque la coma ya es el separador decimal. La primera línea son encabezados, así que una coma ahí es separador y no parte de una dirección. |
| Las filas se leen con un lector de flujo, sin carácter de escape. | Una celda de notas puede traer un salto de línea dentro de comillas, y el escape histórico de PHP se comería una barra invertida escrita en una dirección. |
| Una celda que empieza con `=`, `+`, `-`, `@`, tabulación o retorno de carro recibe un apóstrofo inicial. | La hoja de cálculo ejecutaría la celda como fórmula en el computador de quien abre la exportación, que suele ser otra persona. |

#### Plegado, slug, rechazo y forma del error

| Superficie | Archivo | Regla | Por qué |
| --- | --- | --- | --- |
| Plegado | `src/Text.php` (`fold()`), `js/filters.js` (`fold`) | Descompone, quita las marcas combinantes (`\p{Mn}`) y pasa a minúsculas. La mitad PHP además colapsa los espacios repetidos y recorta los de los extremos; la JS conserva los espacios tal como vienen. | Una lista de siete letras españolas es una lista a la que le falta una; una búsqueda en el cliente conserva sus espacios internos. `js/fold-corpus.json` fija las mismas respuestas para ambas mitades. |
| Slug | `src/Text.php` (`slugFor()`) | Las letras de la `a` a la `z` y los dígitos del `0` al `9` del plegado, un `_` por cada tramo de otros caracteres entre ellos y ninguno en los extremos; corte en 64 (`Text::SLUG_LENGTH`) y nuevo recorte después del corte. | 64 es el tope de las columnas `VARCHAR(64)` de los consumidores; el recorte evita que un nombre cortado a mitad de un separador produzca un slug que la misma etiqueta no produciría dos veces. |
| Rechazo | `src/Refusal.php`, `src/Refuses.php`, `src/RefusesOcs.php` | Un envío entendido y rechazado es un 422 cuyo mensaje dice qué corregir; un registro que nadie tiene es un 404. | Nunca un 200 silencioso ni un 500 que la persona frente a la pantalla no puede ver. |
| Forma del error | `js/api.js` | `messageFrom` devuelve la frase del servidor o un respaldo honesto, y siempre se puede esperar con `await`, incluso con un cuerpo `Blob`. `loggers` escribe una etiqueta estable, el mensaje de la excepción y el estado HTTP, nunca el objeto. | Un `AxiosError` serializa el cuerpo de la solicitud, y un guardado fallido no debe dejar datos clínicos en las herramientas de desarrollo del navegador. |

### Orden de los textos y nombre del mes

Toda aplicación que copia `js/` recibe estas dos partes; la tabla nombra las que importan cada una:

| Parte | Para qué | Aplicaciones que la importan |
| --- | --- | --- |
| [`compareText`](https://github.com/APS-Conecta/aps-common/blob/7149d6a2f6afc2e1c81a16568ea22d3d556b14f4/js/filters.js#L27), en `js/filters.js` | Compara dos textos en el orden del español, para ordenar una lista: «Ñuñoa» queda después de «Norte» y «Sector 2» antes de «Sector 10». Trata como iguales los acentos y las mayúsculas, como `fold`, pero con la «ñ» como letra propia. Es un solo `Intl.Collator`, construido al cargar el módulo y no en cada comparación. | estadistica ([`charts.js:12`](https://github.com/APS-Conecta/estadistica/blob/d20b50d778df7c0b4a4dd59c5a542cfaa473a441/src/charts.js#L12)), farmacia ([`FilterBanner.vue:69`](https://github.com/APS-Conecta/farmacia/blob/c33c927c488529c0fdd5c0355f89760df72aebde/src/components/FilterBanner.vue#L69)) y territorio ([`tabla.js:20`](https://github.com/APS-Conecta/territorio/blob/2f4728420e6a55e0f97d1fd5bcce07f4fee954f8/src/tabla.js#L20)) |
| [`js/dates.js`](https://github.com/APS-Conecta/aps-common/blob/7149d6a2f6afc2e1c81a16568ea22d3d556b14f4/js/dates.js) | `monthName` convierte un mes `'YYYY-MM'` en el texto que lee la persona, como «julio de 2026»: en español, sea cual sea la configuración regional, y vacío (`''`) cuando el valor no es un mes. `MONTHS` es la tabla de los doce nombres. | estadistica (`monthName` en [`query.js:15`](https://github.com/APS-Conecta/estadistica/blob/d20b50d778df7c0b4a4dd59c5a542cfaa473a441/src/query.js#L15) y otros archivos; `MONTHS` en [`Forms.vue:187`](https://github.com/APS-Conecta/estadistica/blob/d20b50d778df7c0b4a4dd59c5a542cfaa473a441/src/components/Forms.vue#L187) y [`MetricChart.vue:173`](https://github.com/APS-Conecta/estadistica/blob/d20b50d778df7c0b4a4dd59c5a542cfaa473a441/src/components/MetricChart.vue#L173)) y epidemiologia (`monthName` en [`pure.js:14`](https://github.com/APS-Conecta/epidemiologia/blob/3d683cb7736782370040153ae0a3a4fdb4b59e95/src/pure.js#L14)) |

### Planillas Excel

El paquete lee y escribe planillas `.xlsx` con las clases propias de PHP (`ZipArchive`, `XMLReader` y `DOMDocument`), sin biblioteca de hojas de cálculo.

| Clase | Para qué | Límites |
| --- | --- | --- |
| [`XlsxReader`](https://github.com/APS-Conecta/aps-common/blob/7149d6a2f6afc2e1c81a16568ea22d3d556b14f4/src/XlsxReader.php) | `XlsxReader::rows()` lee la primera hoja y entrega las mismas filas de celdas que el lector CSV (`Csv::rows()`). `XlsxReader::typedRows()` entrega esas filas con el texto (`text`) y el tipo (`type`) de cada celda: número (`number`), booleano (`boolean`, con texto `1` o `0`), error (`error`), texto (`text`) o en blanco (`blank`). | Lee solo valores: un número es su texto almacenado y una fecha es el número de días de Excel; no lee estilos, fórmulas ni formatos de número. Una celda con error queda vacía en `rows()` y conserva su código, como `#N/A`, en `typedRows()`. Rechaza la planilla que descomprimida pasa de 20 MB, el resguardo contra una bomba zip, y la que pasa de un millón de celdas, contando las vacías. |
| [`XlsxWriter`](https://github.com/APS-Conecta/aps-common/blob/55231cc86c863afb0e709ad1d1a2386a410a5e28/src/XlsxWriter.php) | `XlsxWriter::write()` escribe filas de celdas como planilla. | Una sola hoja. Cada celda es texto, así que `007` y `1:1.000` quedan como se escribieron y nada corre como fórmula, sin el apóstrofo del CSV; una celda `null` o vacía queda en blanco. |
| [`InvalidXlsxException`](https://github.com/APS-Conecta/aps-common/blob/55231cc86c863afb0e709ad1d1a2386a410a5e28/src/InvalidXlsxException.php) | El rechazo de `XlsxReader`: el archivo no es una planilla o pasa de un límite. Su mensaje es la frase en español que lee la persona. | Implementa `Refusal`, así que un controlador con `Refuses` responde 422. |

### Contrato de rechazo

El rechazo vive en tres archivos, con dos niveles de prueba. `Refusal` es una interfaz marcadora en PHP puro: toda familia `Invalid*Exception` de las aplicaciones la implementa, así que un solo `catch` las nombra a todas, y la batería del paquete la carga en milisegundos. Está en su propio archivo porque todo autocargador resuelve por nombre de archivo, y un marcador escondido en `Refuses.php` sería un 500 «Interface not found» que depende del orden de carga.

`Refuses` es el trait que mezclan los controladores de las aplicaciones. Depende de clases OCP (`JSONResponse`, `Http`, `DoesNotExistException`), por eso el paquete nunca lo carga. [`RefusesOcs`](https://github.com/APS-Conecta/aps-common/blob/55231cc86c863afb0e709ad1d1a2386a410a5e28/src/RefusesOcs.php) es el mismo 422 dentro del sobre OCS, para los controladores OCS: trae solo `refuse()`, y también depende de OCP. Son las dos excepciones documentadas a la regla de no depender de OCP. El método `attempt()` de `Refuses` traduce el resultado de la acción así:

| La acción | Estado HTTP | Cuerpo |
| --- | --- | --- |
| Devuelve un arreglo | 200 | El arreglo, como JSON |
| Lanza una excepción que implementa `Refusal` | 422 | `{"message": "<mensaje de la excepción>"}` |
| Lanza `DoesNotExistException` | 404 | `{"message": "no existe"}`, o el texto que pase el controlador |

Las respuestas JSON de un controlador están en {doc}`/desarrollo/plataforma/basics/controllers`.

### Distribución: el subárbol versionado

No hay publicación en Packagist (ADR-0001 del paquete). Cada aplicación que copia la mitad PHP declara un repositorio de Composer de tipo `path` que apunta al clon hermano, exige `aps/common` y versiona el subárbol `vendor/aps/common/src`; la mitad JS viaja versionada en `src/aps/`. `vendor/autoload.php` no se versiona: el `Application.php` de cada una registra un autocargador PSR-4 pequeño para `APS\Common\`.

La razón es la forma de instalar: una aplicación se instala desde un tarball de versión que es el directorio de la aplicación tal como lo deja su paso de construcción (`pack-app.sh pack` lo copia con `rsync`, y la construcción predeterminada, `npm ci && npm run build`, no ejecuta `composer install`; `.github@064711d`, `.github/workflows/app-release.yml:52-54` y `:112-121`, `scripts/pack-app.sh:108`), así que todo archivo de aps-common que el tarball debe llevar tiene que estar versionado en el repositorio de la aplicación. Una publicación en Packagist haría depender cada instalación de un servicio y de una resolución de versiones que la organización no opera. El piso es PHP `^8.1`, porque territorio fija `config.platform.php` en 8.1 y un piso mayor haría el paquete imposible de instalar ahí.

Cada aplicación consumidora tiene dos objetivos de `make`: `aps-sync` copia el paquete (`src/` a `vendor/aps/common/src/`, el stub a `tests/stubs/` y `js/` a `src/aps/`; el de epidemiologia copia solo `js/`) y `aps-drift` prueba que la copia versionada es igual al paquete. Son objetivos de los consumidores; el paquete no tiene ninguno de los dos.

### Consumidores y cerco

| Aplicación | Superficies que copia `aps-sync` | Compuerta `aps-drift` en CI |
| --- | --- | --- |
| recursos-humanos | Las cuatro ([`Makefile:107-109`](https://github.com/APS-Conecta/recursos-humanos/blob/8ea166ee6037a46aacc0a126597141773d4b8c4d/Makefile#L107-L109)) | Sí ([`ci.yml:27`](https://github.com/APS-Conecta/recursos-humanos/blob/8ea166ee6037a46aacc0a126597141773d4b8c4d/.github/workflows/ci.yml#L27)) |
| estadistica | Las cuatro ([`Makefile:83-85`](https://github.com/APS-Conecta/estadistica/blob/86a45db9aec73acf5bd7ecccd5ea8c2f1af5cc60/Makefile#L83-L85)) | Sí ([`ci.yml:47`](https://github.com/APS-Conecta/estadistica/blob/86a45db9aec73acf5bd7ecccd5ea8c2f1af5cc60/.github/workflows/ci.yml#L47)) |
| totem | Las cuatro ([`Makefile:92-94`](https://github.com/APS-Conecta/totem/blob/20d65466b0032723df3a1b3f903749747d5c80a6/Makefile#L92-L94)) | Sí ([`ci.yml:27`](https://github.com/APS-Conecta/totem/blob/20d65466b0032723df3a1b3f903749747d5c80a6/.github/workflows/ci.yml#L27)) |
| territorio | Las cuatro ([`Makefile:103-105`](https://github.com/APS-Conecta/territorio/blob/28d8fdce28ef19054e09c027ef8f725e17451b66/Makefile#L103-L105)) | Sí ([`ci.yml:73`](https://github.com/APS-Conecta/territorio/blob/28d8fdce28ef19054e09c027ef8f725e17451b66/.github/workflows/ci.yml#L73)) |
| farmacia | Las cuatro ([`Makefile:75-77`](https://github.com/APS-Conecta/farmacia/blob/cf63a02a030916f65c419b0cc50a3a1e41259a30/Makefile#L75-L77)) | Sí ([`ci.yml:48`](https://github.com/APS-Conecta/farmacia/blob/cf63a02a030916f65c419b0cc50a3a1e41259a30/.github/workflows/ci.yml#L48)) |
| epidemiologia | Solo la mitad JS, en `src/aps/` ([`Makefile:16`](https://github.com/APS-Conecta/epidemiologia/blob/19c9a9212d55b1732a5339120a92e8dfb668ff12/Makefile#L16)) | No |

Ese es el radio de impacto de un cambio incompatible. El cerco es la compuerta roja misma: el paquete no puede moverse sin que cada consumidor se mueva con él, porque las compuertas `aps-drift` de recursos-humanos, estadistica, totem, territorio y farmacia quedan en rojo hasta que cada una resincroniza y versiona la copia.

### Pruebas

La CI del paquete corre dos trabajos en cada pull request y en cada push a `main`. El primero revisa el estilo de código de cada lenguaje con el objetivo `style` ([`Makefile:26`](https://github.com/APS-Conecta/aps-common/blob/38c4b1a53c13d98fba1d815e397479bc3c3a7b20/Makefile#L26)) y luego ejecuta la batería PHP en un contenedor PHP sin Nextcloud, la misma forma que usan las aplicaciones; la imagen trae `intl`, sin la cual las pruebas de acentos pasarían sin correr:

```console
npm ci
make test
```

El segundo ejecuta las pruebas de `js/`, entre ellas el corpus de conformidad del plegado, que también leen las baterías vitest de las aplicaciones:

```console
node --test js/*.test.js
```

## Compromisos y límites

- **Un hueco declarado en el cerco.** epidemiologia consume solo la mitad JS y no tiene compuerta de deriva; ADR-0001 lo registra como conocido y aceptado.
- **Sin versión en los consumidores.** Nada fija una versión en las copias de las aplicaciones: el cerco, no un número de versión, las mantiene alineadas.
- **Copia editable en una emergencia.** Una copia dentro de una aplicación se puede editar localmente; el siguiente `aps-sync` la sobrescribe y la compuerta de deriva lo informa. El subárbol es una proyección, no un fork.
- **Trait sin prueba en el paquete.** La batería del paquete fija solo la interfaz `Refusal`; los traits `Refuses` y `RefusesOcs` no tienen prueba propia en el paquete: los cubren las pruebas de controladores de las aplicaciones que verifican el cuerpo de un 422.
- **Adopción parcial del trait.** No todo controlador responde por `Refuses`: el `ApiController` de farmacia, un controlador OCS, responde con `RefusesOcs` ([`ApiController.php:52`](https://github.com/APS-Conecta/farmacia/blob/3c87f91666bdcc14630a8f73179af23ec65924b0/lib/Controller/ApiController.php#L52)), y algunos controladores conservan capturas por método donde estrechan la respuesta a propósito.
- **Dos separadores, sin olfateo.** La detección del separador considera solo `;` y `,`; un archivo separado por tabulaciones se lee como una sola columna y se rechaza por faltarle la columna de coincidencia.
- **El apóstrofo está en los bytes.** Excel y LibreOffice no muestran el apóstrofo de una celda neutralizada, pero un programa que lee el archivo sí lo ve. Un número de teléfono que empieza con `+56` también lo recibe: es el precio de no adivinar qué `+` inicial es aritmética.
