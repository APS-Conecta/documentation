---
tipo: guia
audiencia: usuario
apps: [ia]
resumen: "Preguntar con tus palabras, leer la respuesta y su fuente, elegir en qué carpetas se busca y contar los documentos del centro."
perfil: Jefaturas y dirección del establecimiento
version: «IA» 0.5.0
---
# Buscar en documentos

Escribes una pregunta y «IA» busca en los documentos que tú puedes abrir. Te muestra dónde lo dice cada uno y escribe una respuesta corta.

La respuesta la escribe un modelo, un programa que redacta a partir de lo que encontró, y puede equivocarse. Lo que vale es el documento: revísalo antes de actuar.

## Requisitos

- Usar «IA». {ref}`Quién puede y a quién pedirlo <ia-quien-la-usa>` está en la guía de «IA».
- Que {guilabel}`Buscar en documentos` esté en el menú de «IA». Si no está, quien administra «IA» la tiene apagada o limitada a algunos grupos.

## Pasos

### Preguntar

1. En «IA», selecciona {guilabel}`Buscar en documentos`.
2. En {guilabel}`¿Qué necesitas saber?`, escribe tu pregunta con tus palabras, en hasta 1000 caracteres.
3. Presiona {guilabel}`Buscar`.

Las fuentes aparecen en unos segundos. La respuesta tarda más: mientras tanto dice «Lee las fuentes mientras tanto.» y, si hay otras personas antes, «En fila».

### Leer la respuesta

:::{figure} ../capturas/ia-buscar-en-documentos.png
:alt: La pregunta «¿Cada cuánto se revisa el carro de paro?». A la izquierda, «Dónde lo dice», con el protocolo de 2023 marcado «Anterior», el de 2026 marcado «Más reciente» y los botones «Leer aquí» y «Abrir archivo». A la derecha, «Respuesta», con la marca «Escrito por IA», la frase «El carro de paro se revisa todos los lunes, antes de las 9:00.» con su fuente, dos detalles y una nota sobre el documento de 2023.

Una pregunta con su respuesta y sus fuentes. El centro, los documentos y la respuesta son un ejemplo.
:::

1. Lee la primera frase de {guilabel}`Respuesta`: es la que responde. Debajo pueden venir detalles, como quién o cuándo.
2. Presiona el número de la fuente, al final de cada frase. La página te lleva a ese documento, en {guilabel}`Dónde lo dice`.

Si dos documentos dicen cosas distintas, «IA» puede responder con el más nuevo y agregar una nota con lo que decía el otro. En ese caso marca las fuentes «Más reciente» y «Anterior».
No siempre se da cuenta. Mira la fecha de cada fuente, sobre todo si hay dos versiones de un mismo protocolo.

«Revisa las fuentes» significa que «IA» no encontró la respuesta en ellas.

### Revisar la fuente

1. En la fuente, presiona {guilabel}`Leer aquí`. Se abre al lado la cita marcada, con el texto que la rodea.
2. Para ver el documento completo, presiona {guilabel}`Abrir archivo`. Se abre en otra pestaña.
3. Comprueba que el documento dice lo mismo que la respuesta y que sigue vigente.

Una fuente con la marca «Escaneado» es una imagen que «IA» leyó como texto, y puede tener letras o números mal leídos.

### Elegir en qué carpetas buscar

1. Antes de preguntar, presiona {guilabel}`Buscar en: todas mis carpetas`.
2. Marca las carpetas de equipo que quieres.
3. Escribe tu pregunta y presiona {guilabel}`Buscar`.

Si no eliges ninguna, «IA» busca en todas, en tus archivos y en lo que comparten contigo.
Las preguntas que siguen sobre el mismo tema usan las mismas carpetas.

Si puedes abrir una carpeta protegida, la página te avisa que no buscó ahí: «No se buscó en Unidades / Dirección: está protegida.».

### Contar documentos

:::{figure} ../capturas/ia-buscar-cuenta.png
:alt: La pregunta «¿Cuántas actas hay de 2026?» con «11 actas de 2026», una barra por equipo, el botón «Ver la lista» y el aviso de las carpetas protegidas que no se contaron.

Una pregunta de cantidad.
:::

1. Pregunta cuántos hay, con el tipo de documento y, si quieres, un equipo y un año. Por ejemplo: «¿Cuántas actas hay de 2026?».
2. Lee el número. Debajo está repartido por equipo.
3. Presiona {guilabel}`Ver la lista` para ver cuáles son.

Ese número no lo escribe el modelo: «IA» cuenta los documentos de las carpetas de equipo que puedes abrir, y los cuenta otra vez cada vez que abres la pregunta.
Puedes contar actas, protocolos, instructivos y guías, informes, y resoluciones y oficios. Cualquier otra pregunta se busca como las demás.

Los documentos que «IA» todavía no lee faltan en la cuenta, y la página no lo dice junto al número. Pasa sobre todo las primeras noches después de una actualización.
El tipo sale del nombre del archivo o de sus primeras líneas, y puede estar mal. {ref}`Quien administra «IA» lo corrige <ia-corregir-tipo>`.

### Seguir preguntando

1. En {guilabel}`Sigue preguntando sobre este tema`, escribe lo que te falta, como «¿Y quién hace esa revisión?».
2. Presiona {guilabel}`Buscar`.
3. Para cambiar de tema, presiona {guilabel}`Nueva pregunta`.

### Volver a una pregunta

1. En el menú, debajo de {guilabel}`Buscar en documentos`, selecciona {guilabel}`Tus preguntas`.
2. Toca una pregunta para retomarla.
3. Para borrar una, presiona el basurero que está a su derecha. Para borrarlas todas, {guilabel}`Borrar todas`. {guilabel}`Deshacer` las recupera durante unos segundos.

Tus preguntas son privadas: nadie más las ve, tampoco quien administra. Se borran solas 90 días después de la última pregunta del tema.

### Qué no encuentra

- Lo que tú no puedes abrir.
- Las carpetas protegidas. Al instalar la suite son las de Dirección y Subdirección.
- La carpeta Recursos Humanos, nunca.
- Un documento nuevo hasta que «IA» lo lee. Los archivos comunes se leen durante el día; los escaneos largos, de noche.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Busqué solo por las palabras que usaste. Prueba con las que usaría el documento.» | Escribe las palabras exactas del documento, como el nombre del protocolo. |
| «… documentos nuevos se preparan esta noche. Hasta mañana, búscalos con las palabras que usan.» | Puedes buscarlos hoy por sus palabras. Desde mañana los encuentras también con otras parecidas. |
| «… documentos se leen esta noche. Hasta mañana, no los encontrarás aquí.» | Búscalos hoy en Archivos. |
| «0 resultados en tus documentos» | Prueba con otras palabras. Si sabes que el documento existe, ábrelo en Archivos: puede que no tengas permiso o que «IA» no lo lea. |
| «No se pudo escribir la respuesta. Lee las fuentes, o pregunta de nuevo más tarde.» | Usa las fuentes. Si se repite, avisa a quien administra «IA». |
| «Una de sus fuentes cambió o ya no puedes abrirla. Pregunta de nuevo para tener una respuesta.» | Haz la pregunta de nuevo. |
| «La búsqueda de la suite no responde. Prueba de nuevo más tarde.» | Si se repite, avisa a quien administra «IA». |
