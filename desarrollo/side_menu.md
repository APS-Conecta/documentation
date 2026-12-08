---
tipo: referencia
audiencia: desarrollo
apps: [gestion-aio, side_menu]
resumen: "Menú lateral oficial con los colores de APS Conecta."
---
# side_menu

## Resumen

La suite instala [Custom Menu](https://gitnet.fr/deblan/side_menu) desde la tienda de aplicaciones de Nextcloud y configura el color del menú mediante las opciones oficiales de la aplicación.

El repositorio [side_menu](https://github.com/APS-Conecta/side_menu) continúa Custom Menu como repositorio propio desde su versión 6.0.1 y está publicado en v6.0.2; la suite no lo instala.

## Tabla

| Hecho | Valor |
|---|---|
| Instalación | Paquete oficial compatible con la versión de Nextcloud instalada. |
| Configuración | `background-color` y `background-color-to`, con el morado de la marca. |
| Integridad | Firma oficial presente y comprobación nativa `occ integrity:check-app side_menu`. |
| Validación funcional | Opciones guardadas y color aplicado en la hoja de estilos servida. |
| Registro de cambios | [Novedades](/proyecto/novedades/side_menu). |

## Notas

Custom Menu es una aplicación de tienda del manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio): `aps-apps.timer` la actualiza cada noche con las demás aplicaciones de la tienda, y el paso «Menú personalizado» del Provisionador le aplica el color de la marca.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos del repositorio propio <../_generated/referencia/side_menu>
Mapa de módulos del repositorio propio <../_generated/mapa/side_menu>
```
