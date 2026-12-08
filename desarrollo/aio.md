---
tipo: referencia
audiencia: desarrollo
apps: [gestion-aio]
resumen: "Cómo se mantiene el fork de nextcloud/all-in-one en gestion-aio: un solo árbol, la lista de diferencias con upstream, las compuertas y la fusión de upstream."
---
# AIO

## Resumen


El fork de [nextcloud/all-in-one](https://github.com/nextcloud/all-in-one) desde el que se construyen las imágenes propias de la suite vive en el repositorio [APS-Conecta/gestion-aio](https://github.com/APS-Conecta/gestion-aio), junto con el paquete del host y la cadena de publicación. Lo que los cambios del fork hacen en una instalación está en {doc}`/administracion/aio`; esta página describe cómo se mantiene el fork, y gestion-aio tiene su propia referencia en {doc}`/desarrollo/gestion-aio`.

El fork sigue una regla única: `main` es **un solo árbol** —la historia de upstream más los cambios del fork como bytes confirmados, de primera clase—. Los cambios no viajan como archivos aparte ni por ramas de integración: cada cambio es un commit del propio árbol, y una versión de upstream llega como llega cualquier cambio, con una fusión deliberada en `main`, y después una versión corriente. `aps/keep-list.txt` nombra cada ruta donde el fork difiere de upstream, con su razón.

`main` nunca recibe envíos forzados: es de solo anexo y un retroceso es un revert. Cambiar un archivo que upstream distribuye es editar el archivo y agregar su fila a `aps/keep-list.txt`, que la compuerta de conformidad exige.

El fork conserva sin cambios el `LICENSE` de upstream, el texto de la GNU Affero General Public License versión 3. Su licencia es `AGPL-3.0-or-later`: la declaran la portada del repositorio, el encabezado SPDX que su `AGENTS.md` pide en cada archivo nuevo y el de archivos de upstream como `php/src/Data/OfficeSuite.php`. La página de AIO enlaza el repositorio gestion-aio como su código fuente.

## Tabla

### El árbol y sus piezas

| Ruta | Contenido | Quién la escribe |
|---|---|---|
| `main` | La historia de upstream más los cambios del fork como bytes confirmados | La fusión deliberada de upstream, y los cambios propios por pull request |
| `readme.md` | El README de upstream, sin cambios | La fusión de upstream |
| `php/` | La página de AIO —la interfaz del contenedor maestro— de upstream, con los cambios que nombra `aps/keep-list.txt` | Pull request |
| `Containers/` | Los Dockerfiles de los servicios de AIO, con los cambios que nombra `aps/keep-list.txt` | Pull request |
| `aps/` | La capa APS, cuyas rutas describe {doc}`/desarrollo/gestion-aio` | Pull request |
| `.github/workflows/` | Los flujos `aps-*`; los de upstream están desactivados | Pull request |

### Las compuertas

`aps/gates/run.sh` ejecuta las compuertas estáticas, las pruebas de la API del asistente y las del servicio de nombres tal como las corre el job «Static gates» de `aps-gates.yml`, y se detiene en la primera que falla. Las reglas de cada compuerta están en el encabezado de su archivo:

| Compuerta | Archivo |
|---|---|
| Conformidad con upstream | [`aps/gates/conformance.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/conformance.py) |
| Códigos DEIS | [`aps/gates/deis_codes.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/deis_codes.py) |
| Manifiesto de la suite | [`aps/gates/manifest.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/manifest.py) |
| Marca | [`aps/gates/brand.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/brand.py) |
| Publicación | [`aps/gates/release.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/release.py) |
| Ventana de mantenimiento | [`aps/gates/maintenance_window.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/maintenance_window.py) |
| Imágenes fijadas | [`aps/gates/pins.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/pins.py) |
| Estilo de código | [`aps/gates/style.sh`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/gates/style.sh) |

## Notas

### La fusión de upstream

Una versión de upstream llega como una fusión deliberada en `main`, resuelta a mano cuando hace falta, nunca un envío forzado. La compuerta de conformidad compara el árbol con la base de upstream que nombra el encabezado de `aps/keep-list.txt`.

Nada fusiona upstream ni publica una versión por su cuenta: una versión se publica cuando alguien despacha `aps-release.yml` desde `main` con su número.

### La suite Playwright de la página de AIO

La suite Playwright de la página de AIO (`php/tests`) es la de upstream, sin cambios.

### Contribuir

El `AGENTS.md` del repositorio lleva las reglas del fork: commits convencionales cuyo ámbito nombra el componente y el tráiler `Assisted-by` en cada commit asistido. Los problemas abiertos viven en el gestor de issues; {doc}`/proyecto/errores-conocidos` reúne los de la suite.

### Deuda técnica y límites

- **La fusión es manual y deliberada.** Nadie automatiza la llegada de upstream: si publica una corrección, la organización decide la fusión y la versión que la lleva.
- **Textos nuevos de upstream.** Una fusión que agrega textos en inglés a la página de AIO los deja en inglés.
- **Límites de la instalación.** Los que ve un establecimiento, como los mensajes PHP en inglés, están en {doc}`AIO </administracion/aio>`.
