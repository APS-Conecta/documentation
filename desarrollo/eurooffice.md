---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [gestion-aio, eurooffice]
perfil: Desarrolladores
version: Euro-Office 11.0.11
resumen: "Desarrollo de Euro-Office: qué cambia el fork, cómo traer lo nuevo del original y cómo preparar, cambiar, probar, publicar y corregir la aplicación."
---
# eurooffice

Euro-Office es el conector que abre los documentos, planillas y presentaciones de Archivos en el editor en línea.
Es un fork: el original es [Euro-Office/eurooffice-nextcloud](https://github.com/Euro-Office/eurooffice-nextcloud).

Esta página describe la versión 11.0.11. Al escribirla, la rama `main` agregaba solo documentación, comprobaciones de CI y `NOVEDADES.md`.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 33 a 36, bajo AGPL-3.0-only. CI revisa su PHP con las versiones 8.1 a 8.4. Viene en la imagen de la suite, en la versión que fija [`aps/pins.json`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/pins.json), y la suite la configura. {doc}`/administracion/oficina/index` dice qué ajustes escribe la suite y qué datos se guardan.

El conector no edita: entrega cada documento al servidor de documentos ([Euro-Office DocumentServer](https://github.com/Euro-Office/DocumentServer)), que muestra el editor y devuelve los cambios. Los dos firman sus solicitudes con la misma clave (JWT).

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Editor | `lib/Controller/EditorController.php`, `src/editor.js` | Abre la página del editor. `EditorApiController.php` arma su configuración. |
| Regreso de los cambios | `lib/Controller/CallbackController.php` | Recibe el documento del servidor de documentos y lo guarda. |
| Interfaz en Archivos | `src/main.js`, `src/viewer.js`, `src/share.js` | Las acciones de Archivos, el visor y los permisos al compartir. |
| Ajustes | `lib/AppConfig.php`, `src/settings.js` | Leen y guardan las direcciones, la clave y los formatos. |
| Conexión | `lib/DocumentService.php`, `lib/Cron/EditorsCheck.php`, `lib/Command/DocumentServer.php` | Hablan con el servidor de documentos y comprueban que responde. |
| Plantillas y formatos | `assets/` | Dos submódulos de Git del original. |

### Qué cambiamos

El fork parte de la versión 11.0.7 del original ([`aa3ee3f`](https://github.com/Euro-Office/eurooffice-nextcloud/commit/aa3ee3f136b60d74e5e5688658191bc28aa2742a)) y de los 28 commits que la siguen en su rama `main`, hasta [`c36d8fa`](https://github.com/Euro-Office/eurooffice-nextcloud/commit/c36d8fae908b5298788f5f57933493bcbb20f3cd).

| Cambio | Dónde |
|---|---|
| La aplicación y su sección en la administración se llaman «Euro-Office» | `appinfo/info.xml`, `lib/AdminSection.php` |
| El editor abierto en la misma pestaña deja visible la barra superior de la suite | `css/main.css` |
| La dirección interna del servidor de documentos termina siempre en una sola barra | `lib/AppConfig.php`, `normalizeDocumentServerUrl()` |
| El selector del editor no ofrece «Assistant», que la suite no trae | `src/smartpicker.js`, `src/editor.js`, `lib/Controller/EditorController.php` |
| Se publica firmada en este repositorio, no en la tienda de aplicaciones | `.github/workflows/release.yml` |

El `README.md` de la raíz y `RELEASING.md` son los del original, sin cambios. La página de entrada del fork es [`.github/README.md`](https://github.com/APS-Conecta/eurooffice/blob/main/.github/README.md).

### Lo que se rompe con facilidad

- **Las etiquetas.** El fork y el original usan los mismos nombres para versiones distintas: `v11.0.7` no es el mismo commit en los dos. Trae el original con `--no-tags`.
- **La barra superior.** `css/main.css` la descuenta con `--header-height`. Si el original cambia el modo de la misma pestaña, el editor puede volver a taparla.
- **`firebase/php-jwt`.** `composer install` la copia en `lib/Vendor/` con otro espacio de nombres, para que no choque con la de otra aplicación. Usa siempre `OCA\Eurooffice\Vendor\Firebase\JWT`.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/eurooffice`.

## Deuda técnica y límites

- Las pruebas de navegador cubren solo los PDF. Los demás formatos se revisan a mano.
- El fork existe porque el responsable lo prefiere a la copia de la tienda. Se retira si vuelve a preferir esa copia; [`aps/keep-list.txt`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/keep-list.txt), en gestion-aio, lo registra.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/eurooffice.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/eurooffice>
```

## Preparar el entorno

Necesitas Git, Docker, Node.js 24 con npm 11.3 o posterior, Composer 2, PHP 8.2 a 8.4 con SQLite, y [PHP_CodeSniffer](https://github.com/PHPCSStandards/PHP_CodeSniffer) (`phpcs`).

Las pruebas de PHP corren dentro del código de un servidor {vendor}`Nextcloud`, así que el repositorio se clona en su carpeta `apps/`.

1. Clona el servidor:

   ```console
   git clone --depth 1 --branch stable34 --recurse-submodules --shallow-submodules https://github.com/nextcloud/server.git nextcloud
   ```

2. Entra en su carpeta: `cd nextcloud`.
3. Instálalo con SQLite: `php occ maintenance:install --admin-pass admin`.
4. Instala PHPUnit: `composer install --working-dir vendor-bin/phpunit`.
5. Clona el fork con sus submódulos: `git clone --recurse-submodules https://github.com/APS-Conecta/eurooffice.git apps/eurooffice`.
6. Entra en su carpeta: `cd apps/eurooffice`.
7. Instala las dependencias de JavaScript: `npm ci`.
8. Compila la interfaz: `npm run build`.
9. Instala las dependencias de PHP: `composer install`.
10. Activa la aplicación: `php ../../occ app:enable eurooffice`.

El `README` lista las mismas revisiones, para un clon suelto, en {doc}`/_generated/inicio-rapido/eurooffice`.

### Abrir el editor

1. Levanta una suite de prueba con su servidor de documentos: `node playwright/start-nextcloud-server.mjs`. La primera vez descarga las dos imágenes.
2. Espera el mensaje `Euro-Office e2e environment is ready`.
3. Entra en `http://localhost:8089` con `admin` y `admin`, y abre un documento.
4. Para terminar, presiona `Ctrl+C`. Los dos contenedores se borran, con sus datos.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde. Cuanto menos se aparte del original, más fácil es traer su próxima versión.
4. Si cambiaste `src/`, compila con `npm run build` y recarga la página. Un cambio en PHP o en `css/` no necesita compilarse.
5. Si el cambio aparta al fork del original, agrega su línea «Respecto del original» en «Qué hace» de `.github/README.md`.
6. Escribe el título del pull request y de cada commit como [Conventional Commits](https://www.conventionalcommits.org), en inglés. Dos comprobaciones lo exigen.

### Traer una versión nueva del original

1. Agrega el original: `git remote add upstream https://github.com/Euro-Office/eurooffice-nextcloud.git`.
2. Trae su rama, sin sus etiquetas: `git fetch --no-tags upstream main`.
3. Mira qué llega: `git log --oneline HEAD..upstream/main`.
4. Crea una rama: `git switch -c chore/<incidencia>-upstream`.
5. Fusiona: `git merge --no-commit upstream/main`.
6. Si Git marca un conflicto en un archivo que el fork borró, vuelve a borrarlo con `git rm <archivo>`: son los flujos de la tienda y de las traducciones, y `CODEOWNERS`.
7. Resuelve los demás conflictos: toma lo del original y conserva los cambios de «Qué cambiamos» y la línea `/NOVEDADES.md` de `.nextcloudignore`.
8. En `CHANGELOG.md`, deja las secciones del fork sobre las del original.
9. Actualiza los submódulos: `git submodule update --init --recursive`.
10. Comprueba lo que queda distinto: `git diff --stat upstream/main`. Debe ser lo de «Qué cambiamos», más la documentación y los flujos de CI del fork.
11. Confirma la fusión: `git commit -m "chore(upstream): merge Euro-Office/eurooffice-nextcloud main"`.
12. Corre todas las suites de «Probar».
13. Fusiona el pull request con un commit de fusión, no con `squash`: así la próxima vez Git parte de aquí.

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| PHP | `tests/unit/lib/`, con PHPUnit |
| Una función de JavaScript | `src/<archivo>.spec.js`, con Vitest |
| Lo que ve una persona | `playwright/e2e/`, en un navegador, contra un servidor de documentos real |

Desde `apps/eurooffice`:

1. Corre las pruebas de PHP: `composer test`. Para una sola clase: `composer test -- --filter AppConfigTest`.
2. Corre las de JavaScript: `npm test`.
3. Revisa el estilo de JavaScript: `(cd src && ESLINT_USE_FLAT_CONFIG=false npx eslint *.js)`. Los avisos (`warning`) no la hacen fallar.
4. Revisa el de CSS: `npx stylelint $(git ls-files css)`. Lee solo los archivos versionados, no los que deja la compilación en `css/`.
5. Revisa la sintaxis de PHP: `find appinfo lib templates tests -name '*.php' -print0 | xargs -0 -n1 php -l > /dev/null`.
6. Revisa el estilo de PHP: `phpcs --standard=./ruleset.xml --extensions=php,module,inc,install --ignore=node_modules,bower_components,vendor,3rdparty,Migration --warning-severity=0 ./`.
7. Instala el navegador de las pruebas, una vez: `npx playwright install chromium`.
8. Corre las pruebas de navegador: `npm run test:e2e`. Levanta y borra sus propios contenedores, y tarda unos 5 minutos.

Para una sola prueba de navegador: `npx playwright test -g "from a public link"`.

Cada pull request repite estas pruebas en los flujos de [`.github/workflows/`](https://github.com/APS-Conecta/eurooffice/tree/main/.github/workflows); las de PHPUnit corren solo si cambia uno de los archivos que lista `phpunit.yml`, y lo hacen con cada versión de la plataforma que admite `info.xml`.

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/eurooffice#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Elige la versión: un parche por encima de la mayor entre la última etiqueta del fork y la del original que incorpora.
2. Escríbela en `appinfo/info.xml`. La de `package.json` es la del original y no cambia.
3. Agrega la sección de la versión al principio de `CHANGELOG.md`, en inglés.
4. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
5. Fusiona el pull request con esos cambios.
6. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
7. Crea la etiqueta: `git tag -a v<versión> -m v<versión>`.
8. Súbela: `git push origin v<versión>`.
9. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
10. Comprueba los archivos publicados: `gh release view -R APS-Conecta/eurooffice`. Son `eurooffice.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
11. Agrega la versión a {doc}`/proyecto/novedades/eurooffice`, en este sitio.

Los establecimientos la reciben con la versión de la suite que la fije en `aps/pins.json`.

## Corregir una falla

1. Busca la falla en las [incidencias del original](https://github.com/Euro-Office/eurooffice-nextcloud/issues). Si allí está corregida, trae esa versión.
2. Reproduce la falla en la suite de prueba de «Abrir el editor».
3. Lee sus registros: `docker exec --user www-data nextcloud-e2e-test-server_eurooffice php occ log:tail 20`.
4. Escribe una prueba que falle por esa causa. La tabla de «Probar» dice dónde.
5. Corrige la causa.
6. Corre todas las suites de «Probar».
7. Abre un pull request que cierre la incidencia.

| Lo que ves | Qué hacer |
|---|---|
| ESLint dice `Cannot find package '@eslint/compat'` | Leyó la configuración del servidor que contiene al fork. Antepón `ESLINT_USE_FLAT_CONFIG=false`. |
| Stylelint informa cientos de errores | Está leyendo los archivos compilados de `css/`. Pásale solo los versionados, como en «Probar». |
| Las pruebas de `TemplateManagerTest` no encuentran las plantillas | Faltan los submódulos. Corre `git submodule update --init --recursive`. |
| Una prueba de navegador falla por tiempo (`Timeout … exceeded`) | Un equipo muy cargado puede causarlo. Repite solo esa prueba. |
| Quedaron contenedores de una prueba interrumpida | Corre `docker rm -f nextcloud-e2e-test-server_eurooffice nextcloud-e2e-eurooffice-documentserver`. |
