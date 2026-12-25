---
tipo: explicacion
esqueleto: plataforma
audiencia: usuario
apps: [gestion-aio]
resumen: "Transcripción en directo de las llamadas de Talk y su traducción en directo: qué se necesita, quién fija el idioma y cómo se activa."
---
# Transcripción y traducción

## Resumen

Esta página explica a las personas usuarias de Talk qué es la transcripción en directo de las llamadas, qué requiere y cómo se activa, y cómo recibirla traducida a otro idioma.

## En APS Conecta Gestión

La suite no instala la aplicación que transcribe las llamadas en directo (consulta {ref}`Qué cambia en APS Conecta <que-cambia-aplicaciones>`).

## Manual de la plataforma base

````{upstream} user_manual/talk/call_transcription.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
### Transcripción en directo de llamadas

La transcripción en directo de llamadas transcribe la voz en tiempo real durante una llamada. La configura la administración del sistema (se requieren el backend de alto rendimiento y la [aplicación Live Transcription](https://apps.nextcloud.com/apps/live_transcription)). Los moderadores deben establecer el idioma de la transcripción en los ajustes de la conversación. Después, todos los participantes pueden activar o desactivar la transcripción para sí mismos en la barra inferior de la llamada. Cuando está activada, la transcripción aparece en la parte inferior de la pantalla y se actualiza en tiempo real.

### Traducción en directo

Con la aplicación proveedora {title-reference}`live_transcription` activada, también se puede usar la traducción en directo. En lugar de recibir la transcripción en el idioma original, se recibe traducida al idioma que se elija.
````
