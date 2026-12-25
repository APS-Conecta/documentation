---
tipo: guia
audiencia: usuario
apps: [totem]
resumen: "Sacar un turno en el tótem, llamarlo y atenderlo desde la ventanilla y mostrar los llamados en la pantalla de la sala de espera."
perfil: Personal clínico y administrativo
version: Tótem 0.5.2
---
# Tótem

Tótem ordena los turnos del centro en tres pantallas: el paciente saca su turno en el tótem, tú lo llamas desde la ventanilla y la pantalla de la sala de espera lo muestra y lo anuncia con voz.
Tótem nunca pregunta quién es el paciente: no pide nombre ni RUT, y el turno es solo un código, por ejemplo `FAR-P-004`.

## Requisitos

- Una cuenta de la suite para la ventanilla. El tótem y la pantalla de la sala de espera funcionan sin cuenta.
- Que la aplicación tenga creados las unidades, las ventanillas, los tótems y las pantallas del centro. Si falta alguno, pídelo a la administración del centro.
- Para el tótem: una pantalla táctil con navegador y una impresora de tickets.
- Para la sala de espera: una pantalla con navegador y parlantes.

## Pasos

### Abrir la aplicación

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Totem`. Se abre en {guilabel}`Ventanilla`.

### Preparar el tótem

1. En tu computador, selecciona {guilabel}`Tótems`.
2. Presiona el nombre del tótem.
3. Presiona {guilabel}`Copiar dirección`.
4. Abre esa dirección en el navegador del tótem, sin iniciar sesión.

El tótem está a la vista del público: nunca inicies sesión en ese equipo.

### Sacar un turno

:::{figure} ../capturas/totem-paciente.png
:alt: El tótem con el título «Selecciona la unidad a la que acudes.» y un botón de color para Farmacia, SOME, Toma de Muestras y Vacunatorio, cada uno con sus letras.

La pantalla del paciente, con unidades de ejemplo.
:::

Estos son los pasos del paciente; sirven también para ayudarlo.

1. Toca la unidad a la que acudes. Con más de siete unidades, {guilabel}`Siguiente` muestra las demás.
2. Responde {guilabel}`Sí` o {guilabel}`No` a «¿Tienes 60 años o más, una discapacidad o cuidas a una persona con discapacidad?».
3. Retira el ticket impreso.
4. Espera el llamado en la sala de espera.

Con {guilabel}`Sí`, el turno es de atención preferente y lleva una P; con {guilabel}`No`, es de atención general y lleva una G.
Tótem no pregunta ni guarda el motivo.
Para cambiar de unidad antes de responder, toca {guilabel}`‹ Volver`.
El tótem vuelve solo al inicio: 8 segundos después de entregar el turno, o tras 30 segundos sin respuesta.
Si el paciente se equivocó, saca otro turno: un turno entregado no se edita.

### Elegir tu ventanilla

1. Selecciona {guilabel}`Ventanilla`.
2. En {guilabel}`Elige tu ventanilla`, elige la tuya.

La aplicación la recuerda en ese navegador. Para usar otra, presiona {guilabel}`Cambiar ventanilla`.

### Llamar y atender

:::{figure} ../capturas/totem.png
:alt: «Ventanilla 1» con el turno FAR-P-004 llamado, los botones «Iniciar atención», «Llamar de nuevo» y «No se presentó», y la lista «En espera» con tres turnos.

La ventanilla con un turno llamado y tres en espera.
:::

1. Presiona {guilabel}`Llamar siguiente`. El turno aparece en la pantalla de la sala de espera.
2. Si el paciente no llega, presiona {guilabel}`Llamar de nuevo`.
3. Cuando llegue, presiona {guilabel}`Iniciar atención`.
4. Al terminar, presiona {guilabel}`Finalizar atención`.

La aplicación elige el turno siguiente: primero los preferentes, y uno general después de dos preferentes seguidos de la misma unidad.
Si tu ventanilla atiende varias unidades, llama al que más espera entre los siguientes de cada una.
Bajo «Sin turno en atención.» lees cuál sigue y por qué.
{guilabel}`En espera` abre la lista de turnos, con los minutos que lleva cada uno.

### Marcar a quien no llegó

1. Con el turno llamado, presiona {guilabel}`No se presentó`. El turno se cierra.
2. Presiona {guilabel}`Llamar siguiente`.

Después de {guilabel}`Iniciar atención`, este botón y {guilabel}`Llamar de nuevo` quedan desactivados.

### Preparar la pantalla de la sala de espera

:::{figure} ../capturas/totem-sala.png
:alt: La pantalla de sala con el turno FAR-P-004 de Farmacia, la flecha hacia «VENTANILLA 1», la etiqueta «Atención preferente» y la lista «Últimos llamados».

La pantalla de la sala de espera: el último llamado, en grande, y los anteriores.
:::

1. En tu computador, selecciona {guilabel}`Pantallas`.
2. Presiona el nombre de la pantalla.
3. Presiona {guilabel}`Copiar dirección`.
4. Abre esa dirección en el navegador de la sala, sin iniciar sesión.
5. En la sala, presiona {guilabel}`Toca aquí para activar el sonido`, si aparece.
6. Llama un turno desde una ventanilla y comprueba que se oye.

Cada llamado suena con un timbre y, si la pantalla tiene voz, se dice dos veces, por ejemplo: «Farmacia, preferente 4. Dirígete a ventanilla 1.».
A la vez, un marco parpadea alrededor del turno, para quien no oye.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| {guilabel}`Elige tu ventanilla` no ofrece la tuya | Pide a la administración del centro que la cree. |
| «No hay turnos en espera» | Nada que corregir: el botón se activa cuando alguien saca un turno para tus unidades. |
| «No hay un turno llamado para iniciar.» | Alguien ya cambió ese turno en la misma ventanilla. Espera unos segundos: la pantalla se pone al día sola. |
| «Otra ventanilla tomó ese turno. Inténtalo de nuevo.» | Presiona otra vez {guilabel}`Llamar siguiente`. |
| «Sin conexión con el servidor. Reintentando…» en la ventanilla o en la sala | Revisa la red del equipo. La pantalla se recupera sola; mientras tanto, llama a los pacientes de viva voz. |
| «Sin conexión» y «Acércate a SOME.» en el tótem | Revisa la red del tótem. Mientras tanto, atiende a los pacientes en SOME. |
| «No se pudo imprimir» en el tótem | El turno vale igual: anota el turno que muestra la pantalla. Revisa el papel y que la impresora esté encendida. |
| «… atiende de … a ….» en el tótem | La unidad está fuera de su horario. El turno se saca dentro de esas horas. |
| «… ya entregó todos los turnos de hoy.» | La unidad llegó a su cupo diario. Orienta al paciente en SOME. |
| «Esta unidad no está disponible.» | La unidad se desactivó hace poco. El paciente elige otra, o pregunta en SOME. |
| La sala no suena | Presiona {guilabel}`Toca aquí para activar el sonido` y revisa el volumen del equipo. Si al pie dice «Sonido apagado», pide a la administración del centro que suba el volumen de esa pantalla. |
| Un turno de ayer no aparece en la lista | Los turnos valen solo el día en que se sacan. El paciente saca uno nuevo. |
