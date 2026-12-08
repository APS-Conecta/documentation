---
tipo: referencia
audiencia: desarrollo
apps: [files-fulltextsearch]
resumen: "Proveedor de búsqueda de archivos para Nextcloud 34: identidad del usuario, procedencia y publicación firmada."
---
# Búsqueda de contenido en Archivos

## Resumen

[files-fulltextsearch](https://github.com/APS-Conecta/files-fulltextsearch) mantiene el proveedor de archivos de Nextcloud 34 con la corrección de origen para identificadores de usuario que contienen puntos. APS Conecta Gestión lo instala en lugar de la copia de la tienda, desde la publicación firmada más reciente compatible con la versión de Nextcloud en marcha, y el paso «Índice de búsqueda de texto completo» del Provisionador construye el índice.

## Tabla

| Elemento | Referencia |
| --- | --- |
| Identificador | `files_fulltextsearch` |
| Compatibilidad | Nextcloud 34 |
| Fuente | Rama `stable34`, commit `26bd54ddcec5e26b1e5e905d7417910d2a6a0baf` |
| Corrección | Identificador real en la consulta del usuario y el cálculo de la ruta del resultado |
| Publicación | Flujo compartido, cuatro activos firmados y verificación contra `apps.pub` |
| Versión instalada | Registro del servidor en `apps.lock.json`; actualización mediante el procedimiento de la suite |
| Aceptación | Archivo de una cuenta sin privilegios, contenido exclusivo e identidad exacta en el motor y en el resultado |
| Cambios publicados | {doc}`/proyecto/novedades/files-fulltextsearch` |

## Notas

La [corrección de origen](https://github.com/nextcloud/files_fulltextsearch/pull/463) conserva las consultas de autorización y utiliza el identificador real al completar el resultado. El paquete mantiene la interfaz y la licencia originales. La construcción compila la configuración de administración y copia el script heredado a su ruta habitual sin alterar sus bytes.

`aps/keep-list.txt` de gestion-aio registra por qué la suite instala este fork en lugar de la publicación de la tienda: la de Nextcloud 34 no encuentra archivos de una cuenta cuyo nombre de usuario tiene un punto, y el fork se retira cuando la publicación de la tienda incluya la corrección.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos <../_generated/referencia/files-fulltextsearch>
Mapa de módulos <../_generated/mapa/files-fulltextsearch>
```
