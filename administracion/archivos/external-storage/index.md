---
tipo: explicacion
audiencia: administracion
apps: [gestion-aio]
resumen: "Almacenamiento externo en APS Conecta Gestión: la app queda desactivada, los documentos viven en carpetas de equipo y la copia diaria no cubre montajes."
---
# Almacenamiento externo

## Contexto

Esta sección reúne, para quienes administran el servidor, las páginas de la plataforma base sobre los backends del almacenamiento externo —Amazon S3, FTP/FTPS, local, la propia plataforma, almacenamiento de objetos OpenStack, SFTP, SMB/CIFS y WebDAV— y sus mecanismos de autenticación. Los monta la app Soporte de almacenamiento externo, que viene incluida en la plataforma y desactivada de forma predeterminada; {doc}`../external-storage-configuration-gui` explica cómo se activa y se configura.

## Diseño

APS Conecta Gestión no usa almacenamiento externo, y su instalación deja la app como la entrega la plataforma:

- **La app queda desactivada.** El manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio) no la incluye, y ningún paso del Provisionador la activa. El contenedor maestro se inicia sin `NEXTCLOUD_STARTUP_APPS`, de modo que la primera instalación de la plataforma instala o activa la lista predeterminada de AIO, `deck twofactor_totp tasks calendar contacts notes`, que tampoco la incluye.
- **Los documentos viven en carpetas de equipo.** El paso «Carpetas de equipo y permisos» del Provisionador crea el árbol del centro como carpetas de equipo (Group Folders) dentro del almacenamiento de la instancia, con el acceso concedido por grupo; {doc}`/administracion/usuarios-y-grupos/index` describe ese modelo.
- **Sin montajes locales.** AIO monta un directorio del servidor en el contenedor de la plataforma, en la misma ruta, cuando el contenedor maestro se inicia con la variable `NEXTCLOUD_MOUNT`. La orden `docker run` de `aps/bootstrap/mastercontainer.sh` no la lleva, y sin ella el entrypoint de AIO fija `files_external_allow_create_new_local` en `false` en cada arranque: la interfaz web y las API no crean montajes del backend {doc}`local`, que solo `occ` puede crear.

## Compromisos y límites

- **La copia diaria no cubre montajes externos.** La copia de borg de AIO respalda la base de datos, los archivos y la configuración del contenedor maestro, pero no lo que se monta con almacenamiento externo. Un montaje externo quedaría fuera de la copia y de su restauración.
- **Nada vigila la app.** Ningún paso del Provisionador la comprueba: el paso «Aplicaciones» comprueba solo que las aplicaciones del manifiesto de la suite estén activadas. Si una cuenta del grupo `admin` activa el almacenamiento externo, la suite no lo desactiva ni lo informa.
- **Un directorio con el mismo nombre.** El volumen de datos contiene `files_external/rootcerts.crt` aunque la app esté desactivada: es el paquete de certificados de confianza de la plataforma, al que el paso «Certificado del ISP» del Provisionador agrega el certificado intermedio de `www.ispch.gob.cl`, el servidor nacional del ISP que entrega solo su certificado final. El archivo sobrevive a un reinicio pero no a un volumen borrado.

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
