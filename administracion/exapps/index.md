---
tipo: referencia
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio]
resumen: "Punto de entrada a la gestión de ExApps: AppAPI, daemons de despliegue, configuraciones de ejemplo, prueba de despliegue y opciones avanzadas."
---
# Gestión de ExApps

## Resumen

Esta página agrupa, para quienes administran el servidor, los temas de la gestión de ExApps: las aplicaciones externas que AppAPI instala como contenedores Docker. Cada tema se describe en su propia página de esta sección.

## En APS Conecta Gestión

{ref}`Qué cambia en APS Conecta <que-cambia-aplicaciones>` compara este tema con {vendor}`Nextcloud`.

APS Conecta Gestión no ejecuta aplicaciones externas (ExApps): ninguna aplicación que agrega la suite es una ExApp, el Provisionador de gestion-aio no registra ningún daemon de despliegue de AppAPI y su paso «Componentes» deja apagado el contenedor opcional HaRP de AIO.

## Manual de la plataforma base

````{upstream} admin_manual/exapps_management/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
:difiere: administracion/exapps/index

- {nc-doc}`admin_manual/exapps_management/AppAPIAndExternalApps`
- {nc-doc}`admin_manual/exapps_management/DeployConfigurations`
- {nc-doc}`admin_manual/exapps_management/ManagingDeployDaemons`
- {nc-doc}`admin_manual/exapps_management/TestDeploy`
- {nc-doc}`admin_manual/exapps_management/ManagingExApps`
- {nc-doc}`admin_manual/exapps_management/AdvancedDeployOptions`
````

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
