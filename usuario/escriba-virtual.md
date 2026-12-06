---
tipo: guia
audiencia: usuario
apps: [ia]
resumen: "Grabar una reunión con «Escriba Virtual», seguir su transcripción en vivo, recibir el acta en el destino y corregirla en Euro-Office."
---
# «Escriba Virtual»

## Objetivo

«Escriba Virtual» es la sección de «IA» con la que una persona actúa como Secretario de actas: graba la reunión en la sala, desde un computador o un teléfono, y recibe su acta sin escribirla a mano.

- **Grabar:** escribir el encabezado de la reunión (título, lugar, quién preside, Asistentes, quiénes se excusan y la Tabla si la hay), avisar a los presentes y presionar **Comenzar grabación**. El texto aparece por partes, unos segundos después de cada pausa, escrito por el modelo de voz del servidor.
- **El acta:** al terminar la reunión, el modelo redacta el acta en el formato clásico y la guarda como ODT en la carpeta «Actas» del destino elegido. Se corrige en Euro-Office, varias personas a la vez, y lo corregido lo arrastran las actas siguientes.
- **El día de gracia:** la grabación y la transcripción se borran al finalizar el acta o, a más tardar, un día después de escrita. Queda solo el archivo.

### Privacidad

- El modelo de voz y el modelo funcionan en el servidor del establecimiento, y «IA» les pide todo a través de la inteligencia artificial de la plataforma: nada de lo dicho en la reunión sale del servidor.
- La lista de reuniones, las transcripciones y las grabaciones las ve solo su Secretario de actas. El acta queda con los permisos de su carpeta.
- La transcripción no dice quién habló: los responsables de cada Acuerdo salen de lo que se dijo.
- Las grabaciones no entran en las copias de seguridad del servidor.
- La grabación y la transcripción se borran al finalizar el acta, o un día después de escrita si nadie la finaliza; el archivo del acta queda.
- Lo que el Secretario de actas escribe en el encabezado se copia al acta tal cual, sin pasar por el modelo. El acta termina con la línea «Borrador redactado con IA a partir de la grabación; revisado por …».

## Requisitos

- Una cuenta en la plataforma, con «IA» instalada. «IA» es una aplicación opcional de la suite, desactivada por omisión; la administración del establecimiento decide instalarla (vea {doc}`/administracion/ia/escriba-virtual`).
- Que «Escriba Virtual» esté encendido para quien administra «IA» y, si se limitó a grupos, pertenecer a uno de ellos. Si no aparece en la navegación de «IA», pedírselo.
- Un micrófono. En un teléfono, la pantalla debe quedar desbloqueada mientras graba: «Escriba Virtual» la mantiene encendida.
- Una carpeta donde se puedan crear archivos, como destino de las actas (vea [Elegir los destinos](#elegir-los-destinos)). La carpeta Recursos Humanos (Unidades/Recursos Humanos) no se puede elegir.
- Reuniones en español: es el único idioma que «Escriba Virtual» transcribe.

## Pasos

### Abrir «Escriba Virtual»

1. Abrir **IA** en la barra superior.
2. Elegir **Escriba Virtual** en la navegación de la izquierda, después de **Revisiones**; debajo queda **Destinos**.

La página reúne el botón **Nueva acta** y las reuniones propias por estado: «Ahora», «En curso», «Listas para revisar» y «Finalizadas». Solo cada persona ve su lista.

:::{figure} ../capturas/ia-escriba-inicio.png
:alt: La página de «Escriba Virtual» con el botón «Nueva acta», «Reunión de sector» bajo «Ahora» con «Grabando», y «Consejo técnico» bajo «Listas para revisar» con «Acta lista».

Las reuniones propias por estado, con una grabándose.
:::

### Preparar una acta nueva

1. Presionar **Nueva acta** y completar el encabezado:
   - **Título o tipo de reunión**, como «Consejo técnico»: el acta se titula «ACTA DE REUNIÓN — CONSEJO TÉCNICO».
   - **Lugar**, **Preside** y los **Asistentes**, cada persona en una línea como «Nombre — Cargo», aunque no tenga cuenta en la plataforma; bajo **Se excusan**, quienes avisaron que no vendrían, con su motivo.
   - La **Tabla (opcional)**, un tema por línea. Si se deja vacía, la IA arma la Tabla con los temas que se trataron.
2. Elegir el **Destino**. El predeterminado ya viene elegido; el acta queda en la carpeta «Actas» de ese destino, o en el destino mismo si ya se llama «Actas».
3. Si el equipo tiene más de un micrófono, elegir el que mejor oiga la sala.
4. Marcar «Informé a los asistentes que la reunión será grabada.». Sin esa confirmación no se puede grabar: la grabación nunca es secreta.
5. Presionar **Comenzar grabación**.

La fecha y la hora de inicio y de término las toma «Escriba Virtual» solo: nadie las escribe, y el horario del acta es exacto.

:::{figure} ../capturas/ia-escriba-nueva.png
:alt: «Nueva acta» con el encabezado completo: el título «Consejo técnico», el Lugar, quien Preside, los Asistentes, quienes Se excusan, la Tabla, el Destino «Actas del equipo (predeterminado)», el aviso marcado y «Listo para grabar.».

«Nueva acta» completa, lista para grabar.
:::

### Arrastrar el acta anterior

Si ya hay un acta de la misma reunión, elegirla en **Acta anterior**:

- Copia su encabezado (título, lugar, quién preside y Asistentes) y su destino, para corregirlos a mano.
- Ofrece sus pendientes y acuerdos, leídos del archivo tal como la gente lo corrigió en Euro-Office, cada uno con el botón **Agregar a la Tabla**.
- Si el archivo ya no tiene el título «PENDIENTES» o «ACUERDOS Y COMPROMISOS», un aviso lo dice, y no se ofrece nada de esa parte.

Así ningún tema que quedó pendiente se olvida, y las correcciones hechas al acta anterior se arrastran a la siguiente.

### Grabar la reunión

Mientras corre la reunión, la página muestra el tiempo grabado y el nivel de sonido que oye el micrófono, y la transcripción en vivo: cada parte aparece con su hora, unos segundos después de cada pausa, y la última se ve como «procesando…» hasta que llega su texto.

:::{figure} ../capturas/ia-escriba-grabando.png
:alt: Una grabación en curso: el tiempo grabado, el nivel de sonido, «Pausar» y «Terminar reunión», y la «Transcripción en vivo» con sus partes y su hora.

La grabación de una reunión con su transcripción en vivo.
:::

- **Pausar** corta la grabación; **Reanudar** la sigue. «Lo que se diga mientras está en pausa no se graba ni queda en el acta», y el tiempo en pausa no cuenta para el horario.
- Si el texto se atrasa, el aviso «El texto va atrasado» dice cuántas partes faltan: la grabación está completa y el texto se pone al día solo.
- Si se corta la conexión, el aviso «Sin conexión: guardando en este equipo» dice que las partes esperan en el equipo y se envían solas al volver. No cerrar la pestaña.
- En cualquier parte de «IA», la barra superior muestra «Grabando» con el tiempo y vuelve a la grabación; en pausa, «En pausa».
- **Terminar reunión** pide confirmación y transcribe las últimas partes.

Una grabación dura a lo más 3 horas de tiempo grabado, sin contar las pausas: al llegar, la reunión termina sola y se escribe su acta. Y se graba una reunión a la vez: mientras una corre, **Nueva acta** no deja comenzar otra, ni en ese equipo ni en otro.

### Reuniones interrumpidas

Si la pestaña se cierra, el navegador se cae o se acaba la batería, la reunión queda «Interrumpida»: lo que alcanzó a enviarse está guardado, y la lista dice cuándo se terminará sola si nadie la retoma.

- **Continuar grabación** sigue grabando en la misma reunión y el mismo acta.
- **Terminar y escribir el acta** escribe el acta con lo que alcanzó a grabarse.
- A la mañana siguiente llega la notificación «Tu reunión quedó interrumpida:», para que no se olvide.

Si nadie la retoma en 7 días, la reunión termina sola y se escribe su acta. Quien administra «IA» también puede terminarla o borrar su grabación (vea {doc}`/administracion/ia/escriba-virtual`).

### Esperar el acta

Al terminar la reunión, la página muestra el avance en tres pasos: «Transcribiendo», «Redactando el acta» y «Guardada en», seguido de la carpeta del acta. Cuando el archivo queda guardado, llega la notificación «El acta está lista:», con el nombre de la reunión y el enlace al archivo.

El acta se escribe en cuanto la última parte tiene su texto, sin esperar al fuera de horario, y la reunión pasa a «Listas para revisar».

### Leer y corregir el acta

El acta llega en el formato clásico: el membrete con el nombre y el logo del establecimiento, «ACTA DE REUNIÓN — <TÍTULO>», la Fecha, el Horario, el Lugar, quién Preside y el Secretario/a de actas; luego ASISTENTES como tabla de Nombre y Cargo, Se excusan, la TABLA, el DESARROLLO por tema, los ACUERDOS Y COMPROMISOS con su responsable y su plazo cuando se dijeron, los PENDIENTES para la próxima reunión, las OBSERVACIONES Y ALERTAS, la PRÓXIMA REUNIÓN y la línea de cierre «Borrador redactado con IA a partir de la grabación; revisado por …». Sin número ni firmas.

1. Presionar **Abrir en Euro-Office** en el acta lista, o abrir el archivo desde su carpeta.
2. Corregirlo como cualquier documento, varias personas a la vez.

El archivo se llama «Acta <Título> <AAAA-MM-DD>.odt»; si ese nombre ya está tomado, se agrega « (2)», « (3)»…, y nunca se sobrescribe uno existente. Lo corregido en el archivo es lo que la siguiente acta arrastra como acta anterior.

### Escuchar, rehacer y finalizar

Mientras el acta está lista, su panel muestra cuándo se borra la grabación («La grabación se borra en N horas», o «en las próximas horas» si su día ya venció) y tres caminos:

- **Transcripción**: cada parte con su hora, para tocarla y escucharla desde la grabación. «La transcripción no dice quién habló.»
- **Rehacer acta**: la IA escribe otra vez el acta desde la transcripción, en un archivo nuevo junto al actual. El archivo actual y sus correcciones no se tocan.
- **Finalizar**: borra la grabación y la transcripción, con confirmación. El archivo del acta queda y se puede seguir corrigiendo; no se puede deshacer.

:::{figure} ../capturas/ia-escriba-acta.png
:alt: El panel de un acta lista con la pestaña «Transcripción»: cada parte con su hora y su botón para escucharla, y el aviso «Toca una parte para escucharla. La transcripción no dice quién habló.».

El panel de un acta lista, en su pestaña «Transcripción».
:::

Un día después de escrita, si nadie finaliza, la grabación y la transcripción se borran solas y la reunión pasa a «Finalizadas»: del acta queda solo el archivo.

(elegir-los-destinos)=
### Elegir los destinos

**Destinos** guarda las carpetas donde cada persona guarda sus actas; la predeterminada aparece elegida en cada acta nueva, y se puede cambiar al comenzar.

:::{figure} ../capturas/ia-escriba-destinos.png
:alt: «Destinos» con dos destinos: «Actas del equipo», marcado «Predeterminado», y «Programa cardiovascular», cada uno con su menú ⋯.

«Destinos», con el destino predeterminado marcado.
:::

1. Presionar **Agregar destino** y elegir una carpeta donde se puedan crear archivos, con el selector de carpetas.
2. En el menú ⋯ de un destino, **Usar como predeterminado** o **Quitar de mis destinos**.

Cada acta queda en la carpeta «Actas» del destino, que se crea con la primera acta; si el destino ya se llama «Actas», queda en él. Quitar un destino no mueve ni borra las actas que ya tiene.

Cada acta queda con los permisos de su carpeta: quien puede abrir la carpeta puede leer y corregir el acta. La carpeta Recursos Humanos (Unidades/Recursos Humanos) no se puede elegir como destino, y «IA» nunca la lee.

## Verificación

- Tras **Comenzar grabación**, la reunión aparece bajo «Ahora», el tiempo y el nivel de sonido se mueven, y las primeras partes de texto llegan unos segundos después de cada pausa.
- Tras **Terminar reunión**, la página muestra los pasos «Transcribiendo», «Redactando el acta» y «Guardada en …», y al terminar llega la notificación «El acta está lista:».
- El acta está en la carpeta «Actas» del destino, con su nombre «Acta <Título> <AAAA-MM-DD>.odt», y se abre con **Abrir en Euro-Office**.
- Tras **Finalizar**, la reunión pasa a «Finalizadas» y su transcripción ya no se abre; el archivo del acta sigue en su carpeta.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| «Falta el título.» | El encabezado no tiene título | Escribir el título |
| «Falta elegir el destino.» | No hay destino elegido | Elegir uno, o agregarlo en **Destinos** |
| «Falta confirmar que informaste la grabación.» | Falta marcar el aviso a los asistentes | Marcar «Informé a los asistentes que la reunión será grabada.» |
| «Ya estás grabando «…». Termínala antes de comenzar otra.» | La persona ya graba una reunión, en ese equipo o en otro | Terminar esa reunión; el aviso enlaza a la grabación en curso |
| «No se pudo usar el micrófono. Permite que esta página lo use y vuelve a intentarlo.» | El navegador no dio permiso para el micrófono | Dar el permiso en el navegador y volver a intentar |
| «No hay espacio para grabar: quedan menos de 1 GB libres en el disco de las grabaciones. Pide a quien administra «IA» que libere espacio.» | El disco de las grabaciones está casi lleno | Avisar a quien administra «IA» |
| ««IA» no lee la carpeta Recursos Humanos ni nada de lo que contiene.» | El destino, o el acta anterior, está en Unidades/Recursos Humanos | Elegir otra carpeta |
| «El texto va atrasado» | El servidor está ocupado y la transcripción va detrás | Nada: la grabación está completa y el texto se pone al día solo |
| «No se pudo transcribir esta parte.» | Una parte no volvió como texto | Escuchar esa parte en la transcripción y agregar lo dicho al acta en Euro-Office |
| La notificación «No se pudo guardar el acta: …» | El acta no pudo guardarse en el destino, por ejemplo porque se perdió el permiso de escribir | Recuperar el acceso a la carpeta y avisar a quien administra «IA», que puede reintentar el trabajo |
| «Escriba Virtual» no aparece en la navegación de «IA» | La sección está apagada, limitada a grupos, o el modelo de voz del servidor no responde | Pedir a quien administra «IA» que lo revise |
