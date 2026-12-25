---
tipo: guia
audiencia: usuario
apps: [territorio, gestion-aio]
resumen: "Recorrer el territorio del CESFAM: mapa, lugares, líneas y áreas, capas, sectores, tabla, análisis, impresión e importación."
perfil: Personal clínico y administrativo
version: Territorio 0.84.2
---
# Territorio

Territorio reúne en un mapa los lugares, las rutas y los sectores del territorio que atiende el CESFAM.
Es un registro único: lo que una persona cambia, cambia para todas; las capas y los filtros que eliges son solo tuyos.

## Requisitos

- Una cuenta de la suite. Quien abre Territorio puede agregar, consultar, editar y retirar registros.
- Internet para ver el mapa de fondo. Sin ella, los registros siguen sobre un fondo liso.
- Para usar tu ubicación: una conexión HTTPS y el permiso del navegador.
- Para buscar calles: que la administración haya cargado las calles de la comuna ({doc}`/administracion/territorio`).

Territorio no guarda información de pacientes.
El mapa de fondo es de OpenStreetMap: {doc}`/administracion/mapas-base` explica qué datos recibe.

## Pasos

:::{figure} ../capturas/territorio.png
:alt: El mapa de Territorio con la navegación a la izquierda, los botones «Más», «Agregar» y «Medir», dos sectores de ejemplo y la tarjeta de un lugar con «Editar», «Mover» y «Retirar».

El mapa y la tarjeta de un lugar, con datos de ejemplo.
:::

### Abrir el mapa

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Territorio`.
3. Presiona {guilabel}`¿Dónde estoy?` para centrar el mapa en tu posición.

A la izquierda están {guilabel}`Mapa`, {guilabel}`Tabla`, {guilabel}`Análisis` y la lista {guilabel}`En esta vista · N lugares`, con lo que se ve en el mapa.
En un teléfono, la navegación se abre con {guilabel}`☰`, junto al cuadro de búsqueda.

### Buscar y filtrar

1. Escribe un nombre en {guilabel}`Buscar lugares, activos o calles…`.
2. Elige un resultado para abrirlo.
3. Para ver un solo sector, elígelo en {guilabel}`Sector`, a la izquierda.

El sector elegido limita el mapa, la lista y la {guilabel}`Tabla`; {guilabel}`Todos` quita ese filtro.
Lo que escribes en el cuadro filtra solo la {guilabel}`Tabla`.

### Agregar un lugar

1. Presiona {guilabel}`Agregar`.
2. Selecciona {guilabel}`Lugar`.
3. Haz clic en el mapa donde está el lugar. Se abre el formulario.
4. Elige la {guilabel}`Subcategoría`.
5. Escribe el {guilabel}`Nombre`.
6. Presiona {guilabel}`Guardar`. Aparece {guilabel}`Guardado`, con {guilabel}`Deshacer`.

Antes del clic en el mapa, {guilabel}`Cancelar` sale sin crear nada.
El formulario tiene además {guilabel}`Dirección (opcional)` y las secciones {guilabel}`Coordenadas y exactitud (opcional)`, {guilabel}`Contacto (opcional)` y {guilabel}`Más información (opcional)`.
El sector y la unidad vecinal se deducen de la ubicación.

En un teléfono, puedes agregar el lugar donde estás:

1. Presiona {guilabel}`Agregar`.
2. Selecciona {guilabel}`Lugar aquí`. El formulario dice con qué precisión quedó la ubicación.
3. Completa el formulario.
4. Presiona {guilabel}`Guardar`.

### Agregar una línea o un área

1. Presiona {guilabel}`Agregar`.
2. Selecciona {guilabel}`Línea` para una ruta o {guilabel}`Área` para una zona.
3. Haz clic en el mapa en cada punto. La barra muestra la longitud o la superficie.
4. Si un punto quedó mal, presiona {guilabel}`Deshacer último punto`.
5. Presiona {guilabel}`Terminar`.
6. Completa la {guilabel}`Subcategoría` y el {guilabel}`Nombre`.
7. Presiona {guilabel}`Guardar`.

Un sector es una división que el CESFAM define para sus equipos de cabecera.
Para crear uno, dibuja un {guilabel}`Área` y elige la {guilabel}`Subcategoría` {guilabel}`Sector`.
El formulario pide además:

- {guilabel}`Color`.
- {guilabel}`Límite`: las calles o hitos por donde pasa.
- {guilabel}`Población inscrita` y {guilabel}`Al`, la fecha del conteo.

Los lugares que quedan dentro del sector se le asignan.
Las unidades vecinales son los límites oficiales de la comuna: se consultan y no se editan.

### Medir

1. Presiona {guilabel}`Medir`.
2. Haz clic en cada punto. La barra muestra la distancia.
3. Para ver también el área, haz clic en el primer punto.
4. Presiona {guilabel}`Cancelar` para terminar.

Medir no crea ningún registro.

### Consultar un registro

1. Haz clic en el registro en el mapa. Se abre su tarjeta.
2. Haz clic en el nombre. Se abre el panel con {guilabel}`Detalles`.
3. Presiona {guilabel}`Historial` para ver quién cambió qué y cuándo.

### Editar un registro

1. Haz clic en el registro en el mapa.
2. Presiona {guilabel}`Editar`.
3. Cambia los datos.
4. Presiona {guilabel}`Guardar`.

En una línea o un área, el formulario explica cómo: «Arrastra un punto medio para sumar un punto; haz clic en un punto para quitarlo.»

### Mover un lugar

1. Haz clic en el lugar.
2. Presiona {guilabel}`Mover`.
3. Arrastra el pin. Al soltarlo se guarda y aparece {guilabel}`Movido`, con {guilabel}`Deshacer`.

### Retirar un registro

1. Haz clic en el registro.
2. Presiona {guilabel}`Retirar`. Aparece {guilabel}`Retirado`, con {guilabel}`Deshacer`.

{guilabel}`Retirar` actúa sin pedir confirmación.

### Capas y categorías

1. Presiona {guilabel}`Capas`.
2. Marca o desmarca las capas que quieres ver.

Para cambiar las categorías, que son de todo el establecimiento:

1. Presiona {guilabel}`Capas`.
2. Selecciona {guilabel}`Editar categorías`.
3. En {guilabel}`Taxonomía y Capas`, abre {guilabel}`Capas`.
4. Presiona {guilabel}`Editar capas`.
5. Haz tu cambio: {guilabel}`Agregar categoría`, o los botones para renombrar, quitar o elegir el pictograma de cada fila. Las subcategorías aparecen al hacer clic en su categoría.
6. Presiona {guilabel}`Listo`.

### Ver la tabla

1. Selecciona {guilabel}`Tabla`.
2. Haz clic en el título de una columna para ordenar.
3. Abre {guilabel}`Columnas` para ocultar o mostrar columnas.
4. Haz clic en un nombre para abrir el registro.

{guilabel}`← Volver al mapa` regresa al mapa.

### Revisar el análisis

1. Selecciona {guilabel}`Análisis`.
2. En {guilabel}`Dentro de`, elige un sector u otra área.
3. Presiona {guilabel}`Ver en el mapa` para ver esos activos.
4. Presiona {guilabel}`Ver todo el mapa` para quitar la selección.

:::{figure} ../capturas/territorio-analisis.png
:alt: «Activos comunitarios» en «Análisis», con los filtros, los contadores y las barras «Por categoría» y «Por sector» con su población inscrita.

{guilabel}`Análisis` con datos de ejemplo.
:::

### Imprimir

1. Presiona {guilabel}`Más`.
2. Selecciona {guilabel}`Imprimir`.
3. Escribe el {guilabel}`Título`.
4. Elige el {guilabel}`Papel`.
5. Elige la {guilabel}`Orientación`.
6. Presiona {guilabel}`Imprimir`.

La hoja lleva el título, el nombre del establecimiento que muestra la barra superior, la leyenda, la escala, el norte y la fecha.

### Exportar

1. Deja en pantalla lo que quieres exportar, con las capas y los filtros.
2. Presiona {guilabel}`Más`.
3. Selecciona {guilabel}`Exportar`.
4. Elige el {guilabel}`Formato`.
5. Si necesitas nombres, teléfonos o correos de personas, activa {guilabel}`Incluir datos de contacto`.
6. Presiona {guilabel}`Exportar`.
7. Si pediste datos de contacto, escribe tu contraseña.
8. En ese caso, presiona {guilabel}`Confirmar`.

| Formato | Para qué sirve |
|---|---|
| ODS | Planilla de lugares y sectores que puedes editar y volver a importar. |
| GeoJSON | Completo; se puede volver a importar. |
| CSV | Planilla de cálculo; no se vuelve a importar. |
| KML | Solo nombre y ubicación, para Google Earth. |
| KMZ | El KML comprimido. |

Un GeoJSON que vas a volver a importar se exporta con datos de contacto; sin ellos, la importación lo rechaza.
Cada exportación con datos de contacto queda registrada, y la administración puede consultarla.

### Importar una planilla

La planilla ODS agrega o actualiza muchos lugares a la vez.
También puedes importar GeoJSON, KML, KMZ o CSV: en esos formatos una fila inválida rechaza el archivo entero.
Con esos formatos no hay revisión: completa {guilabel}`Conjunto de datos`, elige el {guilabel}`Archivo` y presiona {guilabel}`Importar`, que guarda de inmediato.

Para importar una planilla ODS:

1. Presiona {guilabel}`Más`.
2. Selecciona {guilabel}`Importar`.
3. Presiona {guilabel}`Descargar plantilla ODS`.
4. Completa una fila por lugar en la hoja «Activos», sin cambiar los encabezados.
5. Escribe un nombre en {guilabel}`Conjunto de datos`.
6. Elige tu planilla en {guilabel}`Archivo`.
7. Presiona {guilabel}`Revisar planilla`. Todavía no se guarda nada.
8. Si una fila pide corrección, elige su categoría y subcategoría en {guilabel}`Corregir clasificación de fila …`.
9. En ese caso, presiona {guilabel}`Aplicar clasificación`.
10. Marca las filas que quieres importar; la fila corregida queda sin marcar.
11. Presiona {guilabel}`Confirmar importación`.

«Nombre», «Categoría» y «Subcategoría» son obligatorios.
La latitud y la longitud van juntas o quedan vacías.
Un lugar sin coordenadas no aparece en el mapa ni en {guilabel}`En esta vista`: encuéntralo con el cuadro de búsqueda o en {guilabel}`Tabla`.
Una celda opcional vacía conserva el dato guardado, y una fila que falta no retira nada.
Para borrar un dato, abre {guilabel}`Ver cambios y campos opcionales` en la fila y márcalo en {guilabel}`Borrar información existente (opcional)`.

Para actualizar lugares que ya existen, expórtalos en ODS, edita esa planilla e impórtala.
No cambies las columnas «ID (no modificar)» y «Revisión (no modificar)».

### Deshacer una importación

1. Presiona {guilabel}`Más`.
2. Selecciona {guilabel}`Importar`.
3. En {guilabel}`Importaciones recientes`, busca el nombre de tu conjunto de datos.
4. Presiona {guilabel}`Deshacer` en esa fila.

El resultado dice cuántos registros se deshicieron y cuántos quedaron intactos porque alguien los cambió después.
Redibujar un sector no impide deshacer una importación anterior.
La lista también muestra las filas «Reasignación automática», que aparecen cuando un cambio en los sectores reasigna lugares.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «No se pudo cargar el fondo de mapa. El mapa sigue disponible; solo falta la imagen de fondo.» | Revisa tu conexión a internet. Puedes seguir trabajando; {guilabel}`Ocultar` cierra el aviso. |
| El mapa muestra una imagen de acceso bloqueado en lugar de calles | Avisa a quien administra la suite; {doc}`/administracion/mapas-base` explica el caso. |
| «No hay calles cargadas en este mapa.» | Pide a la administración que cargue las calles de la comuna; {doc}`/administracion/territorio` explica cómo. |
| «No tenemos permiso para usar tu ubicación. Puedes activarlo en el candado de la barra de direcciones y volver a intentar.» | Da el permiso y presiona otra vez {guilabel}`¿Dónde estoy?`. |
| «Tu ubicación es aproximada (±… m). Puede no coincidir con el sector que se muestra.» | Comprueba el sector en el mapa antes de usarlo. |
| «ODS admite solo Lugares y Sectores. Filtra antes de exportar; usa GeoJSON para las demás áreas.» | Oculta las rutas y las demás áreas en {guilabel}`Capas`, o elige GeoJSON. |
| «Categoría o subcategoría no reconocida. Consulta la hoja Clasificación.» | Corrige la fila en la pantalla de revisión o usa un nombre de la hoja «Clasificación». |
| «No se puede quitar «…»: hay … ahí, incluidos los retirados.» | Cambia la subcategoría de esos registros y vuelve a intentarlo. El mensaje dice cómo encontrarlos. |
