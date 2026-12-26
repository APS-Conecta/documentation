---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [gestion-aio, side_menu]
perfil: Desarrolladores
version: Custom Menu 6.2.2
resumen: "Desarrollo del menú de la suite: qué cambia el fork, cómo traer lo nuevo del original y cómo preparar, cambiar, probar, publicar y corregir la aplicación."
---
# side_menu

Custom Menu es el menú de aplicaciones que se abre arriba a la izquierda.
Es un fork: el original es [deblan/side_menu](https://gitnet.fr/deblan/side_menu), de Simon Vieille.

Esta página describe la rama `main`. La última versión publicada, 6.2.2, parte del original 6.2.0 y trae la interfaz ya compilada en el repositorio. `main` parte del original 6.2.1, compila la interfaz desde `src/` y corrige el botón, el foco y el interruptor del menú; esos cambios sin publicar están en [`changelog.d/`](https://github.com/APS-Conecta/side_menu/tree/main/changelog.d).

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 y 35 para PHP 8.1 a 8.5, bajo AGPL-3.0-or-later. Viene en la imagen de la suite, en la versión que fija [`aps/pins.json`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/pins.json). El glosario del repositorio es [`CONTEXT.md`](https://github.com/APS-Conecta/side_menu/blob/main/CONTEXT.md).

El violeta de la marca es configuración, no código: la suite escribe `background-color` y `background-color-to`. {doc}`/administracion/componentes-de-fondo` explica las opciones y qué se guarda.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Menú | `src/menu.js`, `src/menus/` | Se carga en cada página. `MenuContainer.vue` muestra una de las tres formas del menú, y `StandardMenu.vue`, los íconos de la barra superior. |
| Páginas de ajustes | `src/pages/`, `lib/Settings/` | La de la administración y la de cada persona. |
| Lista de aplicaciones | `lib/Service/AppRepository.php`, `lib/Controller/NavController.php` | Reúnen las aplicaciones que puede abrir la persona, por categoría. |
| Colores | `lib/Controller/CssController.php`, `templates/css/stylesheet.php` | Escriben la hoja de estilos con los colores guardados. |
| Ajustes | `lib/Service/ConfigProxy.php` | Lee los de la administración y los de la persona. Con `force`, solo valen los primeros. |

Las rutas están en el atributo `#[FrontpageRoute]` de cada controlador; no hay `appinfo/routes.php`.

### Qué cambiamos

La base es la versión 6.2.1 del original, commit [`07493d0`](https://gitnet.fr/deblan/side_menu/commit/07493d02a820e124edca4492b6d930627ea55567). El historial del fork no contiene los commits del original: empieza en su paquete publicado.

| Cambio | Dónde |
|---|---|
| Tipos estrictos y comparaciones estrictas | Los 17 archivos de `lib/` |
| Sin sesión iniciada, las rutas responden una lista vacía o llevan a Archivos | `AppController.php`, `PersonalSettingController.php` |
| El botón del menú está aunque la lista de aplicaciones no llegue | `src/menus/MenuContainer.vue`, `src/store/nav.js` |
| Al abrir el menú, el foco pasa a la primera aplicación, y al cerrarlo vuelve | `src/menus/` |
| La página de cada persona dice si su menú está encendido, también si nunca lo cambió | `lib/Controller/PersonalSettingController.php` |
| Paquetes de JavaScript al día | `package-lock.json` |
| Se publica firmada en este repositorio, sin la firma del original | `.github/workflows/release.yml`, `.nextcloudignore` |

### Lo que se rompe con facilidad

- **Las etiquetas.** El fork y el original usan los mismos nombres para versiones distintas: la `v6.2.1` del fork trae el original 6.2.0. Trae las del original con otro nombre, como en «Traer una versión nueva del original».
- **`js/`.** No se versiona: el empaquetador rechaza un repositorio que lo contenga.
- **`package-lock.json`.** Instala siempre con `npm ci`. `npm install` mueve paquetes que el original fija.
- **Un archivo nuevo de desarrollo en la raíz.** Si no tiene su línea en `.nextcloudignore`, llega a los establecimientos.
- **Una entrada cuyo identificador no es el de su aplicación.** El menú muestra una aplicación instalada si su entrada se llama `<id>` o `<id>_index`. Cualquier otra, como la de un sitio externo, no aparece hasta que tiene su regla en `AppRepository::getVisibleApps()`.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/side_menu`.

## Deuda técnica y límites

- No hay pruebas automáticas: CI solo compila y empaqueta. Cada cambio se revisa a mano en un navegador.
- `npm run lint` termina con 21 errores que vienen del original y no corre en CI.
- El fork existe porque el responsable lo prefiere a la copia de la tienda. Se retira si vuelve a preferir esa copia; [`aps/keep-list.txt`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/keep-list.txt), en gestion-aio, lo registra.

Sus rutas:

```{include} ../_generated/attach/side_menu.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/side_menu>
```

## Preparar el entorno

Necesitas Git, Docker y Node.js 24. Para empaquetar, además, `bash`, `python3` y `rsync`.

1. Sigue los pasos de {doc}`/_generated/inicio-rapido/side_menu`, que vienen del `README`. Dejan la interfaz compilada en `js/` y el paquete en `../dist`.
2. Levanta una instancia desechable que lee tu clon:

   ```console
   docker run -d --name side-menu -p 127.0.0.1:8088:80 -e SQLITE_DATABASE=nextcloud -e NEXTCLOUD_ADMIN_USER=admin -e NEXTCLOUD_ADMIN_PASSWORD=admin -v "$PWD:/var/www/html/custom_apps/side_menu:ro" nextcloud:34-apache
   ```

3. Espera hasta que `http://localhost:8088` muestre la página de inicio de sesión.
4. Activa la aplicación: `docker exec --user www-data side-menu php occ app:enable side_menu`.
5. Reinicia la instancia, que guarda las rutas anteriores en memoria: `docker restart side-menu`.
6. Entra en `http://localhost:8088` con `admin` y `admin`.

Para verla con el color de la suite:

```console
docker exec --user www-data side-menu php occ config:app:set side_menu background-color --value "#5315a8"
```

Para borrar la instancia y sus datos: `docker rm -f -v side-menu`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Haz el cambio más pequeño que resuelve la incidencia. Cuanto menos se aparte del original, más fácil es traer su próxima versión.
3. Lleva el cambio a la instancia, según la tabla que sigue.
4. Da formato solo a los archivos que cambiaste: `npx prettier --write <archivo>`. `npm run format` reescribe también archivos que el original dejó sin formato.
5. Anota el cambio en `changelog.d/<incidencia>.md`, en inglés, bajo su título: `### Added`, `### Changed`, `### Fixed` o `### Removed`.
6. Si el cambio aparta al fork del original, agrega su línea «Respecto del original» en «Qué hace» de `.github/README.md`.

| Si cambiaste | Haz |
|---|---|
| `src/` | `npm run build` y recarga la página. Con `npm run watch` se compila al guardar. |
| PHP en `lib/` o `templates/` | Espera un minuto y recarga: el servidor web revisa los archivos cada 60 segundos. |
| Una ruta | `docker restart side-menu`. |

### Traer una versión nueva del original

Los pasos nombran `<base>`, la versión del original que trae el fork, y `<nueva>`, la que entra.

1. Agrega el original: `git remote add upstream https://gitnet.fr/deblan/side_menu.git`.
2. Trae sus etiquetas con otro nombre: `git fetch --no-tags upstream '+refs/tags/*:refs/tags/upstream/*'`.
3. Mira qué cambia: `git diff --stat upstream/v<base> upstream/v<nueva>`.
4. Crea una rama: `git switch -c feat/<incidencia>-upstream-<nueva>`.
5. Aplica el código sobre el del fork. Git marca los conflictos en los archivos:

   ```console
   git diff upstream/v<base> upstream/v<nueva> -- lib src templates img package.json package-lock.json webpack.config.js webpack.rules.js .eslintrc.js .prettierrc.json | git apply --3way
   ```

6. Resuelve los conflictos con lo del original, sin perder los cambios de «Qué cambiamos».
7. Descarga el paquete del original, que trae las traducciones compiladas:

   ```console
   mkdir ../original && curl -fsSL https://gitnet.fr/deblan/side_menu/releases/download/v<nueva>/side_menu_v<nueva>.tar.gz | tar -xz -C ../original
   ```

8. Copia sus traducciones y su biblioteca: `cp -r ../original/side_menu/l10n ../original/side_menu/vendor .`.
9. Copia la sección nueva de su `CHANGELOG.md` bajo la línea `---` del nuestro.
10. En `appinfo/info.xml`, toma lo que cambió el original, menos `<version>`, que es la del fork.
11. Declara tipos estrictos en cada archivo nuevo de `lib/`.
12. Actualiza la versión de base en `AGENTS.md`, `CONTEXT.md` y `.github/README.md`.
13. Sigue los pasos de «Probar».

## Probar

1. Revisa la sintaxis de PHP: `find lib templates -name '*.php' -print0 | xargs -0 -n 1 php -l`. Sin PHP en tu equipo, córrela en la instancia: `docker exec -w /var/www/html/custom_apps/side_menu side-menu sh -c "find lib templates -name '*.php' -print0 | xargs -0 -n 1 php -l"`.
2. Compila la interfaz: `npm ci --ignore-scripts && npm run build`.
3. Empaqueta como lo hace cada pull request: `rm -rf ../dist && bash ../aps-github/scripts/pack-app.sh pack side_menu . ../dist`.
4. En la instancia, abre el menú con su botón y con `Ctrl+O`, busca una aplicación y entra en ella.
5. Repite con cada forma del menú, que se elige en {guilabel}`Configuraciones de administración` › {guilabel}`Menú personalizado`, en una ventana ancha y en una angosta.
6. Guarda un cambio en esa página y otro en la de tu cuenta, y recarga para ver que quedan.
7. Mira los registros: `docker exec --user www-data side-menu php occ log:tail 20`. No debe haber errores de `side_menu`.
8. Escribe en el pull request qué revisaste a mano.

Cada pull request compila, comprueba `NOVEDADES.md` y empaqueta en [`release.yml`](https://github.com/APS-Conecta/side_menu/blob/main/.github/workflows/release.yml). Las reglas para agentes se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/side_menu/blob/main/.github/workflows/aps-agent-rules.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/side_menu#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Escribe la versión nueva en `appinfo/info.xml`, mayor que la última del fork.
2. Pasa las notas de `changelog.d/` a la sección de la versión en `CHANGELOG.md`, y borra esos archivos.
3. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
4. Fusiona el pull request con esos cambios.
5. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
6. Crea la etiqueta: `git tag v<versión>`.
7. Súbela: `git push origin v<versión>`.
8. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
9. Comprueba los archivos publicados: `gh release view -R APS-Conecta/side_menu`. Son `side_menu.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
10. Agrega la versión a {doc}`/proyecto/novedades/side_menu`, en este sitio.

Los establecimientos la reciben con la versión de la suite que la fije en `aps/pins.json`.

## Corregir una falla

1. Busca la falla en las [incidencias del original](https://gitnet.fr/deblan/side_menu/issues). Si allí está corregida, trae esa versión.
2. Reproduce la falla en la instancia.
3. Mira la consola del navegador y los registros: `docker exec --user www-data side-menu php occ log:tail 20`.
4. Corrige la causa.
5. Sigue los pasos de «Probar».
6. Anota la corrección en `changelog.d/<incidencia>.md`, bajo `### Fixed`.
7. Abre un pull request que cierre la incidencia.

| Lo que ves | Qué hacer |
|---|---|
| Las rutas de `side_menu` responden 404 | La instancia guarda las rutas anteriores. Corre `docker restart side-menu`. |
| El menú no aparece | Falta la interfaz compilada. Corre `npm run build`. |
| Un cambio de color no se ve | El color del modo oscuro es otro ajuste, `dark-mode-background-color`. |
| `npm ci` avisa `EBADENGINE` | Son paquetes del original que piden Node.js 20. La compilación funciona con la versión 24. |
| «port is already allocated» al levantar la instancia | Otro programa usa el puerto 8088. Cambia ese número en la orden y en la dirección. |
