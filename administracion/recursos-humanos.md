---
tipo: guia
audiencia: administracion
apps: [recursos-humanos]
resumen: "Lo que «Recursos Humanos» necesita del servidor; vista general, órdenes occ, trabajos en segundo plano, cierre de año, webhooks y registro de auditoría."
---
# «Recursos Humanos»

## Objetivo

«Recursos Humanos» es la aplicación propia de APS Conecta para el registro oficial del feriado legal, los días administrativos y los demás permisos del personal, según la Ley 19.378. Lo que ven el personal, las jefaturas y Recursos Humanos está en {doc}`/usuario/recursos-humanos`.

Esta guía es para quien administra el servidor: qué necesita la aplicación, cómo elegir los grupos con vista general y el nombre del establecimiento del comprobante, qué hacen sus trabajos en segundo plano y sus órdenes `occ`, cómo funciona el cierre de año, cómo enviar sus eventos a otros sistemas y qué deja en el registro de auditoría.

Un administrador de Nextcloud no ve ni cambia el registro por serlo: lee las fichas solo si pertenece al grupo de cargo Recursos Humanos o a un grupo con vista general, y solo Recursos Humanos escribe.

## Requisitos

- Nextcloud 34 con PHP 8.2 a 8.5, como pide la aplicación en su `appinfo/info.xml`. «Recursos Humanos» es una aplicación opcional de la suite: el asistente de instalación de APS Conecta Gestión la ofrece desactivada por omisión.
- Los grupos de cargo que crea el Provisionador de la suite. La aplicación lee los roles de tres de ellos:

  | Grupo | Rol |
  |---|---|
  | `role-recursos-humanos` | Recursos Humanos: registra y corrige las fichas |
  | `role-director-cesfam` | Director/a: decide las solicitudes de quien no tiene jefatura directa |
  | `role-subdirector-jefe-tecnico` | Subdirector/a: decide como Director/a (S) cuando el Director/a está ausente |

  Las jefaturas directas no son un grupo: Recursos Humanos las asigna en cada ficha. Mientras nadie esté en `role-recursos-humanos` o en `role-director-cesfam`, **Ajustes › Puesta en marcha** lo dice y nombra quién lo corrige.

  Ven en Calendario el calendario «Ausencias del personal» ({ref}`recursos-humanos-ausencias`) los integrantes del grupo de categoría `cat-jefaturas` (también lo crea el Provisionador) y los de `role-director-cesfam` y `role-subdirector-jefe-tecnico`.
- La aplicación Carpetas de equipo y una carpeta de equipo montada en `Unidades/Recursos Humanos`, donde van la planilla de respaldo y la copia de cada comprobante ({ref}`recursos-humanos-comprobante`). La instalación de la suite crea esa carpeta cuando el establecimiento elige «Recursos Humanos» en «Revisar»; la aplicación no la crea. Sin ella, o sin una persona en el grupo `role-recursos-humanos`, la planilla de respaldo no se escribe. Sin ella, el comprobante queda solo en la aplicación, desde donde se descarga. Cada vez que reescribe la planilla y cada vez que cambian los grupos con vista general, la aplicación da la carpeta a `role-recursos-humanos` con todos los permisos y a los grupos con vista general solo para leer. Cuando un administrador saca un grupo de los grupos con vista general, la aplicación le quita la carpeta, salvo a `role-recursos-humanos`. Los demás grupos conservan su permiso sobre la carpeta, como el que la instalación de la suite da a `role-director-cesfam`, `role-subdirector-jefe-tecnico` y `role-secretario-direccion`.
- Los trabajos en segundo plano de la plataforma en marcha (cron), y un trabajador que corra, al menos una vez por minuto, la reescritura de la planilla de respaldo, para que la planilla muestre cada cambio dentro del minuto:

  ```
  sudo -E -u www-data php occ background-job:worker -t 30 \
    'OCA\RecursosHumanos\BackgroundJob\RecordSheetRewrite'
  ```

  La orden termina a los 30 segundos; el servicio que la corre la vuelve a lanzar.
- Salida a internet hacia `api.boostr.cl`, de donde la revisión en línea lee la lista nacional de días feriados. Sin salida, la aplicación sigue con la lista que trae y **Ajustes › Días feriados** avisa que la revisión falló.

## Pasos

### Conocer las fichas por defecto

La aplicación crea la ficha de cada cuenta habilitada: al crearse la cuenta, al instalar o actualizar la aplicación y, si aún falta, en el trabajo horario `DefaultRecords`. Lleva como fecha de ingreso ese día, régimen «Estatuto APS», sin servicio público anterior, sin turnos ni jefatura directa, y las concesiones que correspondan. Las cuentas deshabilitadas no reciben ficha. Recursos Humanos corrige los valores ({doc}`/usuario/recursos-humanos`).

### Conocer la jefatura que propone «Carga inicial»

En **Ajustes › Carga inicial**, Recursos Humanos descarga una planilla para corregir las fichas ({ref}`recursos-humanos-carga-inicial`). Para cada ficha sin jefatura directa, la planilla propone la cuenta que administra el grupo del sector o de la unidad de la persona, que la aplicación reconoce por su identificador, `team-…`. Recursos Humanos la mantiene, la cambia o la borra, y solo **Guardar** la escribe en la ficha.

La planilla propone una jefatura solo si la persona está en un único grupo `team-…` y ese grupo tiene un único administrador, con la cuenta habilitada y distinto de la persona. En los demás casos la celda queda vacía y Recursos Humanos puede elegir la cuenta.

### Elegir los grupos con vista general

Los integrantes de un grupo con vista general ven **Personal** completo, con los días, las solicitudes y los saldos de todas las personas, y sus totales, sin poder cambiar nada. Abren la carpeta Unidades/Recursos Humanos solo para leer. Solo un administrador de Nextcloud los elige.

1. Abrir **Recursos Humanos** y elegir **Ajustes**.
2. En **Grupos con vista general**, elegir uno o más grupos en **Grupos**.
3. Presionar **Guardar grupos**. La elección reemplaza la anterior; sin grupos, solo Recursos Humanos ve a todas las personas.

:::{figure} ../capturas/recursos-humanos-grupos-con-vista-general.png
:alt: «Ajustes» de un administrador de Nextcloud con la sección «Grupos con vista general», el selector «Grupos» vacío y el botón «Guardar grupos».

**Grupos con vista general** en **Ajustes**.
:::

(recursos-humanos-establecimiento)=
### Fijar el nombre del establecimiento del comprobante

Al registrar una solicitud, la aplicación genera su comprobante en PDF ({ref}`recursos-humanos-comprobante`). Su primera línea es el nombre del establecimiento, que la aplicación lee de la clave `establishment` de su configuración. Sin esa clave, el comprobante empieza en su título, «Comprobante de permiso».

En una instalación con el {doc}`asistente </administracion/instalar-gestion-aio>`, el paso «Pasos de la suite» del {doc}`aprovisionamiento </administracion/aprovisionamiento>` escribe en esa clave el nombre corto del establecimiento, esté o no habilitada la aplicación. Si después cambias la clave, la suite conserva tu cambio, también al actualizarse. En un servidor instalado de otra forma, se fija con esta orden:

```
sudo -E -u www-data php occ config:app:set recursos_humanos establishment --value="<nombre del establecimiento>"
```

El nombre aparece en los comprobantes que se generan después; los ya generados no cambian.

### Conocer los trabajos en segundo plano

| Trabajo | Cada cuánto | Qué hace |
|---|---|---|
| `DefaultRecords` | Cada hora | Crea la ficha por defecto de las cuentas habilitadas que no la tienen |
| `OutOfOffice` | Cada hora | Pone al día la respuesta de ausencia de cada persona ({ref}`recursos-humanos-ausente`) |
| `Reminders` | Cada hora | Envía los recordatorios de las solicitudes que llevan 2 días hábiles esperando decisión o registro |
| `GrantsDue` | Cada hora | Escribe las concesiones del año a medida que vencen: el feriado legal, su alza por años de servicio, los días administrativos y la capacitación |
| `HolidayRefresh` | Cada hora; lee la lista en línea en su primera vuelta tras la instalación, cada 1 de diciembre y 2 de enero, y cada semana de diciembre y enero | Suma a la lista nacional de días feriados los días que se anuncian tarde y recalcula las solicitudes que cubren cada día nuevo |
| `YearClose` | Cada hora | El 1 de enero hace el cierre del año anterior; el 2 de noviembre, el 1 y el 21 de diciembre avisa a cada persona los días que vencerían |
| `RecordSheetRewrite` | Después de cada cambio | Reescribe la planilla de respaldo |

La lista nacional de días feriados de 2026 y 2027 viene con la aplicación; desde el 1 de diciembre, la revisión en línea lee la del año siguiente.

### Correr una orden `occ`

Cada trabajo tiene su orden, para correrlo de inmediato o para una fecha dada:

| Orden | Qué hace |
|---|---|
| `occ recursos_humanos:default-records [--date=AAAA-MM-DD]` | Crea la ficha por defecto de las cuentas habilitadas sin ficha, con ese día como ingreso |
| `occ recursos_humanos:out-of-office [--date=AAAA-MM-DD]` | Pone al día las respuestas de ausencia a ese día |
| `occ recursos_humanos:reminders [--date=AAAA-MM-DD]` | Envía los recordatorios que correspondan ese día; cada uno sale una sola vez |
| `occ recursos_humanos:grants [--date=AAAA-MM-DD]` | Escribe las concesiones vencidas hasta ese día |
| `occ recursos_humanos:holidays [--year=AAAA]` | Revisa en línea la lista nacional de días feriados de ese año y recalcula las solicitudes que cubre cada día nuevo |
| `occ recursos_humanos:year-close [--date=AAAA-MM-DD]` | Cierra el año anterior a ese día |
| `occ recursos_humanos:lapse-warnings [--date=AAAA-MM-DD]` | Avisa a cada persona los días que vencerían en el cierre del año de ese día |

Sin `--date`, cada orden usa el día de hoy en Chile; sin `--year`, el año en curso. `year-close` y `lapse-warnings` no repiten lo ya hecho: un año cerrado no se vuelve a cerrar. Por ejemplo:

```
sudo -E -u www-data php occ recursos_humanos:year-close --date=2027-01-01
```

### Entender el cierre de año

El 1 de enero, el trabajo `YearClose` cierra el año anterior:

1. Vencen los días administrativos, la capacitación y los permisos locales que caducan sin usar.
2. Vence el feriado legal sin usar, salvo que la persona tenga registrada la acumulación de ese año. Nunca quedan más de dos períodos: uno más antiguo vence.
3. Los días que retienen las solicitudes en curso de ese año pasan al año nuevo en su propio período, y su registro los descuenta de ahí.
4. Se escriben las concesiones del año nuevo.

Un año cerrado no recibe movimientos: lo que cae en él se escribe en el año siguiente como «Corrección de» ese año.

(recursos-humanos-eventos)=
### Enviar los eventos a otros sistemas

Cada cambio de estado de una solicitud y cada movimiento escrito es un evento de Nextcloud que la app {nc-ref}`Receptores de webhooks <webhook_listeners>` (`webhook_listeners`) reenvía a otro sistema. La aplicación no registra ningún webhook: los registra un administrador, uno por evento. Cada clase está bajo `OCA\RecursosHumanos\Events\`:

| Evento | Cuándo ocurre |
|---|---|
| `RequestSubmitted` | Una persona, o quien la ingresa en su nombre, envía una solicitud o un aviso de ausencia |
| `RequestDecided` | Quien decide aprueba o rechaza la solicitud |
| `RequestAcknowledged` | Quien decide toma conocimiento de un aviso de ausencia |
| `RequestWithdrawn` | La persona desiste de la solicitud |
| `RequestCancellationAsked` | La persona pide la anulación |
| `RequestCancellationConfirmed` | Quien decide confirma la anulación pedida |
| `RequestCancellationNotConfirmed` | Quien decide no confirma la anulación; la solicitud queda como estaba |
| `RequestRegistered` | Recursos Humanos registra la solicitud o una licencia médica |
| `RequestCancellationRegistered` | Recursos Humanos registra la anulación confirmada |
| `RequestRecounted` | Un cambio en la lista de días feriados vuelve a contar los días de la solicitud |
| `MovementWritten` | Se escribe un movimiento: una concesión, un uso, una anulación, un cierre de año o una corrección, entre otros |

Un evento de solicitud lleva, en `request`, el identificador de la solicitud (`id`), la cuenta de la persona (`uid`), si es un permiso o una acumulación (`kind`: `leave` o `accumulation`), el tipo de permiso (`leaveType` y su nombre, `leaveTypeTitle`), el primer y el último día (`from`, `to`), la unidad (`measure`: `days` o `hours`), lo que contó la aplicación (`days`), el ajuste de Recursos Humanos (`adjustedDays`), el estado (`state`) y el de su anulación (`cancellation`). Una licencia médica va como `absent`, «Ausente», solo con sus fechas: sin tipo, sin unidad y sin días. Por ejemplo, el cuerpo que recibe el otro sistema cuando Recursos Humanos registra un feriado legal:

```json
{
  "event": {
    "class": "OCA\\RecursosHumanos\\Events\\RequestRegistered",
    "request": {
      "id": 41, "uid": "jperez", "kind": "leave",
      "leaveType": "annualLeave", "leaveTypeTitle": "Feriado legal",
      "from": "2027-03-01", "to": "2027-03-05", "measure": "days",
      "days": 5, "adjustedDays": null, "state": "registered", "cancellation": null
    }
  },
  "user": { "uid": "mgonzalez", "displayName": "María González" },
  "time": 1803902400
}
```

Un `MovementWritten` lleva, en `movement`, el identificador del movimiento (`id`), la cuenta de la persona (`uid`), el tipo de permiso (`leaveType`, `leaveTypeTitle`), el año del saldo (`period`), la fecha (`date`), la clase de movimiento (`kind`, como `grant`, `use`, `cancellation`, `yearClose` o `correction`), la cantidad con su signo (`quantity`) y la solicitud de la que viene (`request`), nunca su motivo.

Para registrar los webhooks:

1. Activar la app de webhooks:

   ```
   sudo -E -u www-data php occ app:enable webhook_listeners
   ```

2. Con una cuenta de administrador, registrar un webhook por cada evento que el otro sistema necesita, con la API OCS de la app de webhooks:

   ```
   curl -u admin:contraseña-de-aplicación -X POST \
     -H 'OCS-APIRequest: true' -H 'Accept: application/json' \
     -H 'Content-Type: application/json' \
     -d '{"httpMethod": "POST", "uri": "https://<sistema>/<ruta>", "event": "OCA\\RecursosHumanos\\Events\\RequestRegistered"}' \
     https://<servidor>/ocs/v2.php/apps/webhook_listeners/api/v1/webhooks
   ```

3. Revisar los registrados con `occ webhook_listeners:list`.

La app de webhooks envía cada evento desde un trabajo en segundo plano: con el cron de cada 5 minutos, un evento llega hasta 5 minutos después. Un trabajador para ese trabajo lo envía antes ({nc-ref}`Acelerar el envío de webhooks <webhook_dispatch>`). Los envíos no llegan en un orden fijo: el otro sistema no debe depender del orden de llegada, sino del estado de la solicitud y de la fecha del movimiento.

(recursos-humanos-auditoria)=
### Revisar el registro de auditoría

Cada decisión, registro, corrección, recálculo, jefatura asignada, subrogante, delegación y cambio de ajustes deja una línea en el {nc-ref}`registro de auditoría <config-admin-audit>` de Nextcloud, con la cuenta que actuó. La línea nombra la acción y los identificadores sobre los que actuó; nunca un nombre ni un motivo. Lo que una persona pide para sí, como una solicitud o un desistimiento, y la toma de conocimiento de un aviso de ausencia no dejan línea.

La app `admin_audit` escribe esas líneas en el nivel informativo, bajo el nivel de registro predeterminado. Para que queden en `audit.log`, activar la app y dejar pasar sus líneas:

```
sudo -E -u www-data php occ app:enable admin_audit
sudo -E -u www-data php occ config:system:set log.condition apps 0 --value=admin_audit
```

Cada línea empieza con `Recursos Humanos: `:

| Acción | Línea |
|---|---|
| **Aprobar** o **Rechazar** | `Request <id> approved`, `Request <id> rejected` |
| **Confirmar anulación** o **No confirmar** | `Request <id> cancellation confirmed`, `Request <id> cancellation not confirmed` |
| **Registrar** una solicitud o **Registrar licencia médica** | `Request <id> registered` |
| **Ajustar días** | `Request <id> days adjusted` |
| **Registrar anulación** | `Request <id> cancellation registered` |
| Un día feriado nuevo o quitado vuelve a contar una solicitud | `Request <id> recounted` |
| **Cambiar régimen** | `Regime changed in record <id>` |
| **Corregir fecha de ingreso** | `Start date corrected in record <id>` |
| **Corregir servicio anterior** | `Prior service corrected in record <id>` |
| **Cambiar turno** | `Shift changed in record <id>` |
| **Asignar jefatura** | `Jefatura assigned in record <id>` |
| **Corregir saldo**, o cada saldo que cambia una planilla de respaldo corregida o la carga inicial al guardarla | `Balance corrected by Movement <id>` |
| **Nombrar subrogante** | `Stand-in <id> named` |
| **Guardar delegación** | `Delegation <id> recorded` |
| **Guardar grupos** en **Grupos con vista general** | `Overview groups set` |
| Agregar o quitar un día feriado | `Public holiday <id> added`, `Public holiday <id> removed` |
| Agregar o cambiar un permiso local | `Local leave type <id> added`, `Local leave type <id> changed` |

## Verificación

- Tras guardar los grupos con vista general, **Ajustes** dice «Guardado.» y un integrante de esos grupos ve **Personal**.
- Tras un cambio en el registro, `Unidades/Recursos Humanos/Planilla de respaldo.xlsx` lo muestra dentro del minuto.
- Tras registrar una solicitud, `Unidades/Recursos Humanos` guarda «Comprobante folio N.pdf», que empieza con el nombre del establecimiento.
- `occ recursos_humanos:year-close` sobre un año ya cerrado responde que no escribe nada.
- **Ajustes › Días feriados** dice «revisada en línea el» con la fecha de la última revisión.
- `occ webhook_listeners:list` muestra un webhook por cada evento registrado, y tras registrar una solicitud el otro sistema recibe su `RequestRegistered`.
- Tras aprobar una solicitud, `audit.log` tiene la línea `Recursos Humanos: Request <id> approved` con la cuenta que la aprobó.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| La planilla de respaldo no aparece | Falta la carpeta de equipo `Unidades/Recursos Humanos`, la aplicación Carpetas de equipo o una persona en `role-recursos-humanos` | Si la suite se instaló con «Recursos Humanos», su próxima actualización ({doc}`/administracion/instalar-gestion-aio`) vuelve a crear la carpeta; en una suite instalada sin la aplicación, crear la carpeta de equipo con ese punto de montaje. Revisar el grupo |
| El comprobante no empieza con el nombre del establecimiento | La clave `establishment` no está fijada | Fijarla como en {ref}`recursos-humanos-establecimiento`; vale para los comprobantes que se generan después |
| La planilla de respaldo tarda en cambiar | No corre el trabajador de la reescritura | Poner en marcha el trabajador de los requisitos |
| «La revisión en línea del … falló» en **Días feriados** | El servidor no llegó a `api.boostr.cl` | Revisar la salida a internet y correr `occ recursos_humanos:holidays` |
| «Solo un administrador de Nextcloud elige los grupos con vista general.» | Quien guarda no es administrador de Nextcloud | Pedir el cambio a un administrador |
| «Recursos Humanos» no muestra **Por decidir** al Subdirector/a | La cuenta no está en `role-subdirector-jefe-tecnico` | Agregar la cuenta a ese grupo de cargo |
| Los eventos llegan minutos después del cambio | La app de webhooks los envía con el cron | Poner en marcha un trabajador para el envío de webhooks |
| `audit.log` no tiene líneas de «Recursos Humanos» | La app `admin_audit` no está activa o el nivel de registro no deja pasar sus líneas | Activar la app y fijar `log.condition` como en {ref}`recursos-humanos-auditoria` |
