---
tipo: guia
audiencia: usuario
apps: [recursos-humanos]
resumen: "Pedir días y seguir la solicitud; decidir como jefatura; registrar y mantener las fichas como Recursos Humanos."
perfil: Personal clínico y administrativo
version: Recursos Humanos 0.4.0
---
# Recursos Humanos

Recursos Humanos es el registro oficial del feriado legal, los días administrativos y los demás permisos del personal, según la Ley 19.378.
Una solicitud pasa por tres manos: la persona la pide, su jefatura directa la decide por delegación del Director/a y Recursos Humanos la registra.

## Requisitos

- Una cuenta de la suite. La aplicación crea tu ficha sola, con «Estatuto APS», sin jefatura directa y con la fecha de ingreso de ese día; Recursos Humanos la corrige.
- Que la administración haya instalado la aplicación ({doc}`/administracion/recursos-humanos`).
- Para decidir: ser jefatura directa, su subrogante en las fechas nombradas, o el Director/a.
- Para registrar y mantener las fichas: tener el cargo Recursos Humanos.

Ves tu ficha y tus solicitudes. Tu jefatura directa y su subrogante ven las de su equipo. Recursos Humanos y los grupos con vista general ven a todas las personas; solo Recursos Humanos cambia el registro.
De una licencia médica se guardan solo las fechas; fuera de la persona y de Recursos Humanos, todos la ven como «Ausente».
«IA» no lee los datos de Recursos Humanos ni la carpeta Unidades/Recursos Humanos.

## Pasos

### Abrir la aplicación

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Recursos Humanos`. Se abre en {guilabel}`Mis días`.

Todas las personas ven {guilabel}`Mis días` y {guilabel}`Mis solicitudes`. Según tu rol aparecen además, bajo «Jefatura», {guilabel}`Por decidir` y {guilabel}`Mi equipo`, y bajo «Recursos Humanos», {guilabel}`Por registrar`, {guilabel}`Personal` y {guilabel}`Ajustes`.

### Revisar tus días

:::{figure} ../capturas/recursos-humanos-mis-dias.png
:alt: «Mis días» con los saldos de feriado legal, días administrativos, capacitación y un permiso local, los años de servicio, la jefatura directa y los movimientos.

{guilabel}`Mis días`, con datos de ejemplo.
:::

1. Presiona {guilabel}`Mis días`.
2. Lee en cada permiso el «Saldo» y lo «Disponible».

El «Saldo» es la suma de tus movimientos y cambia cuando Recursos Humanos registra.
Lo «Disponible» es el saldo menos las solicitudes en curso.
El feriado legal se tiene al cumplir más de un año de servicio.

(recursos-humanos-cartola)=
### Descargar la «Cartola de días»

1. En {guilabel}`Mis días`, elige el {guilabel}`Año de la cartola`.
2. Presiona {guilabel}`Descargar cartola`.

El PDF trae tus saldos y los movimientos del año.

### Pedir días

:::{figure} ../capturas/recursos-humanos-nueva-solicitud.png
:alt: El diálogo «Nueva solicitud» con un feriado legal de febrero de 2027: 5 días hábiles, la tabla Año, Saldo, Disponible, Pides y Queda, el aviso del bloque de 10 días y la firma escrita.

{guilabel}`Nueva solicitud`.
:::

1. Presiona {guilabel}`Nueva solicitud`.
2. Elige el {guilabel}`Tipo de permiso`.
3. Marca el primer día en el calendario o en {guilabel}`Desde`.
4. Marca el último día en {guilabel}`Hasta`, si el permiso lo pide.
5. Revisa los días que se cuentan y lo que «Queda».
6. Escribe tus {guilabel}`Nombres`.
7. Escribe tus {guilabel}`Apellidos`: con los nombres son tu firma escrita.
8. Escribe un {guilabel}`Comentario (opcional)`; lo ve quien decide.
9. Presiona {guilabel}`Enviar solicitud`. La solicitud queda «Pendiente» en {guilabel}`Mis solicitudes`.

Según el permiso:

- **Días administrativos:** elige {guilabel}`Día completo`, {guilabel}`Medio día: mañana` o {guilabel}`Medio día: tarde`.
- **Matrimonio o unión civil** y **Nacimiento:** marca el primer día; la aplicación calcula el último.
- **Fallecimiento:** elige además el {guilabel}`Parentesco con la persona fallecida`.
- **Sin goce de remuneraciones:** se cuenta en días corridos, hasta 90 en el año.
- **Pedir acumulación del feriado legal:** guarda para el año siguiente el feriado sin usar; escribe la firma y envía.

Si estás a honorarios, informas un {guilabel}`Aviso de ausencia`:

1. Presiona {guilabel}`Nueva solicitud`.
2. Marca el primer día en {guilabel}`Desde`.
3. Marca el último día en {guilabel}`Hasta`.
4. Escribe tus {guilabel}`Nombres`.
5. Escribe tus {guilabel}`Apellidos`.
6. Presiona {guilabel}`Enviar aviso`.

### Seguir una solicitud

:::{figure} ../capturas/recursos-humanos-mis-solicitudes.png
:alt: «Mis solicitudes» con solicitudes en distintos estados y, a la derecha, el detalle de un feriado legal aprobado.

{guilabel}`Mis solicitudes`.
:::

1. Presiona {guilabel}`Mis solicitudes`.
2. Filtra con {guilabel}`Todas`, {guilabel}`En curso`, {guilabel}`Registradas` o {guilabel}`Rechazadas, desistidas o anuladas`.
3. Presiona una solicitud para ver sus días, su estado y su «Recorrido».

- **Cerrar una solicitud que nadie ha decidido:** presiona {guilabel}`Desistir`.
- **Anular una solicitud aprobada o registrada, antes de su primer día:** presiona {guilabel}`Pedir anulación`. Quien decide la confirma y Recursos Humanos la registra; ahí vuelven los días.

(recursos-humanos-comprobante)=
### Descargar el comprobante

1. En {guilabel}`Mis solicitudes`, presiona una solicitud registrada.
2. Presiona {guilabel}`Comprobante`. Se descarga «Comprobante folio N.pdf».

El comprobante lleva el nombre del establecimiento ({ref}`recursos-humanos-establecimiento`), tus datos, los días, el recorrido y las líneas para firmar.
Recursos Humanos tiene una copia en la carpeta Unidades/Recursos Humanos.

### Decidir como jefatura

:::{figure} ../capturas/recursos-humanos-por-decidir.png
:alt: «Por decidir» con un feriado legal pendiente, el aviso «También ausentes esos días» y los botones «Rechazar» y «Aprobar».

{guilabel}`Por decidir`.
:::

1. Presiona {guilabel}`Por decidir`.
2. Lee las fechas, lo disponible, el comentario y «También ausentes esos días».
3. Para aprobar, presiona {guilabel}`Aprobar`. La solicitud pasa a Recursos Humanos.

Para rechazar:

1. Presiona {guilabel}`Rechazar`.
2. Escribe el {guilabel}`Motivo del rechazo (obligatorio)`; la persona lo lee en su solicitud.
3. Presiona {guilabel}`Rechazar solicitud`.

Para una anulación pedida, presiona {guilabel}`Confirmar anulación`. Para no confirmarla:

1. Presiona {guilabel}`No confirmar`.
2. Escribe el {guilabel}`Motivo (obligatorio)`.
3. Presiona {guilabel}`No confirmar anulación`.

En un aviso de ausencia, presiona {guilabel}`Tomar conocimiento`.

Sin jefatura directa, si la jefatura está ausente sin subrogante, o mientras Recursos Humanos no registre la delegación, decide el Director/a; si está ausente, el Subdirector/a.
Las solicitudes del Director/a se deciden fuera de la aplicación.

### Ver a tu equipo

:::{figure} ../capturas/recursos-humanos-mi-equipo.png
:alt: «Mi equipo» con dos personas, sus saldos y disponibles, sus solicitudes por decidir y sus próximas ausencias.

{guilabel}`Mi equipo`.
:::

1. Presiona {guilabel}`Mi equipo`.
2. Presiona una persona para leer su ficha y sus movimientos.

### Pedir por otra persona

Cada jefatura pide por las personas a su cargo, y Recursos Humanos por cualquiera.

1. Presiona {guilabel}`Nueva solicitud`.
2. Elige a la persona en {guilabel}`En nombre de`.
3. Completa el resto como en tu propia solicitud, con los nombres y apellidos de esa persona.
4. Presiona {guilabel}`Enviar solicitud`.

(recursos-humanos-ausencias)=
### Ver las ausencias en Calendario

El calendario «Ausencias del personal», de solo lectura, lo ven quienes tienen cargo de jefatura, el Director/a y el Subdirector/a.

1. Abre {doc}`Calendario </usuario/calendario>`.
2. Lee cada ausencia registrada: «Nombre – Ausente», sin el tipo de permiso ni el motivo.

(recursos-humanos-ausente)=
### La respuesta de ausencia

La aplicación pone la respuesta de ausencia de Nextcloud ({doc}`/usuario/groupware/absence`) en tu ausencia en curso o en la próxima.
Dice «Ausente hasta el …», sin el motivo. Si eres jefatura y hay un subrogante para esas fechas, lo nombra.
Una respuesta que tú pongas no se cambia mientras dure.

### Registrar (Recursos Humanos)

:::{figure} ../capturas/recursos-humanos-por-registrar.png
:alt: «Por registrar» con solicitudes aprobadas, cada una con sus fechas, el saldo antes y después, y los botones «Ajustar días» y «Registrar».

{guilabel}`Por registrar`.
:::

1. Presiona {guilabel}`Por registrar`.
2. Presiona {guilabel}`Registrar` en la solicitud. Recibe su folio, baja el saldo y la persona recibe un aviso.

Para el personal de turno, antes de registrar:

1. Presiona {guilabel}`Ajustar días`.
2. Escribe los {guilabel}`Días del turno`.
3. Escribe el {guilabel}`Motivo del ajuste (obligatorio)`.
4. Presiona {guilabel}`Guardar ajuste`.

En una solicitud del Director/a:

1. Escribe el {guilabel}`N° del documento externo`.
2. Elige la {guilabel}`Fecha del documento`.
3. Presiona {guilabel}`Registrar`.

En una anulación confirmada, presiona {guilabel}`Registrar anulación`.

### Mantener las fichas (Recursos Humanos)

:::{figure} ../capturas/recursos-humanos-personal.png
:alt: «Personal» con la lista del personal y la ficha de una persona: fecha de ingreso, jefatura directa y los botones de la ficha.

La ficha de una persona en {guilabel}`Personal`.
:::

1. Presiona {guilabel}`Personal`.
2. Busca en {guilabel}`Buscar por nombre, cuenta o cargo`.
3. Presiona la persona para abrir su ficha.
4. Presiona el botón del cambio.
5. Completa lo que pide el formulario.
6. Presiona el botón que termina el cambio, según la tabla.

| Cambio | Termina con |
|---|---|
| {guilabel}`Fijar días administrativos`, para quien ingresó a mitad de año | {guilabel}`Guardar` |
| {guilabel}`Asignar jefatura` o {guilabel}`Cambiar turno` | {guilabel}`Guardar` |
| {guilabel}`Nombrar subrogante`, con sus fechas | {guilabel}`Nombrar` |
| {guilabel}`Registrar licencia médica`, con fechas, nombres y apellidos | {guilabel}`Registrar` |
| {guilabel}`Corregir saldo`, con un motivo; suma o resta en un año hasta el actual | {guilabel}`Guardar` |
| {guilabel}`Corregir fecha de ingreso`, {guilabel}`Corregir servicio anterior` o {guilabel}`Cambiar régimen`, con un motivo | {guilabel}`Ver recálculo` y {guilabel}`Confirmar` |

Bajo la lista, {guilabel}`Totales` suma los días pedidos, aprobados, registrados y pendientes.

### Preparar la aplicación (Recursos Humanos)

:::{figure} ../capturas/recursos-humanos-ajustes.png
:alt: «Ajustes» con las reglas de la norma y la sección «Permisos locales» con un día de cumpleaños y el formulario para agregar otro.

{guilabel}`Ajustes`.
:::

{guilabel}`Ajustes` muestra arriba «Puesta en marcha», con lo que todavía impide pedir días, y la {guilabel}`Normativa`.

Para registrar la delegación del Director/a:

1. Escribe el {guilabel}`N° de resolución`.
2. Elige la {guilabel}`Fecha`.
3. Presiona {guilabel}`Guardar delegación`.

Para agregar un permiso local:

1. Escribe su {guilabel}`Nombre`.
2. Elige {guilabel}`Días` u {guilabel}`Horas` en {guilabel}`Se cuenta en`.
3. Elige {guilabel}`Días hábiles` o {guilabel}`Días corridos` en {guilabel}`Días que toma`.
4. Escribe los {guilabel}`Días por año` (u {guilabel}`Horas por año`).
5. Activa o desactiva {guilabel}`Se puede tomar por medios días`, {guilabel}`Lo no usado caduca al cierre del año` y {guilabel}`Requiere aprobación de la jefatura`, que viene activado.
6. Presiona {guilabel}`Agregar permiso local`.

Para cambiar sus días por año:

1. Presiona {guilabel}`Cambiar días por año`.
2. Escribe la cantidad.
3. Elige la fecha en {guilabel}`Vigente desde`.
4. Presiona {guilabel}`Guardar versión`.

Para agregar un día feriado:

1. Elige el {guilabel}`Día`.
2. Escribe el {guilabel}`Nombre`.
3. Elige el {guilabel}`Alcance`.
4. Presiona {guilabel}`Agregar día feriado`. {guilabel}`Quitar` borra los que agregaste.

(recursos-humanos-carga-inicial)=
### Cargar fichas y saldos desde Excel (Recursos Humanos)

1. En {guilabel}`Ajustes`, en «Carga inicial», presiona {guilabel}`Descargar planilla`.
2. Cambia en la hoja «Personas» lo que haya que corregir.
3. Cambia o borra en «Jefatura (cuenta)» cada jefatura propuesta que no corresponda.
4. Presiona {guilabel}`Subir planilla`.
5. Revisa las filas aceptadas y las rechazadas con su motivo.
6. Presiona {guilabel}`Guardar`.

Si la ficha no tiene jefatura, la planilla propone la de su sector o unidad.
La celda viene vacía si la persona es la jefatura, está en varios sectores o unidades o en ninguno, o su grupo no tiene una jefatura única con cuenta habilitada.
{guilabel}`Guardar` escribe las jefaturas propuestas, aunque subas la planilla sin cambios.
La revisión no nombra la jefatura: compruébala antes en la planilla.
Si borras una propuesta, la próxima planilla la repite.

La aplicación reescribe «Planilla de respaldo.xlsx» en Unidades/Recursos Humanos después de cada cambio.
Para corregir desde una copia:

1. En {guilabel}`Ajustes`, en «Planilla de respaldo», presiona {guilabel}`Subir planilla`.
2. Elige la copia corregida.
3. Revisa las filas aceptadas y las rechazadas con su motivo.
4. Presiona {guilabel}`Guardar`.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Tus días aparecerán aquí» | Espera: la aplicación crea tu ficha sola. |
| «Falta completar» en días administrativos | Pide a Recursos Humanos que los fije. |
| «Recursos Humanos aún no fija tus días administrativos de 2026: ingresaste a mitad de año.» | Pide a Recursos Humanos que corrija tu fecha de ingreso o fije los días. |
| «Escribe los nombres y los apellidos.» | Completa {guilabel}`Nombres` y {guilabel}`Apellidos`. |
| «Ya tienes una solicitud en esas fechas: …» | Elige otras fechas o desiste de la otra solicitud. |
| «2027: pides 40 días hábiles y tu disponible es 15: saldo 15.» | Pide menos días. |
| «En esas fechas no hay días hábiles: son fines de semana o días feriados.» | Elige otro rango. |
| «Pide más de lo disponible en 2026.» (en {guilabel}`Por decidir`) | Rechaza con el motivo, para que la persona pida de nuevo. |
| «No se pudo descargar el comprobante.» | Presiona {guilabel}`Comprobante` otra vez. |
| «La planilla pesa más de 5 MB.» | Quita imágenes y contenido agregado, y súbela de nuevo. |
| «La planilla no trae la hoja «Saldos»: corrige la planilla de respaldo de la carpeta «Recursos Humanos».» | En «Planilla de respaldo», sube una copia de la planilla de respaldo. |
| «No se pudieron leer los días feriados de 2026. Recarga la página.» | Recarga la página. |
