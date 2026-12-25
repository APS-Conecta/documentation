---
tipo: guia
audiencia: administracion
apps: [gestion-aio, eurooffice]
resumen: "Administrar Euro-Office: qué instala y configura la suite, cómo revisar la conexión, qué datos guarda y qué hacer si los documentos no abren."
perfil: Administradores de la suite en el establecimiento
version: Euro-Office 11.0.11
---
# Oficina

Euro-Office es el editor de documentos, hojas de cálculo y presentaciones de la suite. {doc}`/usuario/oficina` explica cómo lo usa el personal; esta guía explica cómo revisarlo y qué hacer cuando los documentos no abren.

La suite instala, configura y actualiza sus dos partes:

| Parte | Qué hace | Qué fija su versión |
|---|---|---|
| El conector: la aplicación «Euro-Office» (`eurooffice`) | Une Archivos con el editor. | `aps/pins.json`, en gestion-aio |
| El servidor de documentos: el contenedor `nextcloud-aio-eurooffice` | Muestra el editor en el navegador y recibe lo que cada persona escribe. | `php/containers.json`, en gestion-aio |

El conector es [APS-Conecta/eurooffice](https://github.com/APS-Conecta/eurooffice), el {doc}`fork de APS Conecta </desarrollo/eurooffice>`, y no la copia de la tienda de aplicaciones. Viene en la imagen de la suite, y cada inicio de la suite lo deja en la versión fijada. El servidor de documentos es el oficial de Euro-Office, en la imagen que publica Nextcloud AIO.

## Requisitos

- Una cuenta de administración de la suite.
- Para las órdenes, acceso con `sudo` al servidor.
- Para reiniciar, la frase de contraseña de la página de AIO. Está en el archivo de contraseñas de la {doc}`instalación </administracion/instalar-gestion-aio>`.

## Pasos

(oficina-revisar)=
### Revisar la conexión

La suite no avisa si el servidor de documentos deja de responder mientras está en marcha, y los avisos de {guilabel}`Vista general` no lo revisan. Haz esta revisión cuando alguien informe un problema.

1. En el servidor, mira el estado del contenedor. Si funciona, `STATUS` termina en `(healthy)`.

   ```console
   sudo docker ps --all --filter name=nextcloud-aio-eurooffice
   ```

2. Comprueba la conexión entre la suite y el servidor de documentos.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ eurooffice:documentserver --check
   ```

   Si funciona, la respuesta termina en `is successfully connected` y nombra la versión del servidor de documentos. Si no, empieza con `Error connection:` y sigue el motivo. Si dice que no hay órdenes `eurooffice`, el conector está desactivado: {ref}`reinicia la suite <oficina-reiniciar>`.

   Esta comprobación usa la dirección interna; no prueba la que usa el navegador.

3. Si hay un error, {ref}`compara los ajustes <oficina-ajustes>` con los de la suite.
4. Si los ajustes son los de la suite, {ref}`reiníciala <oficina-reiniciar>`.
5. Después de corregirlo, repite la comprobación. El conector recuerda el último resultado: mientras sea un error, los documentos no se abren en el editor y {guilabel}`Nuevo` no los ofrece.

Para ver los errores del conector, abre {guilabel}`Configuraciones de administración`, en el menú de tu cuenta, y selecciona {guilabel}`Registros`. Los suyos llevan `eurooffice` en {guilabel}`Aplicación`.

(oficina-reiniciar)=
### Reiniciar la suite

Cada inicio vuelve a escribir la dirección pública y la clave secreta de Euro-Office, y activa el conector si estaba desactivado.

1. Pide al personal que cierre sus documentos. Los cambios llegan al archivo cuando lo cierra la última persona.
2. En el menú de tu cuenta, selecciona {guilabel}`Configuraciones de administración`. Se abre {guilabel}`Vista general`.
3. Presiona {guilabel}`Abrir APS Conecta Gestión AIO ↗`.
4. Escribe la frase de contraseña en {guilabel}`Frase de contraseña`.
5. Presiona {guilabel}`Iniciar sesión`.
6. En «Contenedores», busca «EuroOffice». A su lado dice {guilabel}`En ejecución`, {guilabel}`Iniciando` o {guilabel}`Detenido`; ese enlace abre su registro.
7. Presiona {guilabel}`Detener contenedores`. La suite se detiene para todo el personal.
8. Presiona {guilabel}`Iniciar contenedores`. Si hay una actualización, el botón dice {guilabel}`Iniciar y actualizar contenedores`.
9. Cuando la suite abra, {ref}`revisa la conexión <oficina-revisar>`.

(oficina-ajustes)=
### Conocer los ajustes que escribe la suite

:::{figure} ../../capturas/oficina-ajustes.png
:alt: La página «Euro-Office» de Configuraciones de administración, con «Ajustes de servidor»: la dirección de Office, la clave secreta, vacía en esta imagen, y las direcciones internas.

La página del conector, con la clave secreta borrada de la imagen.
:::

1. En {guilabel}`Configuraciones de administración`, selecciona {guilabel}`Euro-Office`.
2. Compara cada ajuste con la tabla.

En «Ajustes de servidor», presiona {guilabel}`Guardar` solo para volver a un valor de la tabla: un valor equivocado deja a todo el personal sin editor.

| Ajuste | Clave | Valor de la suite | Si lo cambias |
|---|---|---|---|
| {guilabel}`Dirección de Office` | `DocumentServerUrl` | `https://<dominio>/eurooffice/` | Vuelve en el siguiente inicio |
| {guilabel}`Clave secreta` | `jwt_secret` | La que crea AIO | Vuelve en el siguiente inicio |
| {guilabel}`Encabezado de autenticación` | `jwt_header` | `AuthorizationJwt` | Queda tu cambio |
| {guilabel}`Dirección de Office para solicitudes internas del servidor` | `DocumentServerInternalUrl` | `http://nextcloud-aio-eurooffice/` | Queda tu cambio |
| {guilabel}`Dirección de servidor para solicitudes internas de Office` | `StorageUrl` | `http://nextcloud-aio-apache.nextcloud-aio:23973/` | Queda tu cambio |
| {guilabel}`Abrir archivo en la misma pestaña` | `sameTab` | Activado | Queda tu cambio |
| {guilabel}`Habilitar el uso compartido`, oculto mientras el anterior está activado | `enableSharing` | Desactivado | Queda tu cambio |
| `odt`, `ods` y `odp`, en los formatos que se abren y en los que se editan | `defFormats`, `editFormats` | Activados | Queda tu cambio |

- Un cambio que queda se conserva también al actualizar la suite. Para deshacerlo, escribe de nuevo el valor de la tabla y presiona el {guilabel}`Guardar` que sigue a ese ajuste.
- Los archivos `.odt`, `.ods` y `.odp` pueden perder parte de su formato al guardarse.
- {guilabel}`Activar la comprobación de conexión en segundo plano con los editores` aparece marcado, pero la suite deja esa comprobación apagada en cada inicio (`editors_check_interval` en `0`).

Los demás ajustes que escribe la suite están en {ref}`aprovisionamiento-suite`.

## Qué datos guarda

| Dato | Dónde queda | Hasta cuándo |
|---|---|---|
| El documento | En su carpeta de Archivos, como un archivo más. | Hasta que alguien lo borra. |
| Las versiones anteriores | Con las {doc}`versiones de los archivos </administracion/archivos/file-versioning>` de la suite. | Las borra la suite, como las de cualquier archivo. |
| El detalle de cada versión: quién la guardó, cuándo y qué cambió | En la carpeta de datos, en `<cuenta>/eurooffice/`; el de las carpetas de equipo, en `__groupfolders/eurooffice/`. | Hasta que se borra el documento o esa versión. |
| Una imagen de vista previa | Con las demás vistas previas de la suite, en `appdata_…/preview`. | Una tarea de la suite la borra cuando el documento ya no existe. |
| La clave que identifica al documento abierto | En la tabla `oc_eurooffice_filekey`. | Hasta que se guarda un cambio o se borra el documento. |
| Una copia de trabajo, con el nombre de quien edita | En el volumen `nextcloud_aio_eurooffice`, del servidor de documentos. | Está configurada para borrarse tras un día sin uso. |

- La copia de seguridad de cada noche incluye todo salvo la copia de trabajo.
- Las tablas `oc_eurooffice_permissions` y `oc_eurooffice_instance` guardan los permisos avanzados y el estado de los otros servidores con que se comparten documentos. Quedan vacías mientras no uses esas funciones.
- {guilabel}`Limpiar`, junto a {guilabel}`Guardar los metadatos de cada versión al editar el documento`, borra el detalle de las versiones de todo el personal. Los documentos y sus versiones anteriores quedan.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| {guilabel}`Nuevo` no ofrece {guilabel}`Nuevo documento`, o los documentos no se abren en el editor | {ref}`Revisa la conexión <oficina-revisar>`. |
| «No se puede acceder a Office. Por favor, contacta con admin» | El navegador no llega al servidor de documentos. {ref}`Revisa la conexión <oficina-revisar>`. Si no hay error, compara {guilabel}`Dirección de Office` con {ref}`la tabla <oficina-ajustes>`: si es distinta, {ref}`reinicia la suite <oficina-reiniciar>`, que vuelve a escribirla; si es la misma, contacta a APS Conecta. |
| La notificación «¡EuroOffice no se inició a tiempo!» | El servidor de documentos tardó más de 90 segundos en responder y la suite desactivó el conector. {ref}`Reinicia la suite <oficina-reiniciar>`. |
| «El 'token' de seguridad del documento tiene un formato incorrecto.» | La clave secreta del conector no es la del servidor de documentos. {ref}`Reinicia la suite <oficina-reiniciar>`. |
| En un computador, los documentos se abren en otra pestaña | Activa {guilabel}`Abrir archivo en la misma pestaña`, en «Ajustes comunes», y presiona {guilabel}`Guardar` al final de esa sección. |
| La página de Euro-Office muestra solo «Ajustes de servidor» | La última comprobación falló. {ref}`Revisa la conexión <oficina-revisar>`. |
| La página de AIO dice «El inicio de sesión directo está bloqueado porque APS Conecta Gestión está en ejecución.» | Ábrela como indica {ref}`instalar-gestion-aio-cambiar-destino`, desde el servidor. |
| El problema sigue después de reiniciar | Contacta a APS Conecta con la respuesta de la comprobación y la hora. |
