---
tipo: guia
audiencia: usuario
apps: [totem]
resumen: "Sacar un turno en el tótem, llamarlo y atenderlo desde la ventanilla y mostrar los llamados en la pantalla de la sala de espera."
perfil: Personal clínico y administrativo
version: Tótem 0.8.0
---
# Tótem

Tótem ordena los turnos del centro en tres pantallas: el paciente saca su turno en el tótem, tú lo llamas desde la ventanilla y la pantalla de la sala de espera lo muestra y lo anuncia con voz.
Tótem nunca pregunta quién es el paciente: no pide nombre ni RUT, y el turno es solo un código, por ejemplo `FAR-P-004`.

## Requisitos

- Una cuenta de la suite para la ventanilla. El tótem y la pantalla de la sala de espera funcionan sin cuenta.
- Que la aplicación tenga creados las unidades, las ventanillas, los tótems y las pantallas del centro. Si falta alguno, pídelo a la administración del centro.
- Para el tótem: una pantalla táctil con navegador y una impresora de tickets.
- Para la sala de espera: un televisor con parlantes, conectado a un computador o a un mini PC con Google Chrome. El navegador propio de un televisor no acepta las opciones que activan el sonido desde el encendido.

## Pasos

### Abrir la aplicación

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Tótem`. Se abre en {guilabel}`Atender`, que al lado dice cuántos turnos esperan en el centro.

### Preparar el tótem

1. En tu computador, selecciona {guilabel}`Tótems`.
2. En el recuadro del tótem, presiona {guilabel}`Copiar dirección`.
3. Abre esa dirección en el navegador del tótem, sin iniciar sesión.

El tótem está a la vista del público: nunca inicies sesión en ese equipo.

### Sacar un turno

:::{figure} ../capturas/totem-paciente.png
:alt: El tótem con el título «Toca la unidad a la que vienes», los pasos «Elige tu unidad», «Responde» y «Retira tu ticket», y seis tarjetas con su prefijo, cuántos turnos esperan y hasta qué hora atienden. Dos están en gris, con un candado: Toma de Muestras, con «Cerrada. Atiende de 08:00 a 10:30», y Vacunatorio, con «Hoy no quedan turnos. Vuelve mañana».

El inicio del tótem, con unidades de ejemplo. Una está fuera de su horario y otra ya entregó todos sus turnos de hoy.
:::

Estos son los pasos del paciente; sirven también para ayudarlo.

1. Toca la tarjeta de la unidad a la que vienes. Con más de seis unidades, {guilabel}`Siguiente` muestra las demás.
2. Responde {guilabel}`Sí` o {guilabel}`No` a «¿Tienes 60 años o más, una discapacidad o cuidas a una persona con discapacidad?».
3. Retira el ticket impreso.
4. Espera el llamado en la sala de espera.

Arriba, el tótem muestra en qué paso va el paciente: «Elige tu unidad», «Responde» o «Retira tu ticket».
Una unidad fuera de su horario aparece en gris, con un candado y sus horas, y no se puede elegir.
Lo mismo pasa con la que ya entregó todos sus turnos de hoy: dice «Hoy no quedan turnos. Vuelve mañana» hasta el día siguiente.
Con {guilabel}`Sí`, el turno es de atención preferente y lleva una P; con {guilabel}`No`, es de atención general y lleva una G.
Tótem no pregunta ni guarda el motivo.
Para cambiar de unidad antes de responder, toca {guilabel}`‹ Volver`.
El tótem vuelve solo al inicio: 8 segundos después de entregar el turno, o tras 30 segundos sin respuesta. {guilabel}`Terminar` vuelve de inmediato.
Si el paciente se equivocó, saca otro turno: un turno entregado no se edita.

### Elegir tu ventanilla

1. Selecciona {guilabel}`Atender`.
2. En {guilabel}`Elige tu ventanilla`, busca tu unidad y presiona tu ventanilla. Cada una dice «Libre» o qué turno atiende.

Cada unidad muestra también cuántos turnos esperan, la espera más larga y los próximos turnos.

La aplicación la recuerda en ese navegador. Para usar otra, presiona {guilabel}`Cambiar ventanilla`, el botón de color que está arriba.

### Llamar y atender

:::{figure} ../capturas/totem.png
:alt: «Atender» en la «Ventanilla 1» de Farmacia, con el turno FAR-P-004 llamado, los botones «Iniciar atención», «Llamar de nuevo», «Saltar» y «No se presentó», la lista «En espera» con tres turnos, «Saltados» con el turno FAR-P-003 y su botón «Llamar», y «Tus últimos turnos» con otros tres. Arriba, el botón «Cambiar ventanilla».

La ventanilla con un turno llamado, tres en espera y uno saltado.
:::

1. Presiona {guilabel}`Llamar siguiente`. El turno aparece en la pantalla de la sala de espera.
2. Si el paciente no llega, presiona {guilabel}`Llamar de nuevo`.
3. Cuando llegue, presiona {guilabel}`Iniciar atención`.
4. Al terminar, presiona {guilabel}`Finalizar atención`.

La aplicación elige el turno siguiente: primero los preferentes, y uno general después de dos preferentes seguidos de la misma unidad.
Si tu ventanilla también atiende otras unidades, llama al que más espera entre los siguientes de cada una.
Antes de llamar, bajo «Siguiente» lees qué turno sigue, cuánto ha esperado y por qué le toca.

En la misma página ves:

- arriba, cuántos turnos esperan, la espera más larga, cuántos atendió hoy la ventanilla y cuántos no se presentaron;
- en «En espera», todos los turnos de tus unidades, con los minutos que lleva cada uno;
- en «Saltados», los turnos de tus unidades que alguien saltó hoy;
- en «Tus últimos turnos», los tres últimos de la ventanilla.

### Saltar un turno y llamarlo después

Si llamas y nadie llega, salta el turno: queda guardado y mientras tanto atiendes a otro paciente.

1. Con el turno llamado, presiona {guilabel}`Saltar`. El turno pasa a «Saltados» y tu ventanilla queda libre.
2. Presiona {guilabel}`Llamar siguiente`.
3. Cuando el paciente vuelva y tu ventanilla esté libre, presiona {guilabel}`Llamar` junto a su turno, en «Saltados». La pantalla lo anuncia como cualquier llamado.

También puedes saltar el turno que sigue sin llamarlo: con la ventanilla libre, presiona {guilabel}`Saltar`.
«Saltados» dice hace cuántos minutos se saltó cada turno, y lo ven todas las ventanillas que atienden esa unidad.
Los turnos quedan ahí hasta el fin del día.

En {guilabel}`Estadísticas`, un turno saltado cuenta según cómo termina el día:

- si alguien lo volvió a llamar y lo atendió, como atendido;
- si sigue en «Saltados» y se había llamado, como «No se presentó»;
- si sigue en «Saltados» y nunca se llamó, como «Sin atender».

### Marcar a quien no llegó

Usa {guilabel}`No se presentó` en vez de {guilabel}`Saltar` solo si el paciente ya no vendrá: el turno se cierra y no se puede volver a llamar.

1. Con el turno llamado, presiona {guilabel}`No se presentó`.
2. Presiona {guilabel}`Llamar siguiente`.

Después de {guilabel}`Iniciar atención`, este botón, {guilabel}`Saltar` y {guilabel}`Llamar de nuevo` quedan desactivados.

### Preparar la pantalla de la sala de espera

:::{figure} ../capturas/totem-sala.png
:alt: La pantalla de sala con el nombre del centro, la fecha y la hora arriba; el turno FAR-P-004 de Farmacia en grande, la etiqueta «Preferente» y la flecha hacia «Ventanilla 1»; a la derecha, «Enseguida» con el turno SOM-G-002, que espera, y debajo «Últimos llamados» con cinco turnos, cada uno con su ventanilla y la unidad de esa ventanilla.

La pantalla de la sala de espera: en grande, el turno que se anuncia; al lado, el llamado que espera y los anteriores.
:::

1. En tu computador, selecciona {guilabel}`Pantallas`.
2. En el recuadro de la pantalla, presiona {guilabel}`Editar`.
3. En {guilabel}`Sonido desde el encendido`, presiona {guilabel}`Copiar`. Es el comando que abre la pantalla en Chrome.
4. En el equipo del televisor, cierra todas las ventanas de Chrome y crea un acceso directo con ese comando: sigue {ref}`los pasos del acceso directo <totem-sonido>`. Ábrelo, sin iniciar sesión: la pantalla ocupa todo y suena sin tocarla.
5. Llama un turno desde una ventanilla y comprueba que se oye.

Para que se abra sola cada vez que se enciende el equipo, deja ese acceso directo en su inicio automático.
Abierta de otra forma, la pantalla puede quedar en silencio hasta que alguien la toca una vez, cada vez que se enciende.

Los llamados aparecen de a uno: el turno que ves en grande es el que se anuncia, y se queda ahí al menos seis segundos.
Si otras ventanillas llaman mientras tanto, sus turnos esperan en «Enseguida», que muestra hasta tres con su ventanilla.
Cada llamado suena con un timbre y, si la pantalla tiene voz, se dice dos veces, por ejemplo: «Farmacia, preferente 4. Dirígete a ventanilla 1.». Si otro llamado espera, se dice una sola vez.
Si la ventanilla es de otra unidad, la pantalla y la voz también dicen de cuál: «Dirígete a ventanilla 2 de Farmacia.».
A la vez, un marco parpadea alrededor del turno, para quien no oye.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| {guilabel}`Elige tu ventanilla` no ofrece la tuya | Búscala en las demás unidades: puede pertenecer a otra. Si no está, pide a la administración del centro que la cree. |
| «No hay turnos en espera» | Nada que corregir: el botón se activa cuando alguien saca un turno para tus unidades. |
| «No hay un turno llamado para iniciar.» | Alguien ya cambió ese turno en la misma ventanilla. Espera unos segundos: la pantalla se pone al día sola. |
| «Otra ventanilla tomó ese turno. Inténtalo de nuevo.» | Presiona otra vez {guilabel}`Llamar siguiente`. |
| «Otra ventanilla ya llamó ese turno.» | Alguien lo llamó antes desde «Saltados». Sigue con el turno siguiente. |
| «Sin conexión con el servidor. Reintentando…» en {guilabel}`Atender`, o «Sin conexión» arriba en la sala | Revisa la red del equipo. La pantalla se recupera sola y la sala conserva los últimos llamados; mientras tanto, llama a los pacientes de viva voz. |
| «Sin conexión» y «Acércate a SOME.» en el tótem | Revisa la red del tótem. Mientras tanto, atiende a los pacientes en SOME. |
| «Este tótem no existe» y «Acércate a SOME.» en el tótem | La dirección está mal escrita o el tótem se eliminó. Copia la dirección otra vez en {guilabel}`Tótems`. |
| «No se pudo imprimir» en el tótem | El turno vale igual: anota el turno que muestra la pantalla. Revisa el papel y que la impresora esté encendida. |
| «Cerrada. Atiende de … a …» en el tótem | La unidad está fuera de su horario. El turno se saca dentro de esas horas. |
| «Hoy no quedan turnos. Vuelve mañana» o «… ya entregó todos los turnos de hoy.» en el tótem | La unidad llegó a su cupo diario. Orienta al paciente en SOME. |
| «Esta unidad no está disponible.» | La unidad se desactivó hace poco. El paciente elige otra, o pregunta en SOME. |
| La sala no suena | Abre la pantalla con el comando de {guilabel}`Sonido desde el encendido` y revisa el volumen del equipo. En {guilabel}`Pantallas`, comprueba que «Aviso» no diga «Volumen 0 %». |
| «Esta pantalla no existe. Revisa la dirección en Tótem, Pantallas.» | La dirección está mal escrita o la pantalla se eliminó. Copia la dirección otra vez en {guilabel}`Pantallas`. |
| Un turno de ayer no aparece en la lista | Los turnos valen solo el día en que se sacan. El paciente saca uno nuevo. |
