---
tipo: guia
audiencia: usuario
apps: [territorio, gestion-aio]
resumen: "Recorrer el territorio del CESFAM: mapa, lugares, líneas y áreas, capas, sectores, tabla, análisis, impresión e importación."
---
# Territorio

## Objetivo

Territorio muestra en un mapa el territorio que atiende el CESFAM: las unidades vecinales oficiales, los sectores que dibuja el propio establecimiento y los activos comunitarios de la comuna, como colegios, plazas, farmacias, juntas de vecinos y organizaciones sociales.
Es un registro único compartido por todo el establecimiento: lo que una persona cambia, cambia para todas.
Lo que cada persona tiene en pantalla, es decir, las capas visibles, la zona del mapa y los filtros, es personal y no cambia nada para las demás.
La aplicación no contiene información de pacientes.
Esta guía recorre el mapa, el registro de lugares, líneas y áreas, las capas, los sectores, la tabla, el análisis, la impresión, la importación y la exportación.

APS Conecta Gestión instala Territorio como una de sus aplicaciones propias y no instala la aplicación de mapas personales de la plataforma: la geografía del establecimiento vive en un solo registro institucional.
La suite escribe en la configuración de Territorio la comuna que atiende el establecimiento.
El mapa base es el de OpenStreetMap, que cada navegador carga directamente: hace falta internet para verlo, y {doc}`/administracion/mapas-base` describe el servicio.
El mapa vuelve a abrir donde cada persona lo dejó en ese navegador; la primera vez, sobre los registros y, si no alcanzan para ello, sobre la parte de la comuna donde están los establecimientos de salud o, por último, sobre el país. El desplazamiento no tiene límites.
Cada petición de teselas lleva a OpenStreetMap las coordenadas de la zona que se ve, con una precisión de unos 300 m en el zoom 17, y la dirección de la instancia; ningún registro ni nombre.
En la próxima versión, la instalación carga las unidades vecinales y los establecimientos de salud de la comuna elegida. La administración puede repetir la carga; los registros existentes y las ediciones locales se conservan.

## Requisitos

- Una cuenta de la plataforma. Toda persona que abre Territorio puede agregar, consultar, editar y retirar registros: el historial y el retiro reemplazan a los permisos.
- Para ver el mapa base: una conexión a internet. Sin ella, los registros, el dibujo y las capas siguen funcionando sobre un fondo liso.
- Para {guilabel}`¿Dónde estoy?` y {guilabel}`Lugar aquí`: una conexión HTTPS y el permiso del navegador para usar la ubicación.
- Para buscar calles y para que el dibujo se ajuste a ellas: las calles, canales y vías de la comuna, importados por la administración.
- Para exportar datos de contacto: la contraseña de la propia cuenta.

## Pasos

### La pantalla

:::{figure} ../capturas/territorio.png
:alt: El mapa de Territorio con la navegación a la izquierda, los botones «Más», «Agregar» y «Medir», el control «Capas» y la tarjeta de un lugar de ejemplo con «Editar», «Mover» y «Retirar».

El mapa, la lista de lo que está en la vista y la tarjeta de un lugar, con datos de ejemplo.
:::

- **Navegación**, a la izquierda: {guilabel}`Mapa`, {guilabel}`Tabla` y {guilabel}`Análisis`, y debajo la lista con {guilabel}`Ordenar` ({guilabel}`Nombre (A-Z)`, {guilabel}`Nombre (Z-A)`, {guilabel}`Sector` o {guilabel}`Más reciente`) y {guilabel}`Sector` (un sector o {guilabel}`Todos`).
  La lista muestra lo que se ve en el mapa, con el título {guilabel}`En esta vista · N lugares`, agrupado por categoría; pulsar el título de una categoría pliega sus filas, y pulsar una fila selecciona el registro en el mapa.
- **Cuadro de búsqueda** ({guilabel}`Buscar lugares, activos o calles…`), arriba a la izquierda del mapa: sugiere hasta diez registros y calles de la comuna.
  Elegir un registro lo abre; elegir una calle acerca el mapa a ella.
  Lo que queda escrito en el cuadro filtra solo la {guilabel}`Tabla`: la lista y el mapa conservan lo que selecciona {guilabel}`Capas`.
  La búsqueda de calles llega a la calle, no al número de una casa, y no consulta ningún servidor externo.
- {guilabel}`Más`: {guilabel}`Importar`, {guilabel}`Exportar` e {guilabel}`Imprimir`.
- {guilabel}`Agregar` y {guilabel}`Medir`: registrar y medir sobre el mapa.
- **Controles del mapa**: zoom, {guilabel}`¿Dónde estoy?` y {guilabel}`Capas`.
  {guilabel}`¿Dónde estoy?` centra el mapa en la posición del dispositivo y dibuja la precisión de la lectura; sobre 100 m avisa que la ubicación es aproximada.

En un teléfono el mapa se muestra primero.
El botón {guilabel}`☰` del cuadro de búsqueda abre la navegación, y elegir en ella una vista o una fila la cierra.
El registro, el formulario y la tarjeta de un lugar se abren como hojas desde abajo, y el zoom, la ubicación y {guilabel}`Capas` quedan abajo a la derecha.

### Agregar un lugar

1. Pulsar {guilabel}`Agregar` y elegir {guilabel}`Lugar`. El mapa pide {guilabel}`Haz clic en el mapa para ubicar el lugar.`
2. Pulsar el mapa: cae un pin que se puede arrastrar. {guilabel}`Cancelar` o {kbd}`Esc` salen sin crear nada.
3. Completar la {guilabel}`Subcategoría`, el {guilabel}`Nombre` y la {guilabel}`Dirección (opcional)`. Los campos {guilabel}`Latitud`, {guilabel}`Longitud` y {guilabel}`Exactitud` ({guilabel}`Exacta` o {guilabel}`Aproximada`) están en {guilabel}`Coordenadas y exactitud (opcional)`, {guilabel}`Teléfono`, {guilabel}`Correo`, {guilabel}`Persona de contacto` y {guilabel}`Cargo`, en {guilabel}`Contacto (opcional)`, y {guilabel}`Horario`, {guilabel}`Fuente` y {guilabel}`Notas`, en {guilabel}`Más información (opcional)`.
4. Pulsar {guilabel}`Guardar`. Aparece {guilabel}`Guardado` con {guilabel}`Deshacer`, que retira el registro recién creado.

En un teléfono, {guilabel}`Agregar` ofrece además {guilabel}`Lugar aquí`: pone el pin en la posición del dispositivo y abre el formulario indicando la precisión y la exactitud que obtuvo, {guilabel}`Exacta` hasta 30 m y {guilabel}`Aproximada` sobre ese margen.
Si el navegador niega la ubicación, lo dice y no crea nada.

Un registro sin coordenadas es válido: no aparece en el mapa ni en {guilabel}`En esta vista`; se encuentra en el cuadro de búsqueda, en {guilabel}`Tabla` y, si es un activo comunitario, en {guilabel}`Análisis`, bajo {guilabel}`Sin ubicación`.
El sector y la unidad vecinal de un lugar se deducen de su ubicación y no se escriben: para corregirlos, se corrige la ubicación o el límite dibujado.
Un lugar de ubicación aproximada se dibuja con un anillo discontinuo.

### Agregar una línea o un área

1. Pulsar {guilabel}`Agregar` y elegir {guilabel}`Línea` (una ruta) o {guilabel}`Área` (una zona).
2. Pulsar el mapa en cada punto. La barra indica la longitud o la superficie, en m o km y m² o ha; los puntos se ajustan a otras rutas y zonas y a las calles de la vista, que se dibujan tenues mientras tanto.
   {guilabel}`Deshacer último punto` quita el último y {guilabel}`Cancelar` abandona el dibujo.
3. Pulsar {guilabel}`Terminar` y completar el formulario. En un área, la {guilabel}`Subcategoría` incluye {guilabel}`Sector` y {guilabel}`Área personalizada`.
4. Pulsar {guilabel}`Guardar`.

En {guilabel}`Editar`, arrastrar un punto medio suma un punto y pulsar un punto lo quita.

### Medir

{guilabel}`Medir` mide sin crear ningún registro: se pulsa el mapa en cada punto y se indica la distancia recorrida; al cerrar la figura se ve también su área.
{guilabel}`Cancelar` o {kbd}`Esc` terminan la medición, que no se envía al servidor.

### Consultar, editar, mover y retirar

1. Pulsar un registro en el mapa: su tarjeta muestra el nombre y {guilabel}`Categoría · Subcategoría · Sector`.
2. Pulsar el nombre o {guilabel}`Editar` para abrirlo en el panel lateral derecho, con las pestañas {guilabel}`Detalles` y {guilabel}`Historial`. El botón de cierre del panel devuelve al mapa todo su ancho.
3. En {guilabel}`Detalles`, {guilabel}`Editar` pasa al formulario, {guilabel}`Centrar` aproxima el mapa al registro y, si hay teléfono o correo, aparecen como enlaces.
4. {guilabel}`Historial` muestra quién hizo cada cambio y cuándo.

- **Mover** un lugar: en su tarjeta, pulsar {guilabel}`Mover` y arrastrar el pin. Se guarda al soltarlo y aparece {guilabel}`Movido`, con {guilabel}`Deshacer`.
- **Retirar** un registro: {guilabel}`Retirar`, en la tarjeta o en el panel, lo retira de inmediato, sin confirmación, y aparece {guilabel}`Retirado`, con {guilabel}`Deshacer`, que lo restaura. Un registro retirado no se muestra en el mapa ni en ninguna lista.

La tarjeta de una unidad vecinal no tiene {guilabel}`Editar` ni {guilabel}`Retirar`, porque su límite viene del catastro nacional.

### Capas y categorías

1. Pulsar {guilabel}`Capas`. Cada división territorial y cada categoría tiene su interruptor, con la cantidad de registros que contiene.
2. Apagar o encender una capa cambia el mapa y la lista. Es una elección personal.
3. Pulsar {guilabel}`Editar categorías`, al final del panel, abre {guilabel}`Taxonomía y Capas`; en {guilabel}`Editar capas` se agregan y renombran categorías y subcategorías y se eligen sus pictogramas.

### Sectores y unidades vecinales

Una unidad vecinal es una subdivisión oficial de la comuna: su límite proviene del catastro nacional; el establecimiento la consulta y no la modifica.
Un sector es una división operativa que el CESFAM define para organizar el trabajo de sus equipos de cabecera con las familias del territorio.
Unidades vecinales y sectores son independientes: ninguno queda dentro del otro.
El establecimiento nombra sus sectores como acostumbre: con palabras, números o colores.
En el mapa, las unidades vecinales se dibujan con línea discontinua sin relleno; los sectores muestran un relleno tenue en su color y su nombre.

Para crear un sector se dibuja un {guilabel}`Área` y se elige la subcategoría {guilabel}`Sector`. Además del nombre, el formulario pide:

- {guilabel}`Color`.
- {guilabel}`Límite`: un texto libre con las calles o hitos por donde pasa, lo que diría el equipo si le preguntan dónde termina el sector.
- {guilabel}`Población inscrita` y {guilabel}`Al`, la fecha de ese conteo. La ficha y {guilabel}`Análisis` los muestran como «12.430 personas inscritas · al 31-08-2026».

Todo lugar contenido en el sector queda asignado a él.

### Tabla y Análisis

{guilabel}`Tabla` muestra los registros en filas y columnas: permite ordenar por cualquier columna, ocultar o mostrar columnas en {guilabel}`Columnas` y abrir cualquier registro. Respeta las capas, el sector elegido y lo escrito en el cuadro de búsqueda.
{guilabel}`← Volver al mapa` regresa al mapa.

{guilabel}`Análisis` cuenta los activos comunitarios registrados y tiene filtros propios, que los del mapa no cambian.

- {guilabel}`Dentro de` cuenta lo que queda dentro de cualquier área: un sector, una unidad vecinal, un área personalizada o cualquier otra área dibujada.
- {guilabel}`Por categoría` y {guilabel}`Por sector` muestran barras de proporción; en {guilabel}`Por sector` aparece la población inscrita.
- {guilabel}`Ver en el mapa` muestra la selección sobre el mapa, con el área elegida; {guilabel}`Ver todo el mapa` la quita.
- {guilabel}`Exportar` lleva los registros que dejan sus filtros.

:::{figure} ../capturas/territorio-analisis.png
:alt: «Activos comunitarios» en «Análisis», con los filtros «Buscar activos», «Dentro de» y «Categoría», los contadores y las barras «Por categoría» y «Por sector» con su población inscrita.

{guilabel}`Análisis` con datos de ejemplo.
:::

### Imprimir

1. Pulsar {guilabel}`Más` y {guilabel}`Imprimir`.
2. Escribir el {guilabel}`Título` y elegir el {guilabel}`Papel` ({guilabel}`Carta`, {guilabel}`Legal` o {guilabel}`A4`) y la {guilabel}`Orientación` ({guilabel}`Horizontal` o {guilabel}`Vertical`).
3. Pulsar {guilabel}`Imprimir`: el navegador imprime el mapa en una hoja con el título, el nombre del establecimiento, la leyenda de las capas visibles, la escala, el norte y la fecha.

Nada se envía al servidor.

### Planilla ODS de activos

Una planilla ODS agrega o actualiza lugares en bloque, incluidos los que aún no tienen coordenadas, y actualiza sectores exportados; las demás zonas y las rutas se importan en GeoJSON.

Los archivos GeoJSON, KML, KMZ y CSV se cargan en el mismo diálogo, con {guilabel}`Importar`: una fila inválida rechaza el archivo entero. Un CSV solo trae lugares, con su latitud y longitud.

1. Pulsar {guilabel}`Más` y {guilabel}`Importar`, que abre el diálogo {guilabel}`Importar y deshacer`.
2. Pulsar {guilabel}`Descargar plantilla ODS` y completar una fila por lugar en la hoja «Activos», sin cambiar sus encabezados. «Nombre», «Categoría» y «Subcategoría» son obligatorios y usan los códigos o nombres de la hoja «Clasificación». La latitud y la longitud son opcionales, pero van juntas: la aplicación no busca coordenadas a partir de la dirección.
3. Escribir el {guilabel}`Conjunto de datos`, elegir la planilla en {guilabel}`Archivo` o con {guilabel}`Desde archivos de Nextcloud`, y pulsar {guilabel}`Revisar planilla`.
4. La pantalla {guilabel}`Revisar antes de importar` no guarda nada: cuenta los activos nuevos, las actualizaciones y las filas con errores, y muestra cada fila.
5. Para corregir una fila con una clasificación desconocida, elegir la categoría y la subcategoría en {guilabel}`Corregir clasificación de fila …` y pulsar {guilabel}`Aplicar clasificación`. La fila corregida queda sin marcar; las filas que no cambiaron conservan su elección.
6. Marcar las filas que se importan. Al abrir esa pantalla quedan marcadas las filas válidas; {guilabel}`Seleccionar válidos` vuelve a esa elección y {guilabel}`Omitir todos` desmarca todas.
7. Pulsar {guilabel}`Confirmar importación`.

Una celda opcional vacía conserva el dato guardado.
Para borrar un dato de un activo que se actualiza, se abre {guilabel}`Ver cambios y campos opcionales` en su fila y se marca el campo en {guilabel}`Borrar información existente (opcional)`.
Una fila que falta en la planilla no retira ningún activo.

Para actualizar activos existentes, primero se exportan en ODS, como indica «Exportación de datos», y se conservan las columnas «ID (no modificar)» y «Revisión (no modificar)»: identifican cada activo, y la fila de un activo que cambió después de la exportación queda con error y no se importa.
Un activo nuevo deja ambas celdas vacías.
Una fila de sector lleva las columnas «Población inscrita» y «Al», sin latitud ni longitud: solo actualiza un sector exportado, con su ID, y no cambia su forma.
Una exportación ODS sin datos de contacto se puede volver a importar sin perderlos, porque sus celdas vacías conservan los contactos guardados.
Un cambio hecho con la planilla cuenta como una edición local: conserva la procedencia del activo, y una nueva importación de su origen no lo sobrescribe.
Una importación confirmada se deshace con {guilabel}`Deshacer`, en {guilabel}`Importaciones recientes` del mismo diálogo.

El diálogo, la pantalla de revisión y la plantilla están en el código de Territorio: [`ImportDialog.vue`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/src/components/ImportDialog.vue), [`OdsReview.vue`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/src/components/OdsReview.vue), [`odsReview.js`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/src/odsReview.js), [`OdsAssets.php`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Service/OdsAssets.php) y [`OdsImportService.php`](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/lib/Service/OdsImportService.php); sus reglas, en el [ADR 0024](https://github.com/APS-Conecta/territorio/blob/5cdacbb36f3fe2bafa055ad0044088232009cdd6/docs/adr/0024-ods-imports-are-reviewed-registry-edits.md).

### Exportación de datos

1. Dejar en pantalla el conjunto requerido: las capas, el sector y lo escrito en el cuadro de búsqueda, o los filtros de {guilabel}`Análisis`.
2. Pulsar {guilabel}`Más` y {guilabel}`Exportar`, o {guilabel}`Exportar` en {guilabel}`Análisis`.
3. Elegir el {guilabel}`Formato`.
4. Si se necesitan nombres, teléfonos o correos de personas, activar {guilabel}`Incluir datos de contacto`.
5. Pulsar {guilabel}`Exportar` e ingresar la contraseña de la cuenta cuando el sistema la pida.

| Formato | Contenido |
|---|---|
| ODS | Planilla editable de lugares, incluidos los que aún no tienen ubicación, y de sectores: conserva los ID para actualizarlos al volver a importarla. La exportación se rechaza si la selección incluye rutas u otras áreas, como las unidades vecinales y las áreas personalizadas: en ese caso, usar GeoJSON. |
| GeoJSON | Completo: se puede volver a importar. |
| CSV | Para planilla de cálculo: sirve para leer, ordenar e imprimir, y no vuelve a importarse. |
| KML | Solo nombre y ubicación, para Google Earth. |
| KMZ | El KML comprimido. |

Un GeoJSON que se piensa volver a importar se exporta con datos de contacto: sin ellos, el archivo queda marcado como parcial y la importación lo rechaza.
Una exportación con datos de contacto pide la contraseña y queda registrada: quién exportó, cuándo, en qué formato y cuántos registros.
La administración consulta ese registro en la sección {guilabel}`Territorio` de las configuraciones de administración.

## Verificación

- Las unidades vecinales y los establecimientos de salud de la comuna aparecen en el registro después de la carga inicial. Si faltan, solicitar la revisión de la carga según {doc}`/administracion/aio`.
- El registro guardado aparece en el mapa y en la lista cuando tiene coordenadas dentro de la vista; {guilabel}`Deshacer` lo retira.
- El {guilabel}`Historial` de un registro muestra quién hizo cada cambio y cuándo.
- Un sector dibujado con {guilabel}`Área` se guarda con su color, y los lugares que contiene muestran ese sector.
- {guilabel}`Imprimir` produce una hoja con la leyenda, la escala, el norte y la fecha.
- Los cambios de otras personas aparecen en el mapa en pocos segundos.

## Problemas frecuentes

- **«No se pudo cargar el fondo de mapa. El mapa sigue disponible…»**: el navegador no llegó a las teselas de OpenStreetMap, por falta de internet o por un filtro de la red. Los registros siguen operativos sobre un fondo liso; {guilabel}`Ocultar` cierra el aviso, y la administración puede revisar la conexión según {doc}`/administracion/mapas-base`.
- **El mapa muestra una imagen de «acceso bloqueado» y ningún aviso**: OpenStreetMap bloqueó el servicio y la aplicación no puede detectarlo. Informar a la administración: lo corrige una versión nueva de Territorio, y {doc}`/administracion/mapas-base` explica el caso.
- **«No hay calles cargadas en este mapa.»**: las vías de la comuna no han sido importadas; la búsqueda de calles y el ajuste del dibujo a ellas esperan esa carga.
- **«No tenemos permiso para usar tu ubicación…»**: conceder el permiso de ubicación en el navegador y volver a pulsar {guilabel}`¿Dónde estoy?`.
- **«No se puede quitar «…»»**: la aplicación rechaza quitar una categoría o subcategoría mientras tenga registros, y cuenta también los que se retiraron. Primero se reclasifican: los de una categoría se ven dejándola como única capa visible en {guilabel}`Capas`; los de una subcategoría, dejando visible su categoría y ordenando {guilabel}`Tabla` por {guilabel}`Subcategoría`. La división territorial no se puede quitar nunca.
