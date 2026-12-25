---
tipo: referencia
audiencia: desarrollo
apps: [gestion-aio, side_menu]
resumen: "Menú lateral oficial con los colores de APS Conecta."
---
# side_menu

## Resumen

La suite instala [Custom Menu](https://gitnet.fr/deblan/side_menu) desde su imagen de Nextcloud, que trae el fork propio, y configura el color del menú mediante las opciones oficiales de la aplicación.

El repositorio [side_menu](https://github.com/APS-Conecta/side_menu) continúa Custom Menu como repositorio propio desde su versión 6.0.1; la suite instala la versión que fija `aps/pins.json`, en gestion-aio.

## Tabla

| Hecho | Valor |
|---|---|
| Instalación | Viene en la imagen de Nextcloud de la suite, en la versión que fija `aps/pins.json`. |
| Configuración | `background-color` y `background-color-to`, con el morado de la marca. |
| Integridad | La clave de aplicaciones de la suite firmó el `SHA256SUMS` de la publicación, comprobado al construir la imagen, antes de desempacar el paquete. |
| Validación funcional | Opciones guardadas y color aplicado en la hoja de estilos servida. |
| Registro de cambios | [Novedades](/proyecto/novedades/side_menu). |

## Notas

Custom Menu es un fork del manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio): viene en la imagen de Nextcloud de la suite y se mueve solo con una versión de la suite, como toda aplicación propia o fork. El temporizador `aps-apps.timer` actualiza cada noche solo las aplicaciones de la tienda del manifiesto, y el paso «Pasos de la suite» del Provisionador le aplica el color de la marca.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos del repositorio propio <../_generated/referencia/side_menu>
Mapa de módulos del repositorio propio <../_generated/mapa/side_menu>
```
