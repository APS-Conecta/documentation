---
tipo: guia
audiencia: administracion
apps: [recursos-humanos, gestion-aio]
resumen: "Activar Recursos Humanos, elegir quién ve a todo el personal, revisar sus tareas y su registro, y saber qué guarda de cada persona y quién lo lee."
perfil: Administradores de la suite en el establecimiento
version: Recursos Humanos 0.4.0
---
# Administrar Recursos Humanos

Recursos Humanos es el registro oficial del feriado legal, los días administrativos y los demás permisos del personal.
Esta guía explica cómo activarla, quién ve los datos del personal y qué hace sola.
El uso diario está en {doc}`/usuario/recursos-humanos`.

## Requisitos

- Una cuenta de administración.
- Una persona encargada de Recursos Humanos.
- Para las órdenes, acceso con `sudo` al servidor.
- Salida a internet del servidor hacia `api.boostr.cl`, la lista de días feriados.

## Pasos

### Activar Recursos Humanos

Recursos Humanos es una aplicación opcional.
Si se marcó en «Revisar» durante la {doc}`instalación </administracion/instalar-gestion-aio>`, ya está activa y tiene su carpeta, Unidades/Recursos Humanos.
Si no:

1. En el menú de tu cuenta, selecciona {guilabel}`Aplicaciones`.
2. Selecciona {guilabel}`Apps deshabilitadas`.
3. Junto a {guilabel}`Recursos Humanos`, presiona {guilabel}`Activar`.
4. Si la suite pide tu contraseña, escríbela y presiona {guilabel}`Confirmar`.

La aplicación crea en ese momento la ficha de cada cuenta habilitada, con la fecha de ese día como ingreso.
Luego crea su carpeta:

1. En {guilabel}`Configuraciones de administración`, selecciona {guilabel}`Carpetas de equipo`.
2. En {guilabel}`Nombre de la carpeta`, escribe `Unidades/Recursos Humanos`.
3. Presiona {guilabel}`Crear`. No agregues grupos: con el primer cambio en la aplicación, la carpeta queda para Recursos Humanos.

(recursos-humanos-puesta-en-marcha)=
### Completar la puesta en marcha

1. Da el cargo Recursos Humanos a la persona encargada, como explica {ref}`usuarios-y-grupos-cambio-de-cargo`.
2. Abre Recursos Humanos.
3. Selecciona {guilabel}`Ajustes`. «Puesta en marcha» dice qué falta y quién lo corrige.
4. Pide a la persona encargada que registre la delegación del Director/a y corrija las fichas, como explica {doc}`la guía de uso </usuario/recursos-humanos>`.

«Puesta en marcha» desaparece cuando no falta nada.
La jefatura directa se asigna en cada ficha.
La que propone la planilla de {ref}`recursos-humanos-carga-inicial` es la cuenta que administra el grupo del sector o de la unidad de la persona.

(recursos-humanos-vista-general)=
### Elegir los grupos con vista general

Quien está en uno de estos grupos lee las fichas, los saldos y las solicitudes de todo el personal, y la carpeta Unidades/Recursos Humanos.
No cambia nada.
Elige solo grupos que deban ver esos datos.

:::{figure} ../capturas/recursos-humanos-grupos-con-vista-general.png
:alt: «Ajustes» con el aviso «No hay una delegación registrada» en «Puesta en marcha» y, debajo, «Grupos con vista general» con el selector «Grupos» vacío y el botón «Guardar grupos».

{guilabel}`Ajustes`, como lo ve una cuenta de administración.
:::

1. Abre Recursos Humanos.
2. Selecciona {guilabel}`Ajustes`.
3. En {guilabel}`Grupos`, selecciona uno o más grupos.
4. Presiona {guilabel}`Guardar grupos`. Aparece «Guardado.».

Para quitar un grupo, sácalo de {guilabel}`Grupos` y presiona {guilabel}`Guardar grupos`: pierde también la carpeta.

Director/a, Subdirector/a y Secretario/a de Dirección ya abren y editan la carpeta que crea la instalación.
Si eliges uno de esos cargos, solo podrá leerla; si después lo quitas, la pierde.

(recursos-humanos-establecimiento)=
### Cambiar el nombre del establecimiento en los comprobantes

El comprobante y la cartola empiezan con el nombre corto del establecimiento, que escribe la instalación.
Para usar otro, ejecuta en el servidor:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php occ config:app:set recursos_humanos establishment --value="<nombre>"
```

La suite lo conserva al actualizarse. Los comprobantes ya generados no cambian.

### Revisar las tareas automáticas

| Qué hace | Cuándo | Orden |
|---|---|---|
| Crea la ficha de las cuentas habilitadas que no la tienen | Al crear la cuenta y cada hora | `default-records` |
| Pone al día la {ref}`respuesta de ausencia <recursos-humanos-ausente>` de cada persona | Con cada cambio de una ausencia y cada hora | `out-of-office` |
| Recuerda las solicitudes que llevan 2 días hábiles esperando | Cada hora | `reminders` |
| Suma los días del año que corresponden a cada persona | Cada hora | `grants` |
| Lee los días feriados nacionales y recalcula las solicitudes que los cubren | Al instalarse, el 1 de diciembre, el 2 de enero y cada semana de esos dos meses | `holidays` |
| Avisa a cada persona los días que va a perder | El 2 de noviembre y el 1 y el 21 de diciembre | `lapse-warnings` |
| Cierra el año anterior | El 1 de enero | `year-close` |
| Reescribe «Planilla de respaldo.xlsx» | Después de cada cambio | — |

Para hacer una de inmediato, ejecuta en el servidor su orden, por ejemplo `reminders`:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php occ recursos_humanos:reminders
```

`holidays` acepta otro año con `--year=AAAA`; las demás, otro día con `--date=AAAA-MM-DD`.
Ninguna es una prueba: `lapse-warnings` avisa a quien va a perder días, y `year-close --date=2027-01-01` cierra 2026, que no se vuelve a abrir.

El cierre de año borra los días administrativos, la capacitación y los permisos locales que caducan sin usar.
También el feriado legal, salvo que Recursos Humanos haya registrado su acumulación, que guarda dos períodos como máximo.
Los días que piden las solicitudes en curso pasan al año nuevo.

(recursos-humanos-eventos)=
### Enviar los cambios a otro sistema

Cada cambio de una solicitud y cada movimiento de un saldo es un evento que {nc-ref}`Receptores de webhooks <webhook_listeners>` puede enviar a otro sistema.
Los eventos llevan la cuenta, las fechas y el tipo de permiso de una persona: envíalos solo a un sistema autorizado a tenerlos.

1. Crea una {nc-doc}`contraseña de aplicación <user_manual/session_management>` con tu cuenta de administración.
2. Registra un webhook por cada evento. La orden pide esa contraseña.

   ```console
   curl -u <tu cuenta> -X POST \
     -H 'OCS-APIRequest: true' -H 'Accept: application/json' -H 'Content-Type: application/json' \
     -d '{"httpMethod": "POST", "uri": "https://<sistema>/<ruta>", "event": "OCA\\RecursosHumanos\\Events\\RequestRegistered"}' \
     https://<dirección de la suite>/ocs/v2.php/apps/webhook_listeners/api/v1/webhooks
   ```

3. Comprueba que aparece en la lista del servidor.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ webhook_listeners:list
   ```

Los eventos están bajo `OCA\RecursosHumanos\Events\`:

- `RequestSubmitted`: se envía una solicitud o un aviso de ausencia.
- `RequestDecided`: se aprueba o se rechaza.
- `RequestAcknowledged`: se toma conocimiento de un aviso.
- `RequestWithdrawn`: la persona desiste.
- `RequestCancellationAsked`, `RequestCancellationConfirmed`, `RequestCancellationNotConfirmed` y `RequestCancellationRegistered`: se pide, se confirma, no se confirma o se registra la anulación.
- `RequestRegistered`: se registra una solicitud o una licencia médica.
- `RequestRecounted`: un día feriado vuelve a contar la solicitud.
- `MovementWritten`: se escribe un movimiento de un saldo.

Los de una solicitud llevan en `request`:

```json
{"id": 41, "uid": "jperez", "kind": "leave", "leaveType": "annualLeave", "leaveTypeTitle": "Feriado legal",
 "from": "2027-03-01", "to": "2027-03-05", "measure": "days", "days": 5, "adjustedDays": null,
 "state": "registered", "cancellation": null}
```

Una licencia médica va como `absent`, «Ausente», solo con sus fechas.
`MovementWritten` lleva en `movement` la cuenta, el permiso, el año, la fecha, la clase, la cantidad y el número de la solicitud, sin el motivo.
Los envíos salen cada 5 minutos y pueden llegar en otro orden: {nc-ref}`Acelerar el envío de webhooks <webhook_dispatch>` explica cómo adelantarlos.

(recursos-humanos-auditoria)=
### Ver quién hizo un cambio

La ficha y cada solicitud muestran su historia a quien puede leerlas.
La suite guarda además un registro de auditoría de las decisiones, las correcciones y los ajustes:

1. Ejecuta en el servidor:

   ```console
   sudo docker exec nextcloud-aio-nextcloud grep "Recursos Humanos: " /var/www/html/data/audit.log
   ```

2. Lee en cada línea la cuenta (`user`), la hora (`time`), la dirección IP (`remoteAddr`) y la acción (`message`).

La acción está en inglés, con el número de la solicitud, la ficha o el movimiento, sin nombre ni motivo.
Por ejemplo, `Request 12 approved`, `Jefatura assigned in record 7`, `Balance corrected by Movement 40` u `Overview groups set`.
Pedir días o una anulación, desistir y tomar conocimiento de un aviso no dejan línea.

## Qué datos guarda

Recursos Humanos guarda sus datos en la suite, y la copia de seguridad los incluye.
No guarda RUT, diagnósticos ni el documento de una licencia médica, de la que anota solo las fechas.

La aplicación no borra fichas, saldos, solicitudes ni comprobantes.
Si eliminas la cuenta de una persona, se conservan con su nombre.

| Dónde | Qué contiene de una persona |
|---|---|
| Tablas `oc_rh_people` y `oc_rh_regimes` | La ficha: cuenta, nombre, fecha de ingreso, meses de servicio anterior, si trabaja en turnos, jefatura directa y régimen. |
| Tabla `oc_rh_person_log` | Cada cambio de la ficha, con su motivo, su fecha y la cuenta que lo hizo. |
| Tabla `oc_rh_movements` | Los movimientos que suman sus saldos: permiso, año, fecha, cantidad, motivo y quién lo hizo. |
| Tabla `oc_rh_requests` | Las solicitudes y las licencias médicas: tipo, fechas, días, estado, comentario, firma escrita, parentesco en un fallecimiento y quién la ingresó. |
| Tabla `oc_rh_request_steps` | Quién pidió, decidió y registró cada solicitud, cuándo y con qué motivo. |
| Tablas `oc_rh_stand_ins`, `oc_rh_delegations`, `oc_rh_holidays` y `oc_rh_recount_offers` | Los subrogantes y sus fechas; la cuenta que registró cada delegación, día feriado y recálculo. |
| Tabla `oc_rh_out_of_office`, y las respuestas de ausencia y los avisos de la suite | Las fechas de su ausencia y su subrogante. En la tabla se borran cuando la ausencia termina o se anula. Los avisos nombran a la persona, el permiso y el motivo de un rechazo. |
| Tablas `oc_rh_folios`, `oc_rh_reminders`, `oc_rh_rule_versions` y `oc_rh_year_close_runs` | Nada: folios, recordatorios enviados, normas y cierres de año. |
| Comprobantes en PDF, uno por solicitud registrada, en los datos de la aplicación y en Unidades/Recursos Humanos | Nombre, firma escrita, cargo, tipo de permiso, fechas, saldo, quién decidió y el motivo de un ajuste. |
| «Planilla de respaldo.xlsx», en Unidades/Recursos Humanos | Las fichas, los saldos, las solicitudes y los movimientos de todo el personal. |
| Registro de auditoría de la suite | La cuenta que hizo el cambio y su dirección IP. Se reemplaza al llegar a 10 MB; queda solo el anterior. La copia de seguridad no incluye el archivo en uso. |

La cartola se genera al descargarla y no se guarda.

Los saldos y las solicitudes son datos sensibles. Los leen:

| Quién | Qué lee |
|---|---|
| Cada persona | Lo suyo, incluidas sus licencias médicas. |
| Su jefatura directa, y el subrogante mientras la reemplaza | Su ficha, sus saldos, sus movimientos y sus solicitudes, con comentarios y motivos. |
| Director/a y Subdirector/a | Las solicitudes que deciden, con las ausencias del equipo en esos días; en la carpeta que crea la instalación, la planilla y los comprobantes de todo el personal. |
| Secretario/a de Dirección | En esa carpeta, lo mismo. |
| Recursos Humanos | Todo, incluidas las licencias médicas. |
| Grupos con vista general | Las fichas, los saldos, las solicitudes y la carpeta de todo el personal. |
| Jefaturas, Director/a y Subdirector/a, en {ref}`Calendario <recursos-humanos-ausencias>` | El nombre y las fechas de cada ausencia registrada. |
| Cualquier cuenta de la suite | La respuesta de ausencia de una persona: fechas y subrogante, sin el tipo de permiso. |

Quien decidió o registró una solicitud puede seguir leyéndola.
Una licencia médica aparece como «Ausente», con sus fechas, para todos salvo la persona y Recursos Humanos.

La cuenta de administración no abre las fichas de otras personas.
Aun así, quien administra la suite puede darse el cargo Recursos Humanos o abrir la base de datos, los archivos y las copias de seguridad del servidor.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Nadie está en el grupo «Recursos Humanos»…» en {guilabel}`Ajustes` | Da el cargo a la persona encargada, como en {ref}`recursos-humanos-puesta-en-marcha`. |
| «No hay una delegación registrada…» en {guilabel}`Ajustes` | Pide a Recursos Humanos que la registre. Hasta entonces deciden el Director/a o el Subdirector/a. |
| La planilla de respaldo no aparece | Crea la carpeta o da el cargo Recursos Humanos, si faltan. Se escribe con el próximo cambio. |
| El comprobante no está en la carpeta | La carpeta no existía al registrar la solicitud. Se descarga desde la solicitud. |
| El comprobante no lleva el nombre del establecimiento | {ref}`Escríbelo <recursos-humanos-establecimiento>`. Vale para los próximos. |
| «La revisión en línea del … falló» en «Días feriados» | Comprueba que el servidor llega a `api.boostr.cl` y ejecuta la orden `holidays`. |
| Quien reemplaza al Director/a no ve {guilabel}`Por decidir` | Comprueba que tiene el cargo Subdirector/a. |
