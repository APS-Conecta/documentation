---
tipo: referencia
audiencia: desarrollo
apps: [gestion-aio, eurooffice]
resumen: "Fork propio del conector de Euro-Office para Nextcloud: procedencia, cambios respecto del original y publicación firmada."
---
# eurooffice

## Resumen

[eurooffice](https://github.com/APS-Conecta/eurooffice) es el fork propio del [conector de Euro-Office](https://github.com/Euro-Office/eurooffice-nextcloud), publicado en v11.0.11. APS Conecta Gestión lo instala en lugar de la copia de la tienda, desde la publicación firmada más reciente compatible con la versión de Nextcloud en marcha, y el paso «Office con Euro-Office» del Provisionador lo configura. El servidor utiliza [Euro-Office DocumentServer](https://github.com/Euro-Office/DocumentServer) oficial.

APS Conecta configura las direcciones pública e interna, la autenticación JWT y la conexión con Nextcloud.

## Tabla

| Hecho | Valor |
|---|---|
| Identificador | `eurooffice` |
| Compatibilidad | Nextcloud 33 a 36 |
| Fuente | Versión 11.0.7 del original y su rama `main` hasta el commit [`c36d8fa`](https://github.com/Euro-Office/eurooffice-nextcloud/commit/c36d8fae908b5298788f5f57933493bcbb20f3cd) |
| Cambios | La aplicación se llama «Euro-Office»; publicación firmada en lugar de la tienda; dirección interna del servidor de documentos normalizada; el editor abierto en la misma pestaña conserva la barra superior de la suite; el selector inteligente no ofrece el Asistente |
| Publicación | Flujo compartido de la organización: cuatro activos, con `SHA256SUMS` firmado y verificado contra `apps.pub` |
| Versión instalada | Registro del servidor en `apps.lock.json`; actualización mediante el procedimiento de la suite |
| Validación funcional | Apertura, edición compartida y conservación de los cambios al cerrar el documento. |
| Administración | [Configuración de oficina](/administracion/oficina/index). |
| Registro de cambios | [Novedades](/proyecto/novedades/eurooffice). |

## Notas

La sección «Respecto del original» del [README del fork](https://github.com/APS-Conecta/eurooffice/blob/main/.github/README.md) y su `CHANGELOG.md` describen cada cambio. La configuración pertenece a la suite.

`aps/keep-list.txt` de gestion-aio registra por qué la suite instala este fork en lugar de la publicación de la tienda: el responsable prefiere el fork, con sus correcciones y el editor en la misma pestaña bajo la barra superior, y el fork se retira si el responsable vuelve a preferir la copia de la tienda.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos del fork <../_generated/referencia/eurooffice>
Mapa de módulos del fork <../_generated/mapa/eurooffice>
```
