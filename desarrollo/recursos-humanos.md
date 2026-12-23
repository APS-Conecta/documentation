---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [recursos-humanos]
resumen: "Contratos de recursos-humanos: el registro oficial de permisos del personal y su API v1 para otras aplicaciones; aplicación opcional de la suite."
---
# recursos-humanos

## Propósito y diseño

[recursos-humanos](https://github.com/APS-Conecta/recursos-humanos) es la aplicación «Recursos Humanos»: el registro oficial del establecimiento para el feriado legal, los días administrativos y los demás permisos de su personal, según la Ley 19.378. Es una aplicación Nextcloud nativa (Nextcloud 34, PHP 8.2–8.5, Vue 3) bajo AGPL-3.0-or-later. El uso diario está en {doc}`/usuario/recursos-humanos` y la administración, en {doc}`/administracion/recursos-humanos`.

- **El saldo es la suma de los movimientos.** Ningún saldo se guarda ni se escribe encima: cada concesión, uso, anulación, corrección y cierre de año es un movimiento fechado, con quién lo hizo y por qué. Un año cerrado no recibe movimientos (ADR 0001 del repositorio).
- **Las reglas son datos.** Las cifras de la ley viven en versiones de la norma fechadas que llegan con las actualizaciones de la aplicación, nunca en el código; cada solicitud contada guarda la versión con que se contó (ADR 0002).
- **La planilla de respaldo es una copia.** La aplicación la reescribe después de cada cambio; una copia corregida vuelve solo por la subida revisada (ADR 0003).
- **«IA» no lee sus datos** (ADR 0004), y la cuenta de Nextcloud es la llave de la persona (ADR 0007): cada cuenta habilitada tiene su ficha, con el nombre de la cuenta.

El vocabulario está en el `CONTEXT.md` del repositorio y la API OCS, en su `openapi.json`, generado desde el controlador.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/recursos-humanos.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/recursos-humanos>
```

## Contratos de componentes y API

### Autenticación

La API v1 es OCS, bajo `/ocs/v2.php/apps/recursos_humanos/api/v1/`. Acepta la sesión de una persona o una {nc-ref}`contraseña de aplicación <managing_devices>` de Nextcloud, que cada cuenta crea en su configuración personal, en **Seguridad**. Cada llamada tiene los permisos de la cuenta que la hace: un sistema externo actúa como una persona o como una cuenta de Recursos Humanos, y lee y escribe lo que esa cuenta podría. Cada llamada lleva la cabecera `OCS-APIRequest: true`.

```
curl -u usuario:contraseña-de-aplicación \
  -H 'OCS-APIRequest: true' -H 'Accept: application/json' \
  https://<servidor>/ocs/v2.php/apps/recursos_humanos/api/v1/me
```

Cada cuenta tiene un tope de 120 lecturas y 30 escrituras por minuto, contra un cliente desbocado.

### Recursos

Las personas se nombran por su cuenta (`{uid}`); las solicitudes, por su `id`. La descripción completa de cada operación, sus parámetros y sus respuestas está en `openapi.json`.

| Recurso | Operaciones |
|---|---|
| Quien llama | `GET me`: la cuenta, sus roles y su ficha con saldos, disponible, años de servicio, movimientos y quién decide |
| Personas | `GET people`, `GET people/{uid}`, `GET people/{uid}/cartola`, `GET team`; `POST people/{uid}/regimes` y `GET people/{uid}/regimes/recount`; `POST people/{uid}/start-date` y `GET people/{uid}/start-date/recount`; `POST people/{uid}/prior-service` y `GET people/{uid}/prior-service/recount`; `POST people/{uid}/corrections`, `POST people/{uid}/administrative-days`, `POST people/{uid}/jefatura`, `POST people/{uid}/shift` y `POST people/{uid}/stand-ins` |
| Solicitudes | `GET requests`, `POST requests`, `GET requests/{id}`, `GET requests/{id}/receipt`, `GET requests/preview`, `GET requests/on-behalf`; `GET requests/accumulation/preview` y `POST requests/accumulation`; `POST requests/{id}/withdrawal` y `POST requests/{id}/cancellation` |
| Decisiones | `GET decisions`; `POST requests/{id}/approval`, `POST requests/{id}/rejection`, `POST requests/{id}/acknowledgement`, `POST requests/{id}/cancellation/confirmation` y `POST requests/{id}/cancellation/non-confirmation` |
| Registros | `GET registrations`; `POST requests/{id}/registration`, `POST requests/{id}/outside-registration`, `POST requests/{id}/adjustment`, `POST requests/{id}/cancellation/registration` y `POST sick-leaves` |
| Tipos de permiso | `GET leave-types`; `GET local-leave-types`, `POST local-leave-types` y `POST local-leave-types/{id}/versions` |
| Normativa | `GET rules` |
| Días feriados | `GET holidays?year=`, `POST holidays` y `POST holidays/{id}/removal` |
| Totales | `GET totals` |
| Carga inicial | `GET initial-load/template`, `POST initial-load/preview` y `POST initial-load` |
| Planilla de respaldo | `POST record-sheet/preview` y `POST record-sheet` |
| Ajustes | `GET` y `POST settings/delegation`; `GET` y `POST settings/overview-groups`; `GET settings/setup` |

`GET requests/{id}/receipt` responde el comprobante en PDF de una solicitud registrada, como `application/pdf` con el nombre «Comprobante folio N.pdf», a quien lee la solicitud: la persona, su jefatura directa, quien la decide, quien dio un paso de su recorrido, Recursos Humanos y los grupos con vista general. Una solicitud sin registrar responde 404 con «Esta solicitud no tiene comprobante.». El comprobante se genera al registrar la solicitud y lo encabeza el nombre del establecimiento de la clave `establishment` de la configuración de la aplicación ({ref}`recursos-humanos-establecimiento`).

Las subidas de la carga inicial y de la planilla de respaldo van en el campo multipart `file`: un `.xlsx` de a lo más 5 MB y 2000 filas completadas. Cada `preview` revisa sin escribir nada; la operación sin `preview` revisa de nuevo y escribe.

`POST requests`, `POST requests/accumulation` y `POST sick-leaves` piden `givenNames` y `surnames`, la firma escrita de la solicitud, que se lee como `writtenSignature`. Quien decide lee además `overlap`: las ausencias de esos días de la misma jefatura directa.

### Respuestas y rechazos

| Estado | Cuándo |
|---|---|
| 200, 201 | La lectura o la escritura se hizo |
| 401 | Sin sesión ni contraseña de aplicación válida |
| 403 | La cuenta no tiene el rol que pide la operación; `message` dice quién la hace |
| 404 | La persona, la solicitud o el recurso no existe o la cuenta no lo ve |
| 422 | Un rechazo: `message` lleva el mismo motivo que muestran las pantallas |
| 429 | Se superó el tope de llamadas por minuto |

### Eventos

Cada cambio de estado de una solicitud y cada movimiento escrito es un evento de Nextcloud, de una clase bajo `OCA\RecursosHumanos\Events\`, que la app de webhooks reenvía a otros sistemas. Las clases, lo que lleva cada una y cómo se registra un webhook están en {ref}`recursos-humanos-eventos`.

### Versiones

La API v1 solo crece: un recurso, una operación o un campo nuevo no rompe a quien ya la usa, y ninguna ruta, operación o campo publicado cambia de nombre. Un cambio que rompe se publica como v2 junto a v1, y v1 sigue funcionando al menos 12 meses.

## Deuda técnica y límites

- **Opcional.** El asistente de instalación la ofrece desactivada por omisión; su primera versión publicada es la v0.1.0 y los cambios visibles de cada versión se registran en {doc}`/proyecto/novedades/recursos-humanos`.
- **Una sola carpeta de respaldo.** La planilla de respaldo y la copia de cada comprobante se escriben solo si existe la carpeta de equipo `Unidades/Recursos Humanos`; la aplicación no la crea. El Provisionador de la suite la crea en las instalaciones que eligen la aplicación.
- **Una prueba, una costura.** Su batería de integración llega a la aplicación solo por su API OCS y `occ`, contra una instancia desechable de Nextcloud 34.
