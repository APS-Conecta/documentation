---
tipo: tutorial
audiencia: desarrollo
apps: [farmacia, estadistica, territorio, aps-common, gestion-aio]
resumen: "Cómo se arma una aplicación propia: la plantilla farmacia, aps-common, los textos en español, el paquete compilado, los arneses y la entrada a gestion."
---
# Desarrollo de aplicaciones

## Objetivo

Este recorrido sigue una aplicación propia de la suite desde su repositorio hasta el paquete que el Provisionador de gestion-aio instala en cada establecimiento. La plantilla es farmacia: su CI es la plantilla de la organización para una aplicación de la suite, y estadistica se cortó de ella.

Lo genérico de la plataforma —manifiesto, arranque, rutas, controladores, base de datos, trabajos de fondo, comandos y frontend— está en {doc}`/desarrollo/plataforma/app-development/index` y en {doc}`/desarrollo/plataforma/basics/index`. Esta página cubre lo que la organización agrega encima, y por qué.

Una aplicación propia depende de Nextcloud solo a través de las API públicas `OCP\…`, nunca de sus clases internas, y el núcleo nunca depende de ella. El núcleo no se parcha (AD-9).

## Requisitos

- Docker: las pruebas unitarias corren en un contenedor PHP sin Nextcloud, y la instancia de prueba es una composición de Docker.
- Node.js en una de las versiones que fija `engines` en `package.json`: 20, 22 o 24.
- Una copia de aps-common junto al repositorio de la aplicación, en `../aps-common`: los objetivos del Makefile resuelven el paquete en esa ruta. El clon de aps-common no necesita llave, tampoco en CI.

## Recorrido

### 1. La estructura de la plantilla

| Ruta | Qué contiene |
|---|---|
| `appinfo/info.xml` | El manifiesto: id, licencia `AGPL-3.0-or-later`, PHP 8.2 a 8.5, Nextcloud 34 como versión mínima y máxima, la entrada de navegación, el comando `occ` y el paso de reparación que siembra los datos |
| `lib/AppInfo/Application.php` | El arranque: todo se autoinyecta, más una regla de carga automática para aps-common |
| `lib/Controller`, `lib/Service`, `lib/Db`, `lib/Migration`, `lib/Command`, `lib/Exception` | Controladores, servicios, entidades y mappers, la migración y el paso de reparación, el comando de consola y las excepciones de rechazo |
| `templates/index.php` | El único punto de montaje de la aplicación de una sola página |
| `src/` y `js/` | El frontend en Vue 3 con `@nextcloud/vue`, y su compilación con webpack, `js/farmacia-main.js` |
| `openapi.json` | El contrato OCS, generado desde `ApiController` |
| `Makefile`, `Dockerfile.test`, `compose.dev.yaml` | Los dos arneses de prueba (paso 5) |

Cada aplicación publica lo que otras aplicaciones pueden leer solo como rutas REST versionadas en su `openapi.json`; ninguna llama a los servicios internos de otra.

Los datos iniciales se siembran en un paso de reparación registrado para `install` y para `post-migration`, no en el hook `postSchemaChange` de la migración: ese hook no corre en la primera instalación de solo esquema, que es justo lo que ejecuta `occ app:enable`. El mecanismo está en {doc}`/desarrollo/plataforma/digging-deeper/repair`.

Las rutas y los comandos `occ` de cada aplicación se publican como referencia generada a partir de `appinfo/info.xml` y `appinfo/routes.php`; la de farmacia es {doc}`/_generated/referencia/farmacia`.

### 2. Los textos de la interfaz

La interfaz se escribe en español; el código, los comentarios, los commits y los pull requests, en inglés. farmacia y estadistica escriben lo que lee una persona como literales en español y no usan `t()` ni `$l->t()`. territorio escribe literales en `src/`, sin `t()` de `@nextcloud/l10n`, y en PHP usa `$this->l->t('…')` solo donde `IL10N` ya está inyectado.

La instancia fija el idioma: el paso «Pasos de la suite» del Provisionador de gestion-aio establece `default_language` y `force_language` en `es`, y la configuración regional en `es_CL`, de modo que una preferencia del navegador no cambia lo que ve el personal. El mecanismo de traducción de la plataforma está en {doc}`/desarrollo/plataforma/basics/translations`.

### 3. aps-common, el paquete compartido

aps-common reúne las reglas de texto que dos o más aplicaciones deben cumplir igual: el dialecto CSV, el plegado de texto y los slugs, la postura de rechazo y la forma única del error del cliente. Es una biblioteca de Composer, no una aplicación: no tiene `appinfo`, rutas ni base de datos, y no depende de ninguna clase OCP salvo dos traits de rechazo acoplados a propósito.

El paquete se distribuye como un subárbol confirmado dentro de cada aplicación —`vendor/aps/common/src` para PHP y `src/aps/` para JS— porque la publicación empaqueta el directorio de la aplicación tal como lo deja su paso de compilación ([`pack-app.sh:108`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/scripts/pack-app.sh#L108)), que de forma predeterminada corre `npm ci && npm run build` y no `composer install` ([`app-release.yml:52-54`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/.github/workflows/app-release.yml#L52-L54)). `vendor/autoload.php` no se confirma, así que `Application.php` registra un cargador PSR-4 para `APS\Common\`.

Después de editar aps-common:

1. En cada aplicación, ejecutar el objetivo `aps-sync` del Makefile: copia `src/`, el stub de prueba y `js/` del paquete a sus lugares confirmados; el de epidemiologia copia solo `js/` ([`Makefile:39-44`](https://github.com/APS-Conecta/epidemiologia/blob/53b7013934365c3c796b403e6d91f4ed0f5dcf98/Makefile#L39-L44)).
2. Confirmar en la aplicación los archivos que copió `aps-sync`.
3. Ejecutar el objetivo `aps-drift`: vuelve a ejecutar `aps-sync` y falla si las copias confirmadas difieren del paquete, de modo que antes del paso 2 falla con cualquier archivo que `aps-sync` haya cambiado. El CI de farmacia corre este objetivo ([`Makefile:106-112`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/Makefile#L106-L112)) en el job «PHP tests» ([`ci.yml:48`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.github/workflows/ci.yml#L48)) sobre el árbol confirmado.

Seis aplicaciones copian aps-common con `aps-sync`: recursos-humanos, estadistica, totem, territorio y farmacia consumen las cuatro superficies; epidemiologia, solo la mitad JS. Un cambio incompatible pone en rojo el `aps-drift` de CI de las cinco primeras hasta que vuelven a sincronizar; el CI de epidemiologia no tiene ese paso. La tabla «Consumidores y cerco» de {doc}`/desarrollo/aps-common` cita cada copia y cada compuerta.

### 4. El paquete del frontend

`js/` no se confirma: el `.gitignore` de farmacia lo excluye ([`.gitignore:16-22`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.gitignore#L16-L22)), junto con `*.js.map` ([`:23`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.gitignore#L23)) y `node_modules/` ([`:1`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.gitignore#L1)). El paquete llega a la publicación compilado por el flujo de publicación: el paso «Build» del flujo compartido `app-release.yml` corre la compilación de la aplicación antes del paso «Pack» ([`app-release.yml:112-121`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/.github/workflows/app-release.yml#L112-L121)), y `pack-app.sh` rechaza la publicación si git rastrea un paquete en la raíz de `js/` ([`pack-app.sh:94-95`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/scripts/pack-app.sh#L94-L95)) o si la compilación no dejó ninguno ahí ([`pack-app.sh:120`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/scripts/pack-app.sh#L120)). Un clon necesita `npm ci` y `npm run build` antes de que la aplicación funcione.

CI comprueba que la compilación produce el paquete: el paso «The build produces the bundle» del job «Frontend tests, lint and bundle» corre `npm run build` y falla si falta `js/farmacia-main.js` o `js/farmacia-main.js.LICENSE.txt` ([`ci.yml:72-78`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.github/workflows/ci.yml#L72-L78)).

estadistica ([`.gitignore:26`](https://github.com/APS-Conecta/estadistica/blob/33fe02e52badfc7291c77390d5c66f678e011130/.gitignore#L26)), territorio ([`.gitignore:20`](https://github.com/APS-Conecta/territorio/blob/1c0cfb00af37c5356a7840ede418eeb37173fd3b/.gitignore#L20)), epidemiologia ([`.gitignore:13`](https://github.com/APS-Conecta/epidemiologia/blob/c1834e4d7cf9790a2ed0c920e35040a41d5c4d21/.gitignore#L13)) y recursos-humanos ([`.gitignore:11`](https://github.com/APS-Conecta/recursos-humanos/blob/b7b763cc2b70acd4fa9d98143d82f9d7c46bc1df/.gitignore#L11)) también excluyen `/js/`. totem excluye `/js/*.js` y `/js/*.js.LICENSE.txt` ([`.gitignore:22-23`](https://github.com/APS-Conecta/totem/blob/ca7f077b4d8737512b2ff9dd9847b7060c4c737f/.gitignore#L22-L23)) y confirma `js/tts/`, donde están las dos voces de Piper que su publicación lleva tal cual ([`release.yml:14-16`](https://github.com/APS-Conecta/totem/blob/ca7f077b4d8737512b2ff9dd9847b7060c4c737f/.github/workflows/release.yml#L14-L16)).

farmacia, estadistica y territorio compilan con `@nextcloud/webpack-vue-config`; epidemiologia, con `@nextcloud/vite-config`.

### 5. Los dos arneses de prueba

El Makefile separa dos arneses a propósito: pruebas unitarias en un contenedor PHP sin Nextcloud, rápidas y predeterminadas, y una instancia desechable de Nextcloud 34 con PostgreSQL 18 para lo que el contenedor no puede correr: los mappers, la siembra y `occ`.

| Objetivo | Qué hace |
|---|---|
| `test` | PHPUnit en el contenedor PHP |
| `instance-up` | Levanta la instancia de `compose.dev.yaml` y activa la aplicación, lo que corre la migración y el paso de reparación, igual que el `occ app:enable` de un establecimiento |
| `instance-occ` | Corre un comando `occ` en la instancia, pasado en `CMD` |
| `smoke` | Prueba contra la instancia el cableado que ninguna prueba unitaria ve |
| `openapi` | Regenera `openapi.json` desde los atributos y comentarios de `ApiController` |
| `instance-down`, `instance-clean` | Detiene la instancia; la borra junto con su base de datos |
| `aps-sync`, `aps-drift` | Copia aps-common; prueba que las copias están al día |

Cada instancia se publica solo en loopback y en su propio puerto: territorio en 8083, farmacia en 8090 y estadistica en 8092.

Después de activar la aplicación, `instance-up` reinicia el servidor web: los procesos web guardan en APCu, por una hora, las rutas y el estado de las aplicaciones activas, y `occ` corre en la CLI, que no puede invalidar esa caché. Sin el reinicio, cada ruta de la aplicación responde 404 en una instancia nueva.

La suite de integración corre dentro de la instancia contra su PostgreSQL real con el objetivo `integration`, después de `deps` e `instance-up`; ningún job de CI la corre.

Las compuertas de la plantilla están en {doc}`calidad`.

### 6. La entrada a la suite

Para entrar en la suite, la aplicación publica versiones firmadas desde su propio repositorio con el flujo compartido de la organización, y su fila del manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio) la declara. `aps/pins.json`, también en gestion-aio, fija la etiqueta de su publicación: al construir la imagen de Nextcloud, la suite comprueba esa publicación y la incluye, y el paso «Aplicaciones» del Provisionador la activa. Un establecimiento la recibe así, nunca desde la tienda de aplicaciones.

Toda aplicación de la suite se declara en `componentes.yml` de este sitio.

## Resultado

La aplicación pasa sus compuertas, la imagen de Nextcloud de la suite la trae desde su propia release firmada, y su contrato OCS vive en el `openapi.json` del repositorio de cada aplicación.

### Deuda y límites

- El CI de epidemiologia no comprueba la deriva de aps-common.
- La suite de integración no corre en CI.
- La suite trae la versión de cada aplicación que fija `aps/pins.json`, que queda atrás de su `main` hasta que una versión de la suite fije una publicación nueva.
