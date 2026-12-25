---
tipo: explicacion
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio]
resumen: "Nextcloud Office en la plataforma base y la oficina de APS Conecta Gestión: Euro-Office, quién escribe cada clave del conector y qué se verifica."
---
# Oficina

## Resumen

Esta sección reúne, para quienes administran el servidor, las páginas de la plataforma base sobre Nextcloud Office: instalación, configuración, proxy inverso, migración y solución de problemas. En APS Conecta Gestión la oficina es otra, como indica el aviso del texto traducido; la sección «En APS Conecta Gestión», al final, describe la que instala la suite.

## En APS Conecta Gestión

La oficina de APS Conecta Gestión utiliza Euro-Office DocumentServer oficial 9.3.7 y el conector `eurooffice` del {doc}`fork de APS Conecta </desarrollo/eurooffice>`, identificado como «Euro-Office». El instalador configura este editor como servicio de oficina de la suite.


La imagen de Nextcloud de la suite trae el conector del fork, en lugar de la copia de la tienda. El paso «Pasos de la suite» del Provisionador escribe parte de sus claves y activa la aplicación `office` de la plataforma, para todo el personal: crea y lista los documentos, y Euro-Office los abre por defecto. En un navegador de escritorio, el documento se abre en la misma pestaña, bajo la barra superior de la suite, y el editor ocupa el resto de la ventana; en un teléfono o una tableta se abre a pantalla completa en una pestaña nueva.

### Quién escribe cada clave del conector

Bajo AIO, la conexión con el servidor de documentos tiene dos dueños: el arranque del contenedor de Nextcloud de AIO y «Pasos de la suite», que las escribe con `aps/suite/lib/Steps/0004-office.php` de gestion-aio.

| Clave de `eurooffice` | Dueño | Valor |
|---|---|---|
| `DocumentServerUrl` | El arranque del contenedor de Nextcloud de AIO | La dirección pública `https://<dominio>/eurooffice`, desde la que el navegador carga el editor |
| `jwt_secret` | El arranque del contenedor de Nextcloud de AIO | El secreto de su propio servidor de documentos |
| `DocumentServerInternalUrl`, `StorageUrl` | «Pasos de la suite» | `http://nextcloud-aio-eurooffice/`, el servidor de documentos por su contenedor, y `http://nextcloud-aio-apache.nextcloud-aio:23973/`, la plataforma por el listener interno de apache |
| `editFormats`, `defFormats` | «Pasos de la suite» | `odt`, `ods` y `odp` activados |
| `sameTab`, `enableSharing` | «Pasos de la suite» | «Abrir archivo en la misma pestaña» activado y «Habilitar el uso compartido» desactivado |

Las razones de cada valor:

- **Conexiones entre servidores.** La plataforma y el servidor de documentos se comunican por dentro de la red de la suite, como AIO conecta Collabora, así que esas dos conexiones no dependen del certificado de la suite.
- **Formatos ODF.** El conector declara ODF como edición con pérdida. Por decisión del responsable, los documentos `odt`, `ods` y `odp` se editan mediante conversión a OOXML, con la pérdida de formato que eso implica; `editFormats` activa la edición y `defFormats` hace que un clic en **Archivos** los abra en el editor.
- **Misma pestaña.** `sameTab` activado y `enableSharing` desactivado mantienen el editor bajo la barra superior de la suite.

Si cambias una de las claves que escribe «Pasos de la suite», la suite conserva tu cambio, también al actualizarse. Los demás ajustes de ese paso están en {ref}`aprovisionamiento-suite`.

### Recuperación del servicio

Si el servidor de documentos no responde dentro de 90 segundos, el arranque del contenedor de Nextcloud de AIO desactiva el conector `eurooffice` sin configurarlo; un arranque posterior, con el servidor disponible, lo vuelve a activar y lo configura. Durante la instalación, el paso «Aplicaciones» activa el conector si está desactivado, y «Pasos de la suite» escribe sus claves sin esperar a que Euro-Office responda. Si «Pasos de la suite» queda en rojo, presiona «Reintentar»; si vuelve a fallar, contacta a APS Conecta.

### Verificación

El control de aceptación de la oficina, `aps/acceptance/checks/75-office.py` de gestion-aio, corre en la corrida de aceptación en máquina limpia de cada versión antes de que pase a «Latest»; su encabezado dice lo que comprueba.

Un error de «token» o de seguridad al abrir un documento apunta a una de las dos claves que escribe el arranque del contenedor de Nextcloud de AIO, `DocumentServerUrl` y `jwt_secret`. Cada arranque de ese contenedor vuelve a escribir ambas, `DocumentServerUrl` con la forma pública `https://<dominio>/eurooffice`.

### Compromisos y límites

- **Memoria.** El dimensionamiento combina las referencias oficiales de Nextcloud 34 con la carga medida de Office y la suite completa. Los umbrales compartidos de #189 permanecen pendientes de esos resultados.

## Manual de la plataforma base

````{upstream} admin_manual/office/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
:difiere: administracion/oficina/index

Nextcloud Office permite editar los documentos en tiempo real junto con varios editores más, con una representación WYSIWYG de alta fidelidad que conserva el diseño y el formato de los documentos.

Los usuarios pueden insertar comentarios y responderlos, e invitar a otras personas sin cuenta de Nextcloud a editar archivos de forma anónima mediante una carpeta compartida con enlace público.

Nextcloud Office admite decenas de formatos de documento, entre ellos DOC, DOCX, PPT, PPTX, XLS, XLSX + ODF, importación/visualización de Visio, Publisher y muchos más...

Nextcloud Office se basa en Collabora Online Development Edition (CODE) y está disponible de forma gratuita y en pleno desarrollo, ¡con nuevas funciones y mejoras todo el tiempo! Los usuarios empresariales tienen acceso a la versión basada en Collabora Online Enterprise, más estable y escalable, mediante una [suscripción de soporte de Nextcloud](https://nextcloud.com/enterprise/).

Gracias a la asociación de {vendor}`Nextcloud` con Collabora, {vendor}`Nextcloud` puede ofrecer una solución de oficina en línea para toda la comunidad de {vendor}`Nextcloud`, con varias opciones de despliegue. Los usuarios empresariales que busquen una solución más fiable deben ponerse en contacto con el equipo de ventas de {vendor}`Nextcloud`.

- {nc-doc}`admin_manual/office/installation`
- {nc-doc}`admin_manual/office/configuration`
- {nc-doc}`admin_manual/office/migration`
- {nc-doc}`admin_manual/office/troubleshooting`
````

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
