---
tipo: guia
esqueleto: plataforma
audiencia: usuario
apps: [gestion-aio]
resumen: "Sincronizar archivos con el cliente de escritorio para Windows, macOS y Linux, y dónde obtener los clientes móviles para Android e iOS."
---
# Sincronización de escritorio y móvil

## Resumen

Esta página presenta el cliente de sincronización de escritorio para Windows, macOS y Linux e indica dónde descargar los clientes móviles para Android e iOS. Está dirigida a usuarios que quieren mantener sus archivos sincronizados en sus equipos y dispositivos.

````{upstream} user_manual/files/desktop_mobile_sync.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
Para sincronizar archivos con tu computador de escritorio, recomendamos que utilices el [Cliente de Sincronización de Nextcloud][Nextcloud Sync Client] para Windows, macOS y Linux.

El cliente de sincronización de escritorio de {vendor}`Nextcloud` te permite conectarte a tu servidor Nextcloud. Puedes crear carpetas en tu directorio personal y mantener el contenido de esas carpetas sincronizado con tu servidor Nextcloud. Simplemente copia un archivo en el directorio y el cliente de escritorio de {vendor}`Nextcloud` hace el resto. Haz un cambio en un computador y se propagará a los demás mediante estos clientes de sincronización de escritorio. Siempre tendrás contigo tus archivos más recientes, dondequiera que estés.

Su uso está documentado de forma separada en el [Manual del Cliente de Escritorio de Nextcloud][Nextcloud Desktop Client Manual].

### Clientes móviles

Visita tu página Personal en la interfaz web de Nextcloud para encontrar los enlaces de descarga de los clientes de sincronización móviles para Android e iOS. O bien, visita la [página de descargas de Nextcloud](https://nextcloud.com/install/).

La sincronización bidireccional (sincronización en ambos sentidos) aún no se ha implementado por completo en el cliente de Android. Consulta [esta incidencia en GitHub](https://github.com/nextcloud/android/issues/19) para conocer su estado actual.

[Nextcloud Desktop Client Manual]: https://docs.nextcloud.com/server/latest/user_manual/en/desktop/index.html
[Nextcloud Sync Client]: https://nextcloud.com/install/#install-clients
````
