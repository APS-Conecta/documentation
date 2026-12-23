---
tipo: guia
audiencia: usuario
apps: [recursos-humanos]
resumen: "Pedir días y leer «Mis días»; decidir como jefatura o subrogante; registrar, corregir y cargar el registro oficial como Recursos Humanos."
---
# «Recursos Humanos»

## Objetivo

«Recursos Humanos» es el registro oficial del establecimiento para el feriado legal, los días administrativos y los demás permisos del personal, según la Ley 19.378.

- **Personal:** pedir días en **Nueva solicitud**, ver el saldo y lo disponible en **Mis días** y seguir cada solicitud, y descargar su comprobante, en **Mis solicitudes**.
- **Jefaturas y subrogantes:** decidir las solicitudes del equipo en **Por decidir** y ver al equipo en **Mi equipo**.
- **Recursos Humanos:** registrar lo aprobado en **Por registrar**, corregir las fichas en **Personal** y mantener en **Ajustes** la delegación, los días feriados, los permisos locales, la carga inicial y la planilla de respaldo.

Una solicitud pasa por tres manos: la persona la pide, su jefatura directa la decide por delegación del Director/a y Recursos Humanos la registra. Solo al registrarla cambia el saldo, con un movimiento fechado que nunca se borra: el saldo es la suma de los movimientos. Lo disponible es el saldo menos las solicitudes en curso, pendientes o aprobadas sin registrar; ninguna solicitud puede pedir más que lo disponible.

Las notificaciones de Nextcloud avisan a quien decide cuando alguien pide días, y a la persona cuando su solicitud se decide o se registra. Además, quien decide recibe un solo recordatorio de la solicitud que lleva 2 días hábiles sin decisión, y Recursos Humanos uno de la que lleva 2 días hábiles esperando su registro.

### Privacidad

- Cada persona ve su propia ficha y sus solicitudes. La jefatura directa, y quien la subroga mientras corre su rango, ve las de su equipo.
- Recursos Humanos y los integrantes de los grupos con vista general ven a todas las personas; solo Recursos Humanos cambia el registro.
- Una licencia médica se registra solo con sus fechas, sin diagnóstico ni documento. Fuera de la persona y de Recursos Humanos, todos la ven como «Ausente».
- El calendario «Ausencias del personal» muestra cada ausencia registrada como «Nombre – Ausente», sin el tipo de permiso, y solo lo ven las jefaturas, el Director/a y el Subdirector/a ({ref}`recursos-humanos-ausencias`).
- «IA» nunca lee los datos de «Recursos Humanos» ni la carpeta Unidades/Recursos Humanos.

## Requisitos

- Una cuenta de la plataforma habilitada. La aplicación crea su ficha con valores por defecto al crearse la cuenta: fecha de ingreso ese día, «Estatuto APS», sin servicio público anterior, sin turnos y sin jefatura directa. Recursos Humanos corrige lo que no corresponda en **Personal** o con la **Carga inicial**. La ficha lleva el nombre de la cuenta, que sigue sus cambios y se conserva si la cuenta se borra. Si la fecha de ingreso de la ficha es posterior al 1 de enero, mientras Recursos Humanos no fije los días administrativos del año (o corrija la fecha de ingreso), la persona solo puede pedir los tipos de permiso sin saldo.
- Para decidir: ser la jefatura directa que Recursos Humanos asigna a la persona, su subrogante en el rango de fechas, o el Director/a. Las jefaturas y sus subrogantes deciden por la delegación del Director/a que Recursos Humanos registra en **Ajustes**; mientras no la registre, decide el Director/a o, si está ausente, el Subdirector/a.
- Para registrar: pertenecer al grupo de cargo Recursos Humanos.
- «Recursos Humanos» es una aplicación opcional de la suite, desactivada por omisión; la administración del establecimiento decide instalarla ({doc}`/administracion/recursos-humanos`).

## Pasos

### Abrir «Recursos Humanos»

1. En el menú de aplicaciones, elegir **Recursos Humanos**. Se abre en **Mis días**.
2. La navegación muestra **Mis días** y **Mis solicitudes** a todas las personas. Debajo, cada rol ve sus páginas: **Por decidir** y **Mi equipo** bajo «Jefatura», y **Por registrar**, **Personal** y **Ajustes** bajo «Recursos Humanos». Un contador junto a **Por decidir** y **Por registrar** dice cuántas solicitudes esperan.
3. En **Inicio**, el panel **Mis días** muestra tus saldos y tus próximas ausencias, también un aviso de ausencia con la jefatura ya en conocimiento, y el botón **Pedir días**, que abre **Nueva solicitud**.

### Leer «Mis días»

**Mis días** muestra, por cada tipo de permiso con saldo, el saldo del año («15 de 15») y lo disponible. Debajo están los años de servicio, la fecha en que sube el feriado legal, el régimen y quién decide las solicitudes propias.

:::{figure} ../capturas/recursos-humanos-mis-dias.png
:alt: «Mis días» con los saldos 2026 de feriado legal, días administrativos, capacitación y un permiso local, los años de servicio, el régimen, la jefatura directa y los primeros movimientos.

**Mis días** de una persona con una solicitud de feriado legal en curso.
:::

- **Saldo:** la suma de los movimientos; cambia solo cuando Recursos Humanos registra.
- **Disponible:** el saldo menos las solicitudes en curso.
- **Movimientos:** cada cambio de los días, con su fecha, su cantidad, quién lo hizo, por qué y la versión de la norma que aplicó: la concesión anual, cada uso, cada anulación, cada corrección y cada cierre de año.
- **Descargar cartola:** la «Cartola de días» en PDF ({ref}`recursos-humanos-cartola`).

El feriado legal es de 15, 20 o 25 días hábiles según los años de servicio, y se tiene desde que se cumple más de un año de servicio; antes, **Mis días** dice desde qué fecha. Quien está a honorarios no tiene feriado legal ni días administrativos.

### Pedir días

1. Presionar **Nueva solicitud**.
2. En **Tipo de permiso**, elegir uno: **Feriado legal**, **Días administrativos**, **Capacitación**, **Sin goce de remuneraciones**, **Matrimonio o unión civil**, **Fallecimiento**, **Nacimiento** o un permiso local del establecimiento.
3. Elegir la fecha de inicio y la de término en el calendario o en **Desde** y **Hasta**. El calendario marca los fines de semana y los días feriados, que no son días hábiles.
4. Revisar la cuenta: los días que se cuentan, los que no se cuentan y la tabla **Saldo**, **Disponible**, **Pides** y **Queda** de cada año.
5. Escribir los **Nombres** y **Apellidos**: es la firma escrita de la solicitud, obligatoria y de hasta 200 caracteres cada uno. La solicitud los guarda y el comprobante los imprime.
6. Escribir un comentario, si hace falta: lo ve quien decide.
7. Presionar **Enviar solicitud**. Quien decide recibe una notificación.

:::{figure} ../capturas/recursos-humanos-nueva-solicitud.png
:alt: El diálogo «Nueva solicitud» con feriado legal del 11 al 15 de enero de 2027: 5 días hábiles y la tabla Año, Saldo, Disponible, Pides y Queda.

**Nueva solicitud** con la cuenta de días hábiles de un feriado legal.
:::

Según el tipo de permiso:

- **Días administrativos** y los permisos locales que lo admiten se piden por día completo o por medio día, **Medio día: mañana** o **Medio día: tarde**, que cuenta 0,5.
- **Matrimonio o unión civil**, **Fallecimiento** y **Nacimiento** tienen días fijos: basta el primer día y la aplicación calcula el último. **Fallecimiento** pide además el parentesco con la persona fallecida, del que dependen los días.
- **Sin goce de remuneraciones** se cuenta en días corridos, hasta 90 en el año.
- Un permiso local en horas se pide en un solo día, con sus horas, de 0,5 a 24.
- Una solicitud que cruza el 31 de diciembre descuenta cada día de su año. El saldo del año siguiente es lo que concederá el cierre de año el 1 de enero.

La solicitud no se envía si faltan los nombres o los apellidos, si el tipo de permiso tiene saldo y faltan por fijar los días administrativos, si se cruza con otra solicitud en curso o si pide más de lo disponible en alguno de sus años; el diálogo dice el motivo. Un aviso, sin impedir el envío, señala cuando el feriado legal del año queda sin una parte de al menos 10 días hábiles.

**Pedir acumulación del feriado legal**, al final de la lista de tipos, pide guardar el feriado legal sin usar del año para el siguiente. Se pide una vez al año, se decide y se registra como cualquier solicitud, y no descuenta días. Nunca se guardan más de dos períodos.

Quien está a honorarios no pide días: en **Nueva solicitud** elige **Aviso de ausencia**, escribe sus **Nombres** y **Apellidos** y presiona **Enviar aviso**. Su jefatura toma conocimiento; nadie lo decide y no descuenta de ningún saldo.

### Seguir una solicitud en «Mis solicitudes»

**Mis solicitudes** lista las solicitudes propias, la más nueva primero, con su estado: «Pendiente», «Aprobada», «Rechazada», «Registrada», «Desistida», «Anulada», «Informada» o «En conocimiento». Los botones **Todas**, **En curso**, **Registradas** y **Rechazadas, desistidas o anuladas** filtran la lista. Una solicitud cuyo primer día ya había pasado al pedirla lleva «Ingresada después».

Presionar una solicitud abre su detalle: los días contados, la **Firma escrita**, el folio cuando está registrada, el motivo de un rechazo, la **Normativa aplicada**, con la versión de cada regla con que se contó, y el **Recorrido**, con cada paso, quién lo dio y en qué calidad.

:::{figure} ../capturas/recursos-humanos-mis-solicitudes.png
:alt: «Mis solicitudes» con un feriado legal pendiente y unos días administrativos registrados; el feriado legal está abierto en el panel lateral con sus días contados, lo disponible, el comentario y el aviso del bloque de 10 días.

El detalle de una solicitud en **Mis solicitudes**.
:::

- **Desistir:** mientras nadie ha decidido la solicitud, la cierra sin tocar el saldo, y quien decide recibe un aviso.
- **Pedir anulación:** antes del primer día de una solicitud aprobada o registrada. Quien decide confirma la anulación y Recursos Humanos la registra; recién ahí vuelven los días. Si no la confirma, deja un motivo y la solicitud sigue como estaba.

(recursos-humanos-comprobante)=
### Descargar el comprobante

Al registrar una solicitud, la aplicación genera su comprobante en PDF, para firmarlo y guardarlo en la carpeta de personal.

1. En **Mis solicitudes**, presionar una solicitud registrada: su detalle muestra el folio.
2. Presionar **Comprobante**. Se descarga «Comprobante folio N.pdf», con el folio de la solicitud.

El comprobante lleva, bajo el nombre del establecimiento que fija la administración ({ref}`recursos-humanos-establecimiento`), el título «Comprobante de permiso» y el folio:

- **Nombre**, **Firma escrita** y **Cargo:** el nombre de la cuenta, los nombres y apellidos escritos en la solicitud y el cargo de la persona.
- **Tipo de permiso:** el de la solicitud, o «Acumulación del feriado legal» con su año.
- **Fechas:** el rango, con la mañana o la tarde de un medio día, o «Al cierre de» ese año en una acumulación.
- **Días contados:** los días u horas de la solicitud; si Recursos Humanos ajustó los días, también lo que contó la aplicación.
- **No se cuentan:** los fines de semana y los días feriados del rango, cuando los hay.
- **Saldo después del registro:** el saldo de cada año que toca la solicitud, en los tipos de permiso con saldo.
- **Documento externo:** el número y la fecha, en una solicitud del Director/a.
- **Recorrido:** cada paso, quién lo dio y en qué calidad, con su fecha y hora, la resolución de la delegación en una aprobación por delegación del Director/a y el comentario o el motivo del paso. En el primer paso, «Ingresada por … en nombre de …» e «Ingresada después», cuando corresponden.
- Las líneas para las firmas del **Funcionario/a**, la **Jefatura directa** y el **Director/a**.

El comprobante muestra la solicitud tal como quedó al registrarla. Recursos Humanos encuentra una copia de cada comprobante, «Comprobante folio N.pdf», en la carpeta Unidades/Recursos Humanos, junto a la planilla de respaldo; los grupos con vista general la abren solo para leer.

### Decidir en «Por decidir» (jefaturas y subrogantes)

**Por decidir** reúne las solicitudes pendientes del equipo, la más antigua primero, los avisos de ausencia por tomar en conocimiento y las anulaciones pedidas. Cada tarjeta muestra el tipo de permiso, las fechas, los días, lo disponible antes y después, el comentario y, en **También ausentes esos días**, las demás personas de la misma jefatura directa (sin jefatura, las demás sin jefatura) que están ausentes en esas fechas: solicitudes aprobadas o registradas, avisos de ausencia en conocimiento y las pendientes, marcadas «Pendiente», con la licencia médica como «Ausente». La lista también está en el detalle de la solicitud para quien la decide, y nunca impide decidir.

:::{figure} ../capturas/recursos-humanos-por-decidir.png
:alt: «Por decidir» con una solicitud de feriado legal pendiente: tipo, fechas, días, disponible 15 → 9, comentario, el aviso del bloque de 10 días, un ausente del equipo en esas fechas y los botones Rechazar y Aprobar.

Una solicitud en **Por decidir**, con quien del equipo está ausente en esas fechas.
:::

1. Para aprobar, presionar **Aprobar**. La solicitud pasa a Recursos Humanos, que la registra.
2. Para rechazar, presionar **Rechazar**, escribir el motivo y presionar **Rechazar solicitud**. El rechazo siempre lleva motivo, también el del feriado legal, por una regla del establecimiento; la persona lo lee en su solicitud.
3. En una anulación pedida, presionar **Confirmar anulación**, o **No confirmar** con su motivo.
4. En un aviso de ausencia, presionar **Tomar conocimiento**.

Cada decisión queda en el recorrido con su calidad: «por delegación del Director/a», «como subrogante de» la jefatura, «como Director/a» o «como Director/a (S)». Una solicitud que pide más de lo disponible no se aprueba, y su tarjeta dice «Pide más de lo disponible en» ese año.

Quien no tiene jefatura directa recibe la decisión del Director/a. Mientras Recursos Humanos no registre la delegación, el Director/a decide también las solicitudes de quienes tienen jefatura o subrogante, y el Subdirector/a si el Director/a está ausente; al registrarla, las pendientes pasan de inmediato a quien corresponde. Si la jefatura está ausente sin subrogante, decide el Director/a; si el Director/a está ausente, decide el Subdirector/a, marcado «(S)». Las solicitudes del Director/a se deciden fuera de la aplicación.

### Ver «Mi equipo» (jefaturas y subrogantes)

**Mi equipo** lista a las personas de las que se es jefatura directa, o de la jefatura que se subroga mientras corre el rango, con el saldo y lo disponible del año de feriado legal y días administrativos, sus solicitudes por decidir y sus próximas ausencias. Presionar una fila abre su ficha, solo para leer, con sus movimientos.

:::{figure} ../capturas/recursos-humanos-mi-equipo.png
:alt: «Mi equipo» con tres personas, sus saldos y disponibles de feriado legal y días administrativos, sus solicitudes por decidir y sus próximas ausencias.

**Mi equipo** de una jefatura.
:::

(recursos-humanos-ausencias)=
### Ver «Ausencias del personal» en Calendario (jefaturas y Dirección)

«Recursos Humanos» agrega a **Calendario** el calendario «Ausencias del personal», solo para leer, para quienes ocupan un cargo de jefatura, el Director/a y el Subdirector/a. El resto del personal no lo ve; Recursos Humanos tampoco, salvo que ocupe uno de esos cargos.

1. Abrir **Calendario** ({doc}`/usuario/calendario`). «Ausencias del personal» aparece en la lista de calendarios, junto a los propios.
2. Leer cada ausencia: un evento de día completo, del primer al último día, titulado «Nombre – Ausente», con el nombre de la cuenta de la persona.

- **Lo que dice:** solo el nombre y «Ausente». El evento no dice el tipo de permiso, el motivo ni el comentario, y una licencia médica se ve como cualquier otra ausencia.
- **Cuándo aparece:** cuando Recursos Humanos registra la solicitud, de cualquier tipo de permiso; la licencia médica, desde que se registra. Una solicitud pendiente o aprobada sin registrar todavía no aparece, y una solicitud sale del calendario cuando Recursos Humanos registra su anulación. Los avisos de ausencia y la acumulación del feriado legal no aparecen.
- **Solo lectura:** los eventos no se crean, cambian ni borran en Calendario; las ausencias cambian solo en «Recursos Humanos».
- **Tiempo ocupado:** los eventos no cuentan como tiempo ocupado de quien lee el calendario.

(recursos-humanos-ausente)=
### La respuesta de ausencia de Nextcloud

La aplicación pone la respuesta de ausencia de Nextcloud ({doc}`/usuario/groupware/absence`) en tu ausencia en curso o en la próxima: una solicitud aprobada o registrada, una licencia médica o un aviso de ausencia en conocimiento.

- Dice «Ausente hasta el …», nunca el motivo.
- Si eres jefatura y hay un subrogante nombrado para esas fechas, lo nombra.
- Las ausencias separadas solo por fines de semana o días feriados se leen como una.
- Cambia o se quita cuando la ausencia cambia o se anula. Una respuesta de ausencia que tú pongas no se toca mientras dure.

(recursos-humanos-cartola)=
### Descargar la «Cartola de días»

1. En **Mis días**, o en la ficha de una persona en **Personal** o **Mi equipo**, elegir el **Año de la cartola**, desde el año de ingreso hasta el actual.
2. Presionar **Descargar cartola**.

El PDF lleva el nombre de la persona, el saldo y lo disponible de cada tipo de permiso, los movimientos del año, con quién los hizo y por qué, y la fecha en que se emitió. No tiene líneas de firma ni se archiva. La descarga quien puede leer la ficha.

### Ingresar una solicitud en nombre de otra persona

Recursos Humanos ingresa solicitudes por cualquier persona, y cada jefatura por las personas a su cargo.

1. Presionar **Nueva solicitud**.
2. En **En nombre de**, elegir a la persona.
3. Completar el resto como en una solicitud propia, con los **Nombres** y **Apellidos** de esa persona, y enviarla.

La solicitud es de esa persona, sigue el mismo camino y su recorrido guarda quién la ingresó.

### Registrar en «Por registrar» (Recursos Humanos)

**Por registrar** reúne, la más antigua primero, las solicitudes aprobadas, las del Director/a que esperan su documento externo y las anulaciones confirmadas. Cada tarjeta muestra el saldo antes y después del registro.

:::{figure} ../capturas/recursos-humanos-por-registrar.png
:alt: «Por registrar» con un feriado legal aprobado por la jefatura: fechas, 4 días hábiles, saldo 2026: 15 → 11 y el botón Registrar.

Una solicitud aprobada en **Por registrar**.
:::

1. Presionar **Registrar**. La solicitud recibe su folio, el saldo baja con un movimiento «Uso» por cada año que toca y la persona recibe un aviso.
2. Para el personal de turno, antes de registrar, presionar **Ajustar días**, escribir los días del turno y el motivo, y presionar **Guardar ajuste**. El recorrido guarda el ajuste junto a lo que contó la aplicación.
3. En una solicitud del Director/a, escribir el **N° del documento externo** y la **Fecha del documento** y presionar **Registrar**.
4. En una anulación confirmada, presionar **Registrar anulación**. Si la solicitud ya estaba registrada, un movimiento «Anulación» devuelve sus días.

Un permiso local que no requiere aprobación llega directo a **Por registrar**.

### Corregir las fichas en «Personal» (Recursos Humanos)

**Personal** lista cada persona con su régimen, sus años de servicio, su jefatura directa y el saldo y lo disponible del año. La aplicación crea la ficha de cada cuenta habilitada; a quien ingresó a mitad de año le falta el número de días administrativos y lleva «Falta completar». El campo **Buscar por nombre, cuenta o cargo** filtra la lista. Presionar una fila abre la ficha, con las pestañas **Resumen** y **Movimientos**.

:::{figure} ../capturas/recursos-humanos-personal.png
:alt: «Personal» con la lista del personal y la ficha de una persona abierta: nombre, cargo, régimen, fecha de ingreso, jefatura directa y los botones de la ficha.

La ficha de una persona en **Personal**.
:::

- **Fijar días administrativos:** el número del año para quien ingresó a mitad de año.
- **Cambiar turno:** marca si la persona trabaja en turnos.
- **Asignar jefatura:** cambia la jefatura directa; las solicitudes por decidir pasan de inmediato a quien decide ahora. Sin jefatura, decide el Director/a.
- **Nombrar subrogante:** elige quién decide por una jefatura en un rango de fechas. El subrogante recibe una notificación con las fechas. Al Director/a lo subroga el Subdirector/a, sin nombrarlo.
- **Registrar licencia médica:** las fechas, en días corridos, y los **Nombres** y **Apellidos** de la persona. Queda registrada de inmediato y no descuenta de ningún saldo. Una licencia médica que cae en un feriado legal registrado no lo suspende ni devuelve días, por una regla del establecimiento.
- **Corregir saldo:** suma o resta días u horas de un tipo de permiso en un periodo, con un motivo obligatorio. El saldo no se escribe encima: la corrección es un movimiento nuevo, sin notificar a nadie. La de un año cerrado se escribe en el año en curso como «Corrección de» ese año.
- **Corregir fecha de ingreso**, **Corregir servicio anterior** y **Cambiar régimen:** con el motivo, presionar **Ver recálculo** para ver la diferencia de las concesiones año a año sin escribir nada, y **Confirmar** para escribir cada diferencia como un movimiento con el motivo.

Bajo la lista, **Totales** suma los días de cada tipo de permiso del mes o del año en curso, pedidos, aprobados, registrados y pendientes, según las fechas de cada solicitud. **Jefatura directa** filtra los totales por jefatura.

### Ajustes (Recursos Humanos)

**Ajustes** reúne lo que Recursos Humanos mantiene para todo el establecimiento.

Arriba, **Puesta en marcha** lista lo que todavía impide pedir días: nadie en el grupo Recursos Humanos, nadie en el del Director/a o ninguna delegación registrada, y quién lo corrige. Sin pendientes, la lista no aparece. La ven Recursos Humanos y los administradores de Nextcloud.

- **Normativa:** las versiones de la norma con que la aplicación cuenta los días, con su base legal y desde cuándo rigen, solo para leer. Las de la ley llegan con las actualizaciones de la aplicación. «Regla del establecimiento» marca las que se apartan de la letra de la Ley 19.378: el rechazo del feriado legal con motivo, los días administrativos de quien ingresa a mitad de año, el conteo del personal de turno de lunes a viernes, la licencia médica que no suspende el feriado legal y la subrogancia.
- **Permisos locales:** los permisos propios del establecimiento, como un día de cumpleaños. Para agregar uno, escribir el nombre; elegir si se cuenta en días o en horas, en días hábiles o corridos, y cuántos por año; indicar si se toma por medios días, si lo no usado caduca al cierre del año y si requiere aprobación de la jefatura; y presionar **Agregar permiso local**. El personal del Estatuto APS recibe de inmediato sus días u horas del año. **Cambiar días por año** crea una versión con su fecha de vigencia, hoy o después: lo ya concedido y contado no cambia.
- **Días feriados:** la lista nacional que trae la aplicación, revisada en línea, y los días feriados regionales y locales. Para agregar uno, elegir el día, escribir el nombre, elegir el alcance y presionar **Agregar día feriado**; **Quitar** borra uno agregado por Recursos Humanos. La aplicación recalcula de inmediato las solicitudes que cubren el día: si ya estaban registradas, el día vuelve al saldo con un movimiento «Devolución por nuevo día feriado», o se descuenta de nuevo al quitarlo, y la persona recibe un aviso.
- **Delegación:** el número y la fecha de la resolución del Director/a que permite a las jefaturas decidir en su nombre. Se registra con **Guardar delegación** y aparece en cada aprobación y en el comprobante.

:::{figure} ../capturas/recursos-humanos-ajustes.png
:alt: «Ajustes» con las últimas versiones de la norma, marcadas como regla del establecimiento, y la sección «Permisos locales» con un día de cumpleaños y el formulario para agregar otro.

**Normativa** y **Permisos locales** en **Ajustes**.
:::

### Cargar el registro con la carga inicial (Recursos Humanos)

La carga inicial corrige de una vez, desde Excel, las fichas y los saldos de hoy.

1. En **Ajustes**, en **Carga inicial**, presionar **Descargar planilla**. La planilla trae en la hoja «Personas» una fila por cada ficha, con sus datos de hoy, y una hoja «Instrucciones».
2. Cambiar lo que haya que corregir: fecha de ingreso, servicio anterior, régimen, turno, jefatura y saldos, incluido el feriado legal acumulado del año anterior. Lo que quede igual no cambia nada.
3. Presionar **Subir planilla**. La aplicación muestra cada fila que cambia, con su recálculo, y las rechazadas con su motivo, sin guardar nada.
4. Presionar **Guardar**. La fecha de ingreso, el servicio anterior y el régimen se guardan como correcciones con el motivo «Carga inicial»; el turno y la jefatura, como sus cambios. Un saldo que escribas queda tal cual, con un movimiento «Carga inicial»; el que dejes igual o en blanco resulta de las correcciones.

El régimen se cambia en la planilla solo si la ficha tiene uno; si tiene más, se cambia desde la ficha. La planilla pesa a lo más 5 MB y trae a lo más 2000 filas completadas.

### Revisar la planilla de respaldo (Recursos Humanos)

Después de cada cambio, la aplicación reescribe «Planilla de respaldo.xlsx» en la carpeta Unidades/Recursos Humanos, con las hojas Saldos, Solicitudes, Movimientos y Totales. Sirve para revisar, imprimir y tener los datos cuando la aplicación no está disponible. Abren esa carpeta Recursos Humanos, con todos los permisos; los grupos con vista general, solo para leer; y los cargos de la dirección (Director/a, Subdirector/a Médico o Jefe Técnico y Secretario/a de Dirección), a quienes la instalación de la suite se la da. En la hoja Solicitudes, la licencia médica figura como «Ausente», solo con sus fechas.

La planilla es una copia: los cambios se hacen en la aplicación. Para corregir datos o saldos desde una copia corregida:

1. En **Ajustes**, en **Planilla de respaldo**, presionar **Subir planilla** y elegir la copia.
2. Revisar cada fila que cambia, con su recálculo, y las rechazadas con su motivo. La hoja «Saldos» trae las columnas de la planilla de la carga inicial y cada fila se reconoce por su cuenta.
3. Presionar **Guardar**. Cada cambio se guarda como en la carga inicial. Una fila sin cambios queda fuera.

## Verificación

- Tras enviar una solicitud, **Mis solicitudes** la muestra «Pendiente» y lo disponible de **Mis días** baja; el saldo no cambia.
- Tras aprobarla, sale de **Por decidir** y aparece en **Por registrar**.
- Tras registrarla, la persona recibe un aviso, la solicitud muestra su folio y **Mis días** suma un movimiento «Uso» con el saldo nuevo.
- Tras registrarla, el detalle de la solicitud en **Mis solicitudes** ofrece **Comprobante**, y la carpeta Unidades/Recursos Humanos guarda «Comprobante folio N.pdf».
- Tras registrarla, «Ausencias del personal» muestra en Calendario un evento «Nombre – Ausente» en esas fechas a las jefaturas, al Director/a y al Subdirector/a.
- Tras guardar la carga inicial, **Ajustes** dice cuántas fichas se guardaron y cada ficha guardada muestra sus valores en **Personal**.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| «Tus días aparecerán aquí» | La ficha de la cuenta todavía no está lista | Esperar: la aplicación la crea en menos de una hora |
| «Falta completar» en días administrativos | La persona ingresó a mitad de año y no hay un número por defecto | Recursos Humanos los fija con **Fijar días administrativos** |
| «Recursos Humanos aún no fija tus días administrativos de …» | La fecha de ingreso de la ficha es posterior al 1 de enero; no se piden los tipos de permiso con saldo | Pedir a Recursos Humanos que corrija la fecha de ingreso o fije los días |
| «Escribe los nombres y los apellidos.» | Falta la firma escrita de la solicitud | Completar **Nombres** y **Apellidos** |
| «Ya tienes una solicitud en esas fechas: …» | Otra solicitud en curso cubre alguno de esos días | Desistir de la otra solicitud o elegir otras fechas |
| «…: pides … y tu disponible es …» | La solicitud pide más de lo disponible en ese año | Elegir menos días o esperar a que se registre o se anule otra solicitud |
| «En esas fechas no hay días hábiles: son fines de semana o días feriados.» | El rango solo tiene días que no se cuentan | Elegir otro rango |
| «Pide más de lo disponible en …» | Una corrección o un registro dejó menos disponible que lo pedido | Rechazar la solicitud con su motivo para que la persona pida de nuevo |
| «Esta solicitud ya empezó: desde su primer día, solo Recursos Humanos la corrige.» | Se pidió la anulación desde el primer día de la solicitud | Pedir a Recursos Humanos la corrección |
| «No se pudo descargar el comprobante.» | La descarga del comprobante falló | Presionar **Comprobante** de nuevo, o pedir a Recursos Humanos la copia de la carpeta Unidades/Recursos Humanos |
| «La planilla pesa más de 5 MB.» | El archivo supera el límite de la carga | Quitar de la planilla las imágenes y el contenido agregado, y subirla de nuevo |
