---
tipo: referencia
audiencia: desarrollo
apps: [auditoria]
resumen: "Aplicación Nextcloud 34 que registra en audit.log cada escritura que el usuario confirma a la IA de la suite, sin su contenido."
---
# Auditoría

## Resumen

[auditoria](https://github.com/APS-Conecta/auditoria) es una aplicación Nextcloud 34, solo en PHP, con una ruta OCS que escribe en el registro de auditoría de Nextcloud (`audit.log`, de la aplicación `admin_audit`) cada escritura que el usuario confirma a la IA de la suite: quién, con qué herramienta y sobre qué objeto, nunca su contenido. Solo el conector MCP de la suite puede registrar. La suite no la instala: el ADR 0005 de gestion-aio descarta el camino del Asistente con llamadas a herramientas a través de Context Agent, el conector MCP y auditoria. No tiene versiones publicadas.

## Tabla

| Elemento | Referencia |
| --- | --- |
| Identificador de aplicación | `auditoria` |
| Compatibilidad | Nextcloud 34, PHP 8.2 o superior |
| Ruta | `POST /ocs/v2.php/apps/auditoria/api/v1/escrituras`, con `tool` y `objectId` |
| Quién registra | Solo la ExApp `mcp_connector`: la sesión lleva `app_api`, que AppAPI fija después de comprobar el secreto de `EX-APP-ID`. Una llamada sin usuario recibe HTTP 401; la de otra ExApp o la que el usuario hace con su propia contraseña recibe HTTP 403 |
| Rechazo | HTTP 400 cuando falta la herramienta o el identificador del objeto |
| Registro | Evento `CriticalActionPerformedEvent` con el usuario de la sesión, la herramienta y el identificador del objeto, que `admin_audit` escribe en `audit.log` |
| Nivel de registro | `admin_audit` escribe en nivel info: una instancia con el nivel predeterminado (warn) descarta cada entrada, salvo que `log.condition` la deje pasar |
| Publicación | `release.yml` empaqueta en cada pull request y publica con una etiqueta `v*` igual a la versión de `appinfo/info.xml` |
| Cambios publicados | {doc}`/proyecto/novedades/auditoria` |

```{toctree}
:maxdepth: 1

Referencia de rutas y comandos <../_generated/referencia/auditoria>
Mapa de módulos <../_generated/mapa/auditoria>
```
