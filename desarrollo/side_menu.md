---
tipo: referencia
audiencia: desarrollo
apps: [gestion-aio, side_menu]
resumen: "Menú lateral oficial con los colores de APS Conecta."
---
# side_menu

## Resumen

La suite instala [Custom Menu](https://gitnet.fr/deblan/side_menu) desde la publicación firmada del fork propio y configura el color del menú mediante las opciones oficiales de la aplicación.

El repositorio [side_menu](https://github.com/APS-Conecta/side_menu) continúa Custom Menu como repositorio propio desde su versión 6.0.1 y está publicado en v6.2.1; la suite instala esa publicación.

## Tabla

| Hecho | Valor |
|---|---|
| Instalación | La publicación más reciente del fork que admite la versión de Nextcloud en marcha. |
| Configuración | `background-color` y `background-color-to`, con el morado de la marca. |
| Integridad | La clave de aplicaciones de la suite firmó el `SHA256SUMS` de la publicación, comprobado antes de desempacar el paquete. |
| Validación funcional | Opciones guardadas y color aplicado en la hoja de estilos servida. |
| Registro de cambios | [Novedades](/proyecto/novedades/side_menu). |

## Notas

Custom Menu es un fork del manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio): llega de la publicación firmada de su repositorio y se mueve solo con una versión de la suite, como toda aplicación propia o fork. El temporizador `aps-apps.timer` actualiza cada noche solo las aplicaciones de la tienda del manifiesto, y el paso «Menú personalizado» del Provisionador le aplica el color de la marca.

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos del repositorio propio <../_generated/referencia/side_menu>
Mapa de módulos del repositorio propio <../_generated/mapa/side_menu>
```
