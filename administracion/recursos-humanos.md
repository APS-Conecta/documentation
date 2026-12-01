---
tipo: guia
audiencia: administracion
apps: [recursos-humanos]
resumen: "Lo que «Recursos Humanos» necesita del servidor; grupos con vista general, órdenes occ, trabajos en segundo plano y cierre de año."
---
# «Recursos Humanos»

## Objetivo

«Recursos Humanos» es la aplicación propia de APS Conecta para el registro oficial del feriado legal, los días administrativos y los demás permisos del personal, según la Ley 19.378. Lo que ven el personal, las jefaturas y Recursos Humanos está en {doc}`/usuario/recursos-humanos`.

Esta guía es para quien administra el servidor: qué necesita la aplicación, cómo elegir los grupos con vista general, qué hacen sus trabajos en segundo plano y sus órdenes `occ`, y cómo funciona el cierre de año.

Un administrador de Nextcloud no ve ni cambia el registro por serlo: lee las fichas solo si pertenece al grupo de cargo Recursos Humanos o a un grupo con vista general, y solo Recursos Humanos escribe.

## Requisitos

- Nextcloud 34 con PHP 8.2 a 8.5, como pide la aplicación en su `appinfo/info.xml`. «Recursos Humanos» está en construcción, sin versión publicada, y la suite todavía no la instala: no está en el manifiesto de aplicaciones de APS Conecta Gestión.
- Los grupos de cargo que crea el Provisionador de la suite. La aplicación lee los roles de tres de ellos:

  | Grupo | Rol |
  |---|---|
  | `role-recursos-humanos` | Recursos Humanos: registra y completa las fichas |
  | `role-director-cesfam` | Director/a: decide las solicitudes de quien no tiene jefatura directa |
  | `role-subdirector-jefe-tecnico` | Subdirector/a: decide como Director/a (S) cuando el Director/a está ausente |

  Las jefaturas directas no son un grupo: Recursos Humanos las asigna en cada ficha.
- La aplicación Carpetas de equipo y una carpeta de equipo montada en `Unidades/Recursos Humanos`, donde va la planilla de respaldo. La aplicación no crea esa carpeta; sin ella, o sin una persona en el grupo `role-recursos-humanos`, la planilla de respaldo no se escribe. La aplicación fija los grupos de la carpeta cada vez que reescribe la planilla y cada vez que cambian los grupos con vista general: `role-recursos-humanos` con todos los permisos, los grupos con vista general solo para leer y ningún otro grupo.
- Los trabajos en segundo plano de la plataforma en marcha (cron), y un trabajador que corra, al menos una vez por minuto, la reescritura de la planilla de respaldo, para que la planilla muestre cada cambio dentro del minuto:

  ```
  sudo -E -u www-data php occ background-job:worker -t 30 \
    'OCA\RecursosHumanos\BackgroundJob\RecordSheetRewrite'
  ```

  La orden termina a los 30 segundos; el servicio que la corre la vuelve a lanzar.
- Salida a internet hacia `api.boostr.cl`, de donde la revisión en línea lee la lista nacional de días feriados. Sin salida, la aplicación sigue con la lista que trae y **Ajustes › Días feriados** avisa que la revisión falló.

## Pasos

### Elegir los grupos con vista general

Los integrantes de un grupo con vista general ven **Personal** completo, con los días, las solicitudes y los saldos de todas las personas, y sus totales, sin poder cambiar nada. Abren la carpeta Unidades/Recursos Humanos solo para leer. Solo un administrador de Nextcloud los elige.

1. Abrir **Recursos Humanos** y elegir **Ajustes**.
2. En **Grupos con vista general**, elegir uno o más grupos en **Grupos**.
3. Presionar **Guardar grupos**. La elección reemplaza la anterior; sin grupos, solo Recursos Humanos ve a todas las personas.

:::{figure} ../capturas/recursos-humanos-grupos-con-vista-general.png
:alt: «Ajustes» de un administrador de Nextcloud con la sección «Grupos con vista general», el selector «Grupos» vacío y el botón «Guardar grupos».

**Grupos con vista general** en **Ajustes**.
:::

### Conocer los trabajos en segundo plano

| Trabajo | Cada cuánto | Qué hace |
|---|---|---|
| `GrantsDue` | Cada hora | Escribe las concesiones del año a medida que vencen: el feriado legal, su alza por años de servicio, los días administrativos y la capacitación |
| `HolidayRefresh` | Cada hora; lee la lista en línea en su primera vuelta tras la instalación, cada 1 de diciembre y 2 de enero, y cada semana de diciembre y enero | Suma a la lista nacional de días feriados los días que se anuncian tarde y recalcula las solicitudes que cubren cada día nuevo |
| `YearClose` | Cada hora | El 1 de enero hace el cierre del año anterior; el 2 de noviembre, el 1 y el 21 de diciembre avisa a cada persona los días que vencerían |
| `RecordSheetRewrite` | Después de cada cambio | Reescribe la planilla de respaldo |

La lista nacional de días feriados de 2026 y 2027 viene con la aplicación; desde el 1 de diciembre, la revisión en línea lee la del año siguiente.

### Correr una orden `occ`

Cada trabajo tiene su orden, para correrlo de inmediato o para una fecha dada:

| Orden | Qué hace |
|---|---|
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

## Verificación

- Tras guardar los grupos con vista general, **Ajustes** dice «Guardado.» y un integrante de esos grupos ve **Personal**.
- Tras un cambio en el registro, `Unidades/Recursos Humanos/Planilla de respaldo.xlsx` lo muestra dentro del minuto.
- `occ recursos_humanos:year-close` sobre un año ya cerrado responde que no escribe nada.
- **Ajustes › Días feriados** dice «revisada en línea el» con la fecha de la última revisión.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| La planilla de respaldo no aparece | Falta la carpeta de equipo `Unidades/Recursos Humanos`, la aplicación Carpetas de equipo o una persona en `role-recursos-humanos` | Crear la carpeta de equipo con ese punto de montaje y revisar el grupo |
| La planilla de respaldo tarda en cambiar | No corre el trabajador de la reescritura | Poner en marcha el trabajador de los requisitos |
| «La revisión en línea del … falló» en **Días feriados** | El servidor no llegó a `api.boostr.cl` | Revisar la salida a internet y correr `occ recursos_humanos:holidays` |
| «Solo un administrador de Nextcloud elige los grupos con vista general.» | Quien guarda no es administrador de Nextcloud | Pedir el cambio a un administrador |
| «Recursos Humanos» no muestra **Por decidir** al Subdirector/a | La cuenta no está en `role-subdirector-jefe-tecnico` | Agregar la cuenta a ese grupo de cargo |
