---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [files-fulltextsearch]
perfil: Desarrolladores
version: Búsqueda en archivos 34.0.6
resumen: "Desarrollo de la búsqueda en archivos: qué cambia el fork, cómo traer lo nuevo del original y cómo preparar, cambiar, probar, publicar y corregir."
---
# Búsqueda de contenido en Archivos

Esta aplicación entrega el contenido de los archivos al buscador, para encontrar un documento por sus palabras.
Es un fork: el original es [nextcloud/files_fulltextsearch](https://github.com/nextcloud/files_fulltextsearch).

Esta página describe la versión 34.0.6. Al escribirla, la rama `main` agregaba solo `NOVEDADES.md` y la comprobación que lo exige.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34, bajo AGPL-3.0-or-later. Su identificador es `files_fulltextsearch`. Viene en la imagen de la suite, en la versión que fija [`aps/pins.json`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/pins.json).

La búsqueda tiene tres aplicaciones. `fulltextsearch` lleva el índice y sus órdenes, `fulltextsearch_elasticsearch` habla con el motor, y esta es el proveedor de archivos: dice qué documentos hay, qué texto tienen y quién los puede leer. {doc}`/administracion/componentes-de-fondo` explica cómo comprobarla y qué se guarda.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Proveedor | `lib/Provider/FilesProvider.php` | La entrada: `fulltextsearch` le pide aquí los documentos, y le pasa cada resultado para completarlo. |
| Documentos | `lib/Service/FilesService.php` | Recorre los archivos de cada cuenta, extrae su texto y decide si un documento ya está al día. |
| Origen y acceso | `LocalFilesService.php`, `ExternalFilesService.php` y `GroupFoldersService.php`, en `lib/Service/` | Dicen de dónde viene un archivo y qué personas y grupos lo leen. |
| Resultados | `lib/Service/SearchService.php` | Completa cada resultado con el nombre, la ruta y el enlace. |
| Cambios | `lib/Listeners/` | Avisan al índice cuando un archivo o un recurso compartido cambia. |
| Ajustes | `lib/ConfigLexicon.php`, `src/`, `lib/Command/Configure.php` | Los ajustes, su página y su orden `occ`. |

### Qué cambiamos

La base es el commit [`26bd54d`](https://github.com/nextcloud/files_fulltextsearch/commit/26bd54ddcec5e26b1e5e905d7417910d2a6a0baf) de la rama `stable34` del original, tres commits después de su versión 34.0.2.

| Cambio | Dónde |
|---|---|
| Quien tiene un punto en su nombre de usuario encuentra sus archivos | Viene en la base: es la [corrección del original](https://github.com/nextcloud/files_fulltextsearch/pull/463) que su versión 34.0.2 no trae |
| Cada documento de una carpeta de equipo lleva los grupos de esa carpeta | `GroupFoldersService.php`, `FilesService.php` |
| Un documento sigue en el índice cuando la cuenta que lo indexó pierde el archivo | `FilesService::replaceLostOwner()` |
| El script heredado está en `src/legacy-files.js`, y la compilación lo copia a `js/files.js` | `src/`, `.github/workflows/release.yml` |
| Se publica firmada en este repositorio, con CI propia | `.github/workflows/` |

El `README.md` de la raíz es el del original, sin cambios. La página de entrada del fork es [`.github/README.md`](https://github.com/APS-Conecta/files-fulltextsearch/blob/main/.github/README.md).

### Lo que se rompe con facilidad

- **Quién lee un documento.** Lo decide lo que se escribió en el índice. Un cambio en el origen o en los grupos necesita una prueba con una cuenta que no debe encontrarlo.
- **Los documentos ya indexados.** Un cambio en lo que se guarda no los alcanza solo. `GroupFoldersService::isAccessUpToDate()` compara la carpeta y sus grupos, y `occ fulltextsearch:index` escribe de nuevo los que difieren.
- **Las opciones de un documento.** Se guardan en una columna de 511 caracteres. Por eso el índice lleva un resumen de los grupos y no sus nombres.
- **Las etiquetas.** El fork y el original usan los mismos nombres para versiones distintas: `v34.0.3` no es el mismo commit en los dos. Trae el original con `--no-tags`.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/files-fulltextsearch`.

## Deuda técnica y límites

- Admite solo la versión 34 de la plataforma. La 35 necesita partir de la rama `stable35` del original.
- CI no prueba la búsqueda completa, que necesita Elasticsearch: prueba lo que esta aplicación entrega.
- La versión 34.0.3 del original ya corrige los nombres de usuario con punto. El fork sigue por las carpetas de equipo.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/files-fulltextsearch.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/files-fulltextsearch>
```

## Preparar el entorno

Necesitas Git, Node.js 24 con npm 11.3 o posterior, Composer 2 y PHP 8.2 a 8.4 con SQLite.

Las pruebas corren dentro del código de un servidor {vendor}`Nextcloud`, así que el repositorio se clona en su carpeta `apps/`. Las versiones de estos pasos son las que fija [`ci.yml`](https://github.com/APS-Conecta/files-fulltextsearch/blob/main/.github/workflows/ci.yml); si allí cambian, usa esas.

1. Clona el servidor:

   ```console
   git clone --depth 1 --branch v34.0.7 --recurse-submodules --shallow-submodules https://github.com/nextcloud/server.git nextcloud
   ```

2. Entra en su carpeta: `cd nextcloud`.
3. Clona el fork con el identificador de la aplicación: `git clone https://github.com/APS-Conecta/files-fulltextsearch.git apps/files_fulltextsearch`.
4. Descarga las carpetas de equipo:

   ```console
   curl -fsSL https://github.com/nextcloud-releases/groupfolders/releases/download/v22.0.8/groupfolders-v22.0.8.tar.gz | tar -xz -C apps
   ```

5. Descarga la aplicación que lleva el índice:

   ```console
   curl -fsSL https://github.com/nextcloud-releases/fulltextsearch/releases/download/v34.0.3/fulltextsearch-v34.0.3.tar.gz | tar -xz -C apps
   ```

6. Instala el servidor con SQLite: `php occ maintenance:install --admin-pass admin`.
7. Activa las tres aplicaciones: `php occ app:enable groupfolders fulltextsearch files_fulltextsearch`.
8. Instala PHPUnit: `composer install --working-dir apps/files_fulltextsearch/vendor-bin/phpunit`.
9. Entra en la carpeta del fork: `cd apps/files_fulltextsearch`.
10. Instala las dependencias de JavaScript: `npm ci`.

El `README` lista las revisiones de un clon suelto en {doc}`/_generated/inicio-rapido/files-fulltextsearch`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde. Cuanto menos se aparte del original, más fácil es traer su próxima versión.
4. Si cambiaste `src/`, compila: `npm run build`.
5. Si cambiaste `src/legacy-files.js`, cópialo a su ruta: `install -m 644 src/legacy-files.js js/files.js`.
6. Anota el cambio en `changelog.d/<incidencia>.md`, en inglés.
7. Si el cambio aparta al fork del original, agrega su línea «Respecto del original» en «Qué hace» de `.github/README.md`.

### Traer una versión nueva del original

1. Agrega el original: `git remote add upstream https://github.com/nextcloud/files_fulltextsearch.git`.
2. Trae su rama, sin sus etiquetas: `git fetch --no-tags upstream stable34`.
3. Mira qué llega: `git log --oneline HEAD..upstream/stable34`.
4. Crea una rama: `git switch -c chore/<incidencia>-upstream`.
5. Fusiona: `git merge --no-commit upstream/stable34`.
6. Si vuelve un flujo del original a `.github/workflows/`, bórralo con `git rm -f <archivo>`. Del fork son `ci.yml`, `release.yml` y `aps-agent-rules.yml`.
7. Resuelve los demás conflictos: toma lo del original y conserva los cambios de «Qué cambiamos». En `appinfo/info.xml`, la versión es la del fork.
8. Confirma la fusión: `git commit`.
9. Comprueba lo que queda distinto en el código: `git diff --stat upstream/stable34 -- lib src appinfo`.
10. Corre todas las revisiones de «Probar».
11. Fusiona el pull request con un commit de fusión, no con `squash`: así la próxima vez Git parte de aquí.

Si el original ya trae uno de nuestros cambios, quita el nuestro.

## Probar

Las pruebas están en `tests/Service/`. Las de carpetas de equipo usan las funciones de `tests/GroupFoldersTestCase.php` para crear una carpeta y sus cuentas.

Desde `apps/files_fulltextsearch`:

1. Corre las pruebas: `vendor-bin/phpunit/vendor/bin/phpunit -c tests/phpunit.xml`. Para una sola clase, agrega `--filter GroupFoldersServiceTest`.
2. Revisa la sintaxis de PHP: `find lib -name '*.php' -print0 | xargs -0 -n 1 php -l`.
3. Instala las herramientas de estilo de PHP: `composer install`.
4. Revisa el estilo de PHP: `composer run cs:check`. Para corregirlo: `composer run cs:fix`.
5. Revisa el estilo de JavaScript: `npx eslint --ignore-pattern src/legacy-files.js`.
6. Revisa el de CSS: `npm run stylelint`.
7. Compila la interfaz: `npm run build`.

El paso 5 deja fuera el script heredado, que no sigue el estilo actual: con `npm run lint`, sus errores hacen fallar la revisión.

Cada pull request corre las pruebas en [`ci.yml`](https://github.com/APS-Conecta/files-fulltextsearch/blob/main/.github/workflows/ci.yml), y compila y empaqueta en [`release.yml`](https://github.com/APS-Conecta/files-fulltextsearch/blob/main/.github/workflows/release.yml). El estilo no se revisa en CI: los pasos 4 a 6 los corres tú.

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/files-fulltextsearch#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Escribe la versión nueva en `appinfo/info.xml`, mayor que la última del fork.
2. Pasa las notas de `changelog.d/` a la sección de la versión en `CHANGELOG.md`, y borra esos archivos.
3. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
4. Fusiona el pull request con esos cambios.
5. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
6. Crea la etiqueta: `git tag v<versión>`.
7. Súbela: `git push origin v<versión>`.
8. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
9. Comprueba los archivos publicados: `gh release view -R APS-Conecta/files-fulltextsearch`. Son `files_fulltextsearch.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
10. Agrega la versión a {doc}`/proyecto/novedades/files-fulltextsearch`, en este sitio.

Los establecimientos la reciben con la versión de la suite que la fije en `aps/pins.json`.

## Corregir una falla

1. Busca la falla en las [incidencias del original](https://github.com/nextcloud/files_fulltextsearch/issues). Si allí está corregida, trae esa versión.
2. Escribe una prueba que falle por esa causa, en `tests/Service/`.
3. Corrige la causa.
4. Corre todas las revisiones de «Probar».
5. Si la falla dejó mal los documentos ya indexados, comprueba con una prueba que `occ fulltextsearch:index` los corrige.
6. Anota la corrección en `changelog.d/<incidencia>.md`, bajo `### Fixed`.
7. Abre un pull request que cierre la incidencia.

| Lo que ves | Qué hacer |
|---|---|
| `files_fulltextsearch` no aparece entre las aplicaciones del servidor | La carpeta del clon debe llamarse `files_fulltextsearch`, con guion bajo. |
| Las pruebas no encuentran una clase de `OCA\GroupFolders` | Falta la aplicación de carpetas de equipo en `apps/`, o no está activa. Repite los pasos 4 y 7 de «Preparar el entorno». |
| `npm run lint` informa cientos de errores | Son del script heredado. Usa la orden de «Probar». |
