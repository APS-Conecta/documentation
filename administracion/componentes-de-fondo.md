---
tipo: guia
audiencia: administracion
apps: [gestion-aio, side_menu, files-fulltextsearch, files-upload-guard]
resumen: "El menú de aplicaciones, la búsqueda en archivos y la protección de cargas: qué hace cada uno, cómo comprobar que funciona y qué hacer si falla."
perfil: Administradores de la suite en el establecimiento
version: Custom Menu 6.3.0, Búsqueda en archivos 34.0.5 y Protección de cargas 0.1.4
---
# Menú, búsqueda en archivos y protección de cargas

Estos tres componentes trabajan sin que nadie los abra. Esta guía explica cómo comprobar cada uno y qué hacer si falla.

| Componente | Qué hace | Cómo aparece en {guilabel}`Aplicaciones` |
|---|---|---|
| Menú de aplicaciones | Muestra, arriba a la izquierda, las aplicaciones de cada persona, con el color de la suite. | {guilabel}`Custom menu` |
| Búsqueda en archivos | Encuentra un documento por las palabras de su contenido, en la búsqueda de la barra superior. | {guilabel}`Full text search`, {guilabel}`Full text search - Elasticsearch Platform` y {guilabel}`Full text search - Files` |
| Protección de cargas | Conserva el archivo anterior cuando la suite rechaza el que lo reemplaza, por ejemplo si el antivirus lo encuentra infectado. | {guilabel}`Protección de cargas` |

La suite los instala, configura y actualiza. La búsqueda usa además un contenedor propio, `nextcloud-aio-fulltextsearch`, con el motor Elasticsearch.

## Requisitos

- Una cuenta de administración de la suite.
- Para las órdenes, acceso con `sudo` al servidor.
- Para reiniciar, la frase de contraseña de la página de AIO. Está en el archivo de contraseñas de la {doc}`instalación </administracion/instalar-gestion-aio>`.
- Para comprobar la protección de cargas, la ayuda de otra persona con cuenta.

## Pasos

(componentes-activos)=
### Comprobar que están activos

1. En el servidor, pide la lista de las aplicaciones activas.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ app:list --enabled | grep -E 'side_menu|fulltextsearch|upload_guard'
   ```

   La respuesta tiene cinco líneas: `files_fulltextsearch`, `files_upload_guard`, `fulltextsearch`, `fulltextsearch_elasticsearch` y `side_menu`, cada una con su versión.

2. Si falta una de las tres de la búsqueda, {ref}`reinicia la suite <oficina-reiniciar>`. El inicio vuelve a activarlas.
3. Si falta `side_menu` o `files_upload_guard`, actívala: en el menú de tu cuenta, selecciona {guilabel}`Aplicaciones`.
4. Selecciona {guilabel}`Apps deshabilitadas`.
5. Junto a {guilabel}`Custom menu` o {guilabel}`Protección de cargas`, presiona {guilabel}`Activar`.

(componentes-menu)=
### Comprobar el menú

:::{figure} ../capturas/primeros-pasos-menu.png
:alt: El menú de aplicaciones abierto a la izquierda: arriba, el botón de cuadrados y el logotipo; debajo, el buscador y el botón para ordenar; después, las aplicaciones por nombre, con Inicio primero.

El menú de aplicaciones de un centro de ejemplo.
:::

1. Presiona el botón de cuadrados, arriba a la izquierda. Se abre el menú, de color violeta oscuro, con tus aplicaciones y con «Inicio» primero.
2. Si nadie lo ve, {ref}`comprueba que está activo <componentes-activos>`.

Cada persona puede apagar su menú. Si solo una no lo ve, estos pasos los hace ella, con su cuenta:

1. En el menú de la cuenta, selecciona {guilabel}`Ajustes`.
2. Selecciona {guilabel}`Menú personalizado`.
3. Enciende {guilabel}`Activar el menú personalizado`.
4. Presiona {guilabel}`Guardar`.

Las opciones para todo el personal están en {guilabel}`Configuraciones de administración`, en {guilabel}`Menú personalizado`. La suite solo fija el color, `#5315a8`; si lo cambias, queda tu cambio.

Las aplicaciones no se ordenan a mano, ni en esa página ni en la de cada persona. Cada persona elige en su propio menú {guilabel}`Por nombre` o {guilabel}`Más usadas`, también si activas {guilabel}`Forzar esta configuración a todos los usuarios`. Los órdenes hechos a mano en versiones anteriores siguen en la base de datos, pero nada los lee.

(componentes-busqueda)=
### Comprobar la búsqueda en archivos

:::{figure} ../capturas/componentes-busqueda.png
:alt: La búsqueda unificada con la palabra «zarapito» y un resultado bajo «Búsqueda de texto completo»: la frase del documento que la contiene y el nombre acta-de-ejemplo.docx.

Un documento encontrado por una palabra de su contenido.
:::

1. En {guilabel}`Archivos`, sube a tu carpeta personal un documento de prueba con una palabra poco común.
2. Espera unos 15 minutos. Una tarea agrega los documentos nuevos al índice con esa frecuencia.
3. En la barra superior, presiona el campo de búsqueda.
4. Escribe la palabra. El documento aparece bajo «Búsqueda de texto completo».
5. Borra el documento de prueba.

Si no aparece, revisa el motor en el servidor:

1. Mira el estado del contenedor. Si funciona, `STATUS` termina en `(healthy)`.

   ```console
   sudo docker ps --all --filter name=nextcloud-aio-fulltextsearch
   ```

2. Prueba el motor. La orden usa documentos propios y los borra al terminar.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ fulltextsearch:test
   ```

   Si funciona, cada prueba termina en `ok` y la última línea es `Unlocking process ok`. Si no, una termina en `fail` y sigue el motivo.

3. Si el contenedor o la prueba fallan, {ref}`reinicia la suite <oficina-reiniciar>`.
4. Si los dos están bien, completa el índice. La orden agrega lo que falta y reintenta lo que falló.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ fulltextsearch:index '{"errors": "reset"}' --no-readline
   ```

   Muestra su avance en pantalla. Al terminar, el último cuadro, `Errors`, dice `Error: 0/0`.

5. Repite la búsqueda.

:::{warning}
La clave del motor se lee en {guilabel}`Dirección del Servlet`, en {guilabel}`Configuraciones de administración` › {guilabel}`Búsqueda de texto completo`, y en la respuesta de `occ config:list`. No envíes una imagen ni un texto de esos lugares sin taparla.
:::

Qué encuentra la búsqueda por contenido:

- Texto, PDF, documentos de Office y de OpenDocument de menos de 20 MB. Un PDF escaneado, que solo contiene imágenes, no tiene texto que encontrar.
- Los archivos propios de cada persona y los que otra persona le compartió.
- **No encuentra el contenido de las carpetas de equipo.** Es una falla conocida, [gestion-aio#282](https://github.com/APS-Conecta/gestion-aio/issues/282), y encender {guilabel}`Carpetas de grupo` en los ajustes no la corrige. Esos documentos sí aparecen por su nombre, bajo «Archivos».

(componentes-cargas)=
### Comprobar la protección de cargas

La prueba usa un archivo inofensivo. La protección rechaza el reemplazo de un archivo en una carpeta donde la persona puede editar pero no crear, y el archivo debe quedar como estaba.

La otra persona prepara la carpeta, con su cuenta:

1. En {guilabel}`Archivos`, crea la carpeta `prueba-de-cargas`.
2. Sube a ella un archivo `prueba.txt` con cualquier texto.
3. Presiona {guilabel}`Opciones de compartir`, junto al nombre de la carpeta.
4. En «Recursos compartidos internamente», escribe el nombre de quien administra la suite y selecciónalo.
5. Elige {guilabel}`Permisos personalizados`.
6. Desmarca {guilabel}`Crear`.
7. Presiona {guilabel}`Guardar recurso compartido`.

Tú haces la prueba:

1. En el servidor, intenta reemplazar el archivo. Escribe tu cuenta en los dos lugares y la dirección de la suite; la orden pide tu contraseña.

   ```console
   curl --user <cuenta> --request PUT --data cambiado https://<dominio>/remote.php/dav/files/<cuenta>/Shared/prueba-de-cargas/prueba.txt
   ```

   Si la protección funciona, la respuesta dice «No se pudo preparar la carga. Contacta a la administración.».

2. En {guilabel}`Archivos`, abre `prueba.txt`, en la carpeta {guilabel}`Shared`. Conserva el texto original.
3. Pide a la otra persona que borre la carpeta.

Si la orden no responde nada y el archivo dice `cambiado`, la protección no actuó: revisa que {guilabel}`Crear` esté desmarcado y {ref}`que la aplicación esté activa <componentes-activos>`.

(componentes-datos)=
## Qué datos guarda

| Componente | Qué guarda | Dónde | Hasta cuándo |
|---|---|---|---|
| Menú | El color y las opciones para todo el personal. | En la base de datos, con los ajustes de las aplicaciones. | Hasta que alguien los cambia. |
| Menú | Lo que cada persona cambia en {guilabel}`Menú personalizado`. | En la base de datos, con las preferencias de su cuenta. | Hasta que se borra la cuenta. |
| Menú | El orden que elige cada persona. | En la base de datos, con las preferencias de su cuenta. | Hasta que se borra la cuenta. |
| Menú | Un puntaje por cada aplicación que abre la persona, y el número de la semana en que se actualizó. | En la base de datos, con las preferencias de su cuenta. | Hasta que se borra la cuenta. |
| Búsqueda | Una copia del texto de los documentos, con su nombre, su dueño, sus comentarios y las cuentas que los ven. | En el volumen `nextcloud_aio_elasticsearch`, del motor. | Unos 15 minutos después de borrar el documento. |
| Búsqueda | La lista de los archivos y su estado en el índice. | En la tabla `oc_fulltextsearch_index`. | Unos 15 minutos después de borrar el documento. |
| Búsqueda | La hora de cada ejecución de la tarea. | En la tabla `oc_fulltextsearch_ticks`. | La suite no la borra. |
| Protección de cargas | Nada. | — | — |

La copia de seguridad de cada noche incluye todos estos datos, también el índice de la búsqueda.

Los puntajes del menú solo sirven para {guilabel}`Más usadas`, y se cuentan aunque la persona use {guilabel}`Por nombre`. Con el menú apagado no se cuenta nada.
Ninguna pantalla los muestra, tampoco a la jefatura ni a quien administra, y no se guarda el día ni la hora de ninguna apertura. Quien tiene acceso al servidor o a su base de datos sí podría leerlos.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| Nadie ve el menú de aplicaciones | {ref}`Comprueba que está activo <componentes-activos>`. |
| Una persona no ve el menú | {ref}`Lo enciende en sus ajustes <componentes-menu>`. |
| Un documento no aparece al buscar una palabra de su contenido | Si es reciente, espera 15 minutos. Si está en una carpeta de equipo, búscalo por su nombre. Si no, {ref}`revisa el motor <componentes-busqueda>`. |
| No aparece «Búsqueda de texto completo» en ninguna búsqueda | El motor está detenido o falla, o tardó más de 90 segundos en responder al iniciar y la suite desactivó la búsqueda, sin avisar. {ref}`Revisa el motor <componentes-busqueda>`. |
| `There are no commands defined in the "fulltextsearch" namespace.` | La búsqueda está desactivada. {ref}`Reinicia la suite <oficina-reiniciar>`. |
| `Index is already running` | La tarea o una orden anterior está en curso. Espera a que termine y repite la orden. |
| «No se pudo preparar la carga. Contacta a la administración.» | El archivo anterior se conserva. La persona puede editar en esa carpeta, pero no crear: quien la comparte debe marcar {guilabel}`Crear`. |
| El problema sigue | Contacta a APS Conecta con la respuesta de la orden y la hora. |
