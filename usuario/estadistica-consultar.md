---
tipo: guia
audiencia: usuario
apps: [estadistica]
resumen: "Pedir cifras del REM o de un archivo de tu unidad en Estadística, guardarlas como pregunta y reunirlas en un tablero."
perfil: Personal clínico y administrativo
version: Estadística 0.6.0
---
# Consultar cifras en Estadística

En «Análisis», Estadística responde preguntas sobre las cifras de tu centro, como cuántas evaluaciones se hicieron cada mes.
Puedes guardar cada pregunta y reunir varias en un tablero.

## Requisitos

- Una cuenta de la suite y que tu centro haya activado {doc}`Estadística </usuario/estadistica>`.
- Al menos una planilla REM leída, cifras del DEIS o un archivo de tu unidad registrado.

Lo que guardas queda visible para todo el personal.
Solo quien creó una pregunta o un tablero, o quien administra Estadística, puede cambiarlos o eliminarlos.

## Pasos

### Consultar una cifra del REM

:::{figure} ../capturas/estadistica-consultar.png
:alt: «Consultar» con los pasos «2. Filtrar», «3. Resumir» y «4. Visualizar» y, a la derecha, un gráfico de barras con su tabla mes a mes.

{guilabel}`Consultar` después de presionar el botón, con datos de ejemplo.
:::

1. Abre {guilabel}`Estadística` y presiona {guilabel}`Consultar`.
2. Elige en «1. Datos» la serie, por ejemplo {guilabel}`REM Serie A`.
3. Elige en «2. Filtrar» los meses {guilabel}`Desde` y {guilabel}`Hasta`.
4. Escribe en {guilabel}`Buscar una prestación` su código o parte de su nombre.
5. Elige la prestación en la lista. La hoja y la sección se llenan solas.
6. Elige una o más {guilabel}`Columnas que se suman`, por ejemplo un tramo de edad.
7. Elige en {guilabel}`Agrupar por (hasta 2)` cómo separar el resultado: año, mes, prestación o columna.
8. Elige {guilabel}`Barras`, {guilabel}`Líneas` o {guilabel}`Solo tabla`.
9. Presiona {guilabel}`Consultar`.

Si no conoces la prestación, elige primero la {guilabel}`Hoja del REM` y la {guilabel}`Sección`.
Sobre el gráfico, «Fuente» dice de dónde salen las cifras y hasta qué mes llegan.
Un mes con planilla usa las cifras de la planilla; los demás, las del DEIS.

### Guardar la consulta como pregunta

1. Escribe bajo el resultado el {guilabel}`Título de la pregunta`.
2. Presiona {guilabel}`Guardar como pregunta`.

### Ver o cambiar una pregunta

1. Presiona {guilabel}`Preguntas`.
2. Presiona {guilabel}`Ver` en la pregunta para leer su resultado.
3. Presiona {guilabel}`Editar consulta` para cambiarla. Se abre en {guilabel}`Consultar`.
4. Cambia los filtros.
5. Presiona {guilabel}`Consultar`.
6. Presiona {guilabel}`Reemplazar` y confirma para cambiar la pregunta, o {guilabel}`Guardar como nueva` para conservar las dos.

Reemplazar una pregunta cambia también los tableros que la usan.
Para borrarla, elige {guilabel}`Eliminar` en su menú {guilabel}`…`.

### Reunir preguntas en un tablero

:::{figure} ../capturas/estadistica-tableros.png
:alt: «Tableros» con el tablero «Reunión de julio» y dos tarjetas, cada una con su gráfico.

Un tablero con dos preguntas, con datos de ejemplo.
:::

1. Presiona {guilabel}`Tableros`.
2. Escribe el {guilabel}`Título del nuevo tablero`.
3. Presiona {guilabel}`Crear tablero`.
4. Elige al final una {guilabel}`Pregunta guardada`.
5. Presiona {guilabel}`Agregar una pregunta`.
6. Repite los pasos 4 y 5 con cada pregunta, hasta 24.

El menú {guilabel}`…` de cada tarjeta la sube, la baja, le da de 1 a 3 columnas de ancho o la quita.
Para enviar el tablero a alguien del centro, elige {guilabel}`Copiar enlace` en el menú {guilabel}`…` junto a su autor.

(estadistica-archivo-de-la-unidad)=
### Preparar un archivo de tu unidad

Un «Archivo de la unidad» es una tabla que tu unidad lleva mes a mes, como los controles de un programa.
Puede ser un CSV o una hoja de Excel (`.xlsx`):

```text
mes;sector;controles;inasistencias
2027-01;Norte;120;8
2027-01;Sur;95;
2027-02;Norte;131;5
```

1. Escribe en la primera fila el nombre de cada columna.
2. Llama «mes», «periodo» o «fecha» a una sola columna, con meses como `2027-03` o fechas como `15-03-2027`.
3. Escribe solo números en las columnas que se suman. Deja en blanco lo que no sabes.
4. Escribe con letras lo que sirve para separar, por ejemplo `Sector 1` y no `1`.
5. Quita toda columna con datos de personas: nombre, RUT, ficha, fecha de nacimiento, dirección, teléfono o correo.
6. Guarda el archivo en {guilabel}`Archivos`.
7. Pide a quien administra Estadística que lo registre como fuente.

Desde entonces aparece con su nombre en «1. Datos» de {guilabel}`Consultar`, y todo el personal ve sus cifras.
Cada vez que guardas el archivo, se lee de nuevo.
Las Metas Sanitarias nunca usan un Archivo de la unidad.
El máximo es 50 MB, 50 columnas y 1.000.000 de filas.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Todavía no hay cifras REM» | Espera a que se lea la primera planilla; {doc}`/usuario/estadistica` dice cómo llenarla. |
| «Elige al menos una columna.» | Elige en {guilabel}`Columnas que se suman` lo que quieres contar. |
| «Esta pregunta pide algo que Consultar no puede mostrar.» | Ábrela con {guilabel}`Ver`, o arma una nueva en {guilabel}`Consultar`. |
| «La consulta se canceló antes de terminar» | Elige menos meses o menos prestaciones. |
| «Este tablero ya no existe» | Elige otro de la lista, o pide de nuevo el enlace. |
| «La fuente ya no existe.» | Quien administra Estadística quitó ese archivo. Arma la pregunta con otra fuente. |
| «Lectura del … rechazada: …» | Corrige el archivo como dice el motivo y guárdalo. Mientras tanto se usan las cifras anteriores. |
| «Fila …, columna «…»: «…» es texto en una columna de números…» | Cambia ese texto por un número, o deja la celda en blanco. |
| «Fila …, columna «…»: lleva un RUT.» | Quita esa columna: Estadística no guarda datos de personas. |
