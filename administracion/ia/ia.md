---
tipo: guia
audiencia: administracion
apps: [ia]
resumen: "Decidir quién usa «IA» y qué carpetas no lee, elegir el modelo, ver si funciona y saber qué guarda y por cuánto tiempo."
perfil: Administradores de la suite en el establecimiento
version: «IA» 0.5.0
---
# «IA»

«IA» busca y revisa los documentos del centro, escribe boletines y prepara las actas de las reuniones. Lo que ve quien la usa está en {doc}`/usuario/ia` y {doc}`/usuario/buscar-en-documentos`.

Esta guía es para quien la configura: las jefaturas y quienes administran la suite. No todos pueden cambiar todo:

| Qué | Quién lo cambia |
|---|---|
| Quiénes usan «IA» | Director/a, Subdirector/a y quienes administran la suite |
| Carpetas protegidas | La jefatura de cada equipo, las del suyo. Director/a y Subdirector/a, cualquiera |
| Grupos editores, fuera de horario, quién usa {guilabel}`Buscar en documentos` y «Escriba Virtual» | Las jefaturas y quienes administran la suite |
| Modelo | Solo quienes administran la suite |

## Requisitos

- «IA» instalada. Es opcional y se marca en el {ref}`asistente de instalación <instalar-gestion-aio-ia-local>`.
- Un servidor con 12 GiB de memoria y un procesador x86_64 con AVX2. El modelo de voz, para las reuniones, necesita 14 GiB. Una {ref}`tarjeta gráfica <instalar-gestion-aio-tarjeta-grafica>` es opcional.

## Pasos

### Abrir la configuración

1. En «IA», presiona {guilabel}`Configuración`, al pie del menú.
2. Elige una pestaña: {guilabel}`General`, {guilabel}`Buscar en documentos`, {guilabel}`Escriba Virtual` o {guilabel}`Estado`.

Cada cambio se guarda solo. {guilabel}`Escriba Virtual` tiene {doc}`su propia guía <escriba-virtual>`.

(ia-quienes-usan)=
### Elegir quiénes usan «IA»

:::{figure} ../../capturas/ia-administracion.png
:alt: La pestaña «General» de «Configuración», con «Quiénes usan «IA»», «Quién administra «IA»», «Grupos editores», «Fuera de horario» y «Modelo».

{guilabel}`General`, vista por quien administra la suite.
:::

Al instalar la suite usan «IA» las jefaturas, Secretario/a de Dirección y quienes administran la suite. El resto del personal no la ve en su menú.

1. En {guilabel}`General`, ve a {guilabel}`Quiénes usan «IA»`.
2. Para agregar un grupo, elígelo en {guilabel}`Abrir a otro grupo`. Puede ser un cargo completo.
3. Para quitar uno, presiona la cruz junto a su nombre. {guilabel}`Deshacer` lo devuelve.

Los grupos sin cruz no se pueden quitar: quienes administran la suite, y aquel sin el que Director/a o Subdirector/a se quedaría sin «IA».
Quitar un grupo no borra nada de lo que sus miembros hicieron. Si vuelve, lo encuentran.

«IA» lee los documentos de todo el centro, también los archivos personales y los de quienes no la usan, pero a cada persona le muestra solo lo que puede abrir.

(ia-carpetas)=
### Proteger una carpeta

:::{figure} ../../capturas/ia-carpetas.png
:alt: «Carpetas», con la lista ««IA» las usa», cada carpeta con quién responde por ella y su botón «Proteger», y la lista «Protegidas», con Dirección, Subdirección y Recursos Humanos.

{guilabel}`Carpetas`, vista por la dirección.
:::

«IA» no lee por su cuenta una carpeta protegida, para nadie, ni siquiera para quien puede abrirla. Al instalar la suite están protegidas las de Dirección y Subdirección.
Recursos Humanos está siempre protegida, y nadie puede cambiarlo.

1. En {guilabel}`Buscar en documentos`, ve a {guilabel}`Carpetas`.
2. Busca la carpeta y presiona {guilabel}`Proteger`.
3. Para que «IA» vuelva a leerla, presiona {guilabel}`Permitir`.

{guilabel}`Deshacer` revierte el cambio. Ves solo las carpetas que puedes abrir, y el botón solo en las que puedes cambiar.

| Una carpeta protegida | |
|---|---|
| No aparece en | Las respuestas, las cuentas, {guilabel}`Documentos`, el Excel, los boletines ni las revisiones automáticas |
| Sigue permitiendo | Pedir a mano la revisión de un documento y guardar ahí el acta de una reunión |
| No cambia | Quién puede abrir la carpeta ni sus archivos |

Se protegen carpetas de equipo completas. Una subcarpeta sola o los archivos personales no se pueden proteger.
Lo que «IA» ya había escrito con esos documentos se oculta. Si permites la carpeta, vuelve a verse.
En Recursos Humanos, «IA» tampoco revisa un documento a mano.

### Decidir quién pregunta

1. En {guilabel}`Buscar en documentos`, ve a {guilabel}`Quién la usa`.
2. Apaga {guilabel}`Activada` para quitar la búsqueda del menú, o elige {guilabel}`Algunos grupos` para limitarla.

Apagada, nadie puede preguntar, pero «IA» sigue leyendo los documentos. {guilabel}`Documentos` queda en el menú.

### Ver qué falta leer

1. En {guilabel}`Buscar en documentos`, ve a {guilabel}`Documentos`.
2. Mira cuántos están listos y cuántos esperan la noche.
3. Si hay documentos en {guilabel}`Por revisar`, presiona {guilabel}`Ver por revisar` para saber por qué no se pudieron leer.
4. Corrige el archivo y presiona {guilabel}`Leer de nuevo`.

Los archivos nuevos se leen durante el día. Los escaneos de más de 5 páginas y la primera lectura completa, de noche.

(ia-primeras-noches)=
Después de instalar «IA» o de una actualización que cambia cómo lee, necesita varias noches para leer todo. Mientras tanto:

- Las preguntas se buscan solo por las palabras escritas.
- Los documentos sin leer faltan en las respuestas, en las cifras, en {guilabel}`Documentos` y en el Excel, y la página no lo dice junto al número.

### Elegir los grupos editores

Los miembros de un grupo editor preparan boletines y acciones automáticas. Al instalar la suite no hay ninguno.

1. En {guilabel}`General`, ve a {guilabel}`Grupos editores`.
2. Busca el grupo y elígelo. Para quitar uno, presiona su cruz.

Sus miembros también tienen que estar en {guilabel}`Quiénes usan «IA»`.

### Cambiar el horario de la noche

De noche, «IA» escribe los boletines, revisa las carpetas con acción automática y los documentos largos, y lee lo que falta. Por omisión trabaja de 22:00 a 06:00.

1. En {guilabel}`General`, ve a {guilabel}`Fuera de horario`.
2. Cambia {guilabel}`Desde` y {guilabel}`Hasta`.

Si el servidor se apaga de noche, elige una hora en que esté encendido, por ejemplo de 13:00 a 14:00.

(ia-modelo)=
### Cambiar el modelo

El modelo es el programa que escribe las respuestas, las revisiones y los boletines. Gemma 4 E4B responde bien más preguntas que Gemma 4 E2B, pero necesita más memoria.

| Modelo | Descarga | Memoria que necesita | Dónde funciona |
|---|---|---|---|
| Gemma 4 E2B | 4,6 GB | 5 GiB | Procesador o tarjeta gráfica |
| Gemma 4 E4B | 6,6 GB | 7 GiB | Procesador o tarjeta gráfica |
| Qwen 3.5 9B | 6,6 GB | 7 GiB | Solo tarjeta gráfica |
| Gemma 4 12B | 7,7 GB | 8 GiB | Solo tarjeta gráfica |

«IA» ofrece solo los que tu servidor puede usar.

1. En {guilabel}`General`, ve a {guilabel}`Modelo`.
2. En el que quieras, presiona {guilabel}`Usar este modelo`.
3. Espera a que termine la descarga. Hasta entonces sigue en uso el anterior.

Si algo falla, lees «No se cambió el modelo» y sigue el que estaba. Una actualización de la suite conserva el que elegiste, mientras el servidor pueda usarlo.

Para buscar documentos que dicen lo mismo con otras palabras, «IA» usa además BGE-M3, que no se elige: 1,2 GB de descarga y 2 GiB de memoria. Sin tarjeta gráfica necesita un servidor de al menos 16 GiB. Con menos, la búsqueda usa solo las palabras escritas.

### Ver si «IA» funciona

:::{figure} ../../capturas/ia-estado.png
:alt: «Estado», con «Modelos» y los dos modelos en «Responde», «Espacio para grabaciones», «En la fila» y «Requieren tu atención».

{guilabel}`Estado`, cuando todo responde.
:::

1. En {guilabel}`Estado`, mira que {guilabel}`Modelo` diga «Responde».
2. Mira {guilabel}`En la fila`: es lo que espera al modelo, que trabaja de a una cosa.
3. En {guilabel}`Requieren tu atención`, lee el error de cada trabajo que falló, corrige la causa y presiona {guilabel}`Reintentar`.

Si el modelo no responde durante 30 minutos, quienes administran la suite reciben un aviso. «IA» retoma sola su trabajo cuando vuelve.
Durante la copia de seguridad nocturna, «IA» hace una pausa.

### Revisar archivos con una regla de Flujo

Solo quien administra la suite puede crearla. Sirve cuando una acción automática no basta, por ejemplo para revisar solo un tipo de archivo.

1. En {guilabel}`Configuraciones de administración`, abre {guilabel}`Flujo`.
2. En {guilabel}`Revisar con IA`, presiona {guilabel}`Añadir nuevo flujo`.
3. En {guilabel}`Cuando`, elige el evento y agrega los filtros.
4. Escribe el nombre y, si quieres, las instrucciones.
5. Presiona {guilabel}`Guardar`.

:::{figure} ../../capturas/ia-flujo.png
:alt: Una regla de Flujo con la operación «Revisar con IA», su nombre y sus instrucciones.

Una regla de Flujo «Revisar con IA».
:::

La revisión se hace de noche. La ve quien use «IA» y pueda abrir el archivo.

(ia-que-guarda)=
## Qué datos guarda

Todo queda en el servidor del centro, salvo que alguien cambie la dirección del modelo por la de otra máquina.

| Qué | Dónde | Por cuánto tiempo |
|---|---|---|
| El texto de los documentos que lee, por partes, con su tipo y su fecha | El índice de búsqueda | Mientras el archivo exista y su carpeta no esté protegida |
| Cada pregunta, su respuesta y las carpetas elegidas | La base de datos | 90 días desde la última pregunta del tema, o hasta que la persona la borre o se elimine su cuenta |
| Las revisiones | La base de datos | 90 días desde que se pidieron por última vez |
| Las ediciones de los boletines | La base de datos | 12 meses |
| De cada documento de un boletín o de una carpeta con acción automática: un resumen breve, su fecha de vencimiento y los cargos a los que se aplica | La base de datos | Hasta que cambie o se elimine |
| El tipo corregido de un documento, sin quién lo corrigió | La base de datos | Hasta que el archivo se elimine para siempre |
| Las grabaciones de «Escriba Virtual» | {doc}`Su guía <escriba-virtual>` lo explica | |

- Las preguntas de una persona no las ve nadie más en «IA», tampoco quien administra la suite.
- No queda registro de quién leyó una revisión o una edición.
- Si un documento tiene datos de pacientes, «IA» lo lee como a los demás. Protege la carpeta si no quieres que lo haga.
- La copia de seguridad nocturna incluye la base de datos y el índice. Lo borrado sigue en las copias anteriores hasta que se eliminan.
- Las grabaciones no entran en la copia.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| Alguien dice que «IA» no está en su menú | Revisa si su grupo está en {guilabel}`Quiénes usan «IA»`. |
| No puedes cambiar quiénes usan «IA» | Pídelo a la dirección, a la subdirección o a quien administra la suite. |
| «Con esta lista, alguien de «…» se queda sin «IA». Incluye uno de sus grupos.» | Deja en la lista un grupo de esa persona. |
| Un documento no aparece en {guilabel}`Documentos` ni en las respuestas | Mira si su carpeta está protegida y si «IA» ya lo leyó, en {guilabel}`Buscar en documentos`. |
| «Modelo» dice «No responde» | Espera unos minutos. Si sigue así, revisa que el contenedor `nextcloud-aio-ollama` esté en marcha. |
| «La tarjeta gráfica del servidor no se está usando» | Revisa el controlador de la tarjeta: {ref}`La tarjeta gráfica <instalar-gestion-aio-tarjeta-grafica>`. |
| «Nadie del grupo editor puede abrir todas las fuentes del boletín.» | Comparte las fuentes con el grupo editor y presiona {guilabel}`Reintentar`. |
| «El fuera de horario debe empezar y terminar a horas distintas.» | Elige horas distintas. |
