---
tipo: referencia
audiencia: desarrollo
apps: [files-upload-guard]
resumen: "Protección de cargas WebDAV para Nextcloud 34: preparación temporal, primer acceso a carpetas de equipo, permisos y publicación firmada."
---
# Protección de cargas

## Resumen

[files-upload-guard](https://github.com/APS-Conecta/files-upload-guard) es el componente interno que conserva el archivo anterior cuando una carga WebDAV se rechaza y prepara el primer acceso a las carpetas de equipo. [gestion-aio](https://github.com/APS-Conecta/gestion-aio) lo instala entre las aplicaciones por defecto de APS Conecta Gestión, desde la publicación firmada más reciente compatible con la versión de Nextcloud en marcha.

## Tabla

| Elemento | Referencia |
| --- | --- |
| Identificador de aplicación | `files_upload_guard` |
| Compatibilidad | Nextcloud 34 |
| Registro | Evento público `BeforeFileSystemSetupEvent` y `IStorageFactory` |
| Primer acceso | `SabrePluginAddEvent` prepara las carpetas superiores ausentes mediante `IRootFolder` y la interfaz pública `Folder`, después de autenticar |
| Preparación temporal | Ruta nueva con permiso CREATE en su carpeta; una ubicación insegura rechaza la carga |
| Cargas por fragmentos | Nextcloud gestiona los PUT temporales; el MOVE final conserva la protección del archivo de destino |
| Permisos del destino | Nextcloud conserva la comprobación UPDATE |
| Publicación | Flujo compartido con `php-only: true` y firma contra `apps.pub` |
| Pruebas | Trece comprobaciones de almacenamiento nativo (`tests/staging.php`), que ejecuta el trabajo «Native storage contract» de CI |
| Cambios publicados | {doc}`/proyecto/novedades/files-upload-guard` |

## Notas

La aplicación usa una sola clase privada de Nextcloud: su envoltorio `StagingGuard` extiende `OC\Files\Storage\Wrapper\Wrapper` y reconoce el patrón de nombres temporales de Nextcloud 34. `aps/keep-list.txt` de gestion-aio registra por qué la suite instala esta aplicación propia: en Nextcloud 34, una sustitución infectada que se rechaza elimina el archivo limpio anterior ([nextcloud/server#62853](https://github.com/nextcloud/server/issues/62853)). La aplicación se retira cuando una versión de Nextcloud 34 prepare las sustituciones en una ubicación temporal.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos <../_generated/referencia/files-upload-guard>
Mapa de módulos <../_generated/mapa/files-upload-guard>
```
