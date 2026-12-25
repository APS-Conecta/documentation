---
tipo: referencia
audiencia: proyecto
apps: [recursos-humanos]
resumen: "Cambios de recursos-humanos visibles para usuarios y administradores, agrupados por versión."
---
# Novedades de recursos-humanos

## Resumen

Esta página registra los cambios de recursos-humanos que ve una persona usuaria o administradora, agrupados por versión. Los cambios aún no publicados aparecen como «Próxima versión». «Recursos Humanos» es una aplicación propia, sin upstream: su historial completo vive en el registro de cambios del repositorio, en inglés.

## Tabla

| Versión | Fecha | Cambios visibles |
| --- | --- | --- |
| v0.4.0 | 2026-12-25 | «Carga inicial» propone la jefatura de cada persona sin una: la de su sector o unidad. Recursos Humanos la confirma, la cambia o la borra en la planilla antes de «Guardar». |
| v0.4.0 | 2026-12-25 | «Ajustes» muestra sus datos aunque se abra desde un enlace directo. |
| v0.4.0 | 2026-12-25 | Los días que vuelven por un feriado se llaman «Devolución por feriado» en «Mis días» y en la ficha, igual que en la cartola. |
| v0.4.0 | 2026-12-25 | La planilla de respaldo y las tareas automáticas conocen un permiso local recién agregado sin esperar un reinicio. |
| v0.3.0 | 2026-12-23 | **Antes de actualizar:** la actualización borra el RUT y los nombres y apellidos escritos en cada ficha. La ficha se identifica por la cuenta y muestra su nombre. |
| v0.3.0 | 2026-12-23 | **Antes de actualizar:** para integraciones: la API v1 cambia una sola vez. Las rutas de personas usan la cuenta en lugar del RUT, y pedir días exige `givenNames` y `surnames`. |
| v0.3.0 | 2026-12-23 | Cada cuenta habilitada tiene su ficha sin que nadie la cree; Recursos Humanos la corrige. |
| v0.3.0 | 2026-12-23 | Cada solicitud lleva una firma escrita, con «Nombres» y «Apellidos», que sale en el comprobante. |
| v0.3.0 | 2026-12-23 | «Descargar cartola» entrega un PDF con los saldos y los movimientos de un año. |
| v0.3.0 | 2026-12-23 | Quien decide ve «También ausentes esos días»: quiénes más de su equipo faltan en esas fechas. |
| v0.3.0 | 2026-12-23 | La plataforma muestra «Ausente hasta el …» durante una ausencia, sin el motivo. |
| v0.3.0 | 2026-12-23 | Una solicitud que espera dos días hábiles recuerda una vez a quien debe decidirla o registrarla. |
| v0.3.0 | 2026-12-23 | Recursos Humanos puede corregir el servicio anterior y el turno de una persona, y «Carga inicial» corrige muchas fichas a la vez. |
| v0.3.0 | 2026-12-23 | Mientras no se registre la delegación, decide el Director/a, o el Subdirector/a si está ausente. «Puesta en marcha», en «Ajustes», dice qué falta para empezar. |
| v0.2.0 | 2026-12-22 | El recuadro «Mis días» muestra en Inicio la próxima ausencia y los días disponibles de cada persona y, a una jefatura, lo que espera su decisión y quién falta hoy. |
| v0.1.1 | 2026-12-08 | La reescritura de la planilla de respaldo y cada cambio de los grupos con vista general modifican solo los permisos del grupo de cargo Recursos Humanos y de los grupos con vista general sobre la carpeta `Unidades/Recursos Humanos`. Los demás grupos conservan su permiso, y un grupo que se quita de los grupos con vista general pierde el suyo. |
| v0.1.0 | 2026-12-01 | Primera versión publicada. La persona pide el feriado legal, los días administrativos y los demás permisos en **Nueva solicitud**, ve sus saldos en **Mis días** y sigue cada solicitud en **Mis solicitudes**; su jefatura, o quien la subroga, decide en **Por decidir** y ve a su equipo en **Mi equipo**; Recursos Humanos registra lo aprobado en **Por registrar** y completa las fichas en **Personal**. El uso diario está en {doc}`/usuario/recursos-humanos`. |
