---
tipo: guia
audiencia: usuario
apps: [farmacia]
resumen: "Consultar e imprimir la lista de medicamentos del CESFAM y, para farmacia, mantenerla, importarla y exportarla."
---
# Farmacia

## Objetivo

Farmacia es el vademécum digital del CESFAM: la lista de medicamentos que el centro receta y despacha, con su cobertura (GES, canales de abastece) y su seguridad clínica (categoría FDA en embarazo, nivel de lactancia, ajuste renal, riesgo colinérgico en adulto mayor). No contiene información de pacientes y no gestiona stock ni vencimientos.

APS Conecta Gestión ofrece Farmacia como aplicación opcional: se instala solo cuando el operador la marca en «Aplicaciones opcionales» y queda habilitada para todas las cuentas, de modo que todo el equipo consulta la misma lista. Editan y exportan solo los integrantes de los grupos `role-jefe-farmacia` (Jefe/a de Farmacia) y `role-quimico-farmaceutico` (Químico/a Farmacéutico/a) y los administradores de la plataforma. Los demás, TENS de Farmacia incluidos, leen. Los grupos de cargo los crea la suite. La aplicación llega con 16 categorías terapéuticas y sin canales de abastece: cada CESFAM declara los suyos.

## Requisitos

- Una cuenta en la plataforma del establecimiento. Para leer no se necesita grupo ni rol.
- Para editar, importar o exportar, pertenecer a uno de los dos grupos de cargo de farmacia o ser administrador.
- Para importar, un archivo Excel (.xlsx) o CSV con una fila de encabezado que tenga la columna «Código», de 8 MB como máximo.
- Para importar sin el navegador, acceso a la línea de comandos `occ` de la instalación.

## Pasos

### Consultar la lista

1. Abrir la aplicación {guilabel}`Farmacia`.
2. Escribir en {guilabel}`Buscar` parte del producto, del fármaco (DCI), del código, de la categoría, de la indicación o del programa. La búsqueda no distingue acentos ni mayúsculas.
3. Elegir en la franja superior lo que se quiere filtrar. En un teléfono, presionar primero {guilabel}`Filtros`.
4. Presionar un medicamento para abrir su ficha a la derecha.

| Desplegable | Opciones |
|---|---|
| {guilabel}`Categoría` | Las categorías terapéuticas. |
| {guilabel}`Seguimiento` | {guilabel}`GES`, {guilabel}`Trazadores` y {guilabel}`Sin disponibilidad`. |
| {guilabel}`Abastece` | Los canales de abastece. |
| {guilabel}`Programa` | Los programas escritos en los medicamentos. |
| {guilabel}`Embarazo` (Seguridad) | X, D, C, B y A, cada una con su significado, y «Sin dato». |
| {guilabel}`Lactancia` (Seguridad) | Los niveles de lactancia del establecimiento y «Sin dato». |
| {guilabel}`Ajuste renal (ERC)` (Seguridad) | «Requiere ajuste» y «Sin dato». |
| {guilabel}`Adulto mayor` (Seguridad) | «Riesgo colinérgico». |

Cada opción dice cuántos medicamentos tiene, se elige una por desplegable y los desplegables se combinan. Sobre la lista, una línea dice en palabras qué se está filtrando y {guilabel}`Limpiar filtros` lo deshace. Al elegir un nivel de embarazo, de lactancia o de ajuste renal, un botón dice cuántos medicamentos no tienen ese dato y los muestra al presionarlo. Un dato vacío significa «sin dato», no que el medicamento sea seguro.

La lista se ve como {guilabel}`Tabla` o como {guilabel}`Tarjetas`, y en un teléfono, o cuando no cabe la tabla (por ejemplo, con la ficha abierta en una pantalla angosta), siempre como tarjetas. La tabla muestra medicamento (fármaco y concentración, presentación y código), indicación y dosis, embarazo, lactancia, ajuste renal, GES, abastece y comentarios; si falta ancho, oculta primero GES y Abastece, y después Comentarios e Indicación y dosis. Los títulos {guilabel}`Medicamento`, {guilabel}`Embarazo`, {guilabel}`Lactancia` y {guilabel}`GES` ordenan la lista; en Embarazo y en Lactancia, de mayor a menor riesgo.

La ficha es de solo lectura y empieza por la seguridad: embarazo y lactancia, cada uno con su nota; ajuste renal (los tres con «Sin dato» si faltan) y riesgo en adulto mayor. «Lactancia» dice «Sin dato» hasta que farmacia lo complete: la aplicación no trae datos de lactancia ni de embarazo. Después muestra los datos que estén completos: uso clínico, comentarios de farmacia, cobertura, identificación y, al final, la fecha del último cambio y, si se conoce, quién lo hizo. Un medicamento que la farmacia no puede entregar lleva la marca «Sin disponibilidad», con la fecha desde la que rige en la ficha.

### Imprimir la lista

Cualquier cuenta puede imprimir.

1. Filtrar o buscar lo que se quiere llevar al papel.
2. Presionar {guilabel}`Imprimir` en la franja superior.
3. Elegir el {guilabel}`Diseño` y el {guilabel}`Tamaño de hoja`: {guilabel}`Carta` (21,6 × 27,9 cm, el inicial) u {guilabel}`Oficio` (21,6 × 33 cm).
4. Revisar en la vista previa las hojas y cuántas salen.
5. Presionar {guilabel}`Imprimir` en el diálogo para abrir la impresión del navegador.

| Diseño | Qué imprime | Hoja |
|---|---|---|
| {guilabel}`Tabla completa` | Todas las columnas; se omite una sin datos en lo elegido, salvo las de embarazo, lactancia y ajuste renal. | Horizontal |
| {guilabel}`Tarjetas` | Lo esencial, en dos columnas. | Vertical |
| {guilabel}`Fichas completas` | Todos los datos completos de cada medicamento. | Vertical |

Se imprime lo que está filtrado, agrupado por categoría. Cada hoja lleva el nombre del establecimiento, los filtros activos, la fecha, «Hoja 1 de N» y el significado de las letras de embarazo. Un medicamento no se corta entre hojas, salvo que ocupe más de una.

### Agregar un medicamento

Quien edita ve un menú a la izquierda; en una pantalla angosta se abre con {guilabel}`Menú`.

1. Presionar {guilabel}`Agregar medicamento`.
2. Completar {guilabel}`Producto (obligatorio)`, {guilabel}`Código (obligatorio)` y {guilabel}`Categoría terapéutica (obligatoria)`, y lo demás que se conozca.
3. Presionar {guilabel}`Guardar`.

| Sección | Campos |
|---|---|
| Identificación | {guilabel}`Fármaco (DCI)`, {guilabel}`Concentración`, {guilabel}`Unidad`, {guilabel}`Presentación`, {guilabel}`Producto (obligatorio)`, {guilabel}`Código (obligatorio)`, {guilabel}`Categoría terapéutica (obligatoria)` |
| Seguridad | {guilabel}`Categoría FDA en embarazo`, {guilabel}`Nota de embarazo`, {guilabel}`Lactancia`, {guilabel}`Nota de lactancia`, {guilabel}`Ajuste renal (ERC)`, {guilabel}`Riesgo colinérgico en adulto mayor` |
| Uso clínico | {guilabel}`Indicación`, {guilabel}`Dosificación`, {guilabel}`Precauciones`, {guilabel}`Restricciones, una por línea` |
| Comentarios de farmacia | {guilabel}`Comentarios`, que todos leen en la lista |
| Cobertura | {guilabel}`Números GES, separados por coma`, {guilabel}`Programa`, {guilabel}`Abastece`, {guilabel}`Trazador (uso monitorio / epidemiológico)` |

El código es la identidad del registro: dos medicamentos no pueden compartirlo. Los errores aparecen junto al campo. Si hay otro medicamento activo con el mismo fármaco, concentración y presentación, el formulario lo nombra con su código y aun así deja guardar.

**Concentración y unidad.** La concentración es el valor tal como se escribe («500», «875/125») y la unidad se elige en {guilabel}`Unidad`, agrupada por tipo, o se escribe si falta. Van juntas: con una sin la otra no se puede guardar, y ambas vacías son válidas. «µg» se guarda como «mcg», «cc» como «mL» y una «U» sola se rechaza: se escribe «UI». No se convierte entre unidades. {guilabel}`Presentación` sugiere las formas farmacéuticas del ISP y las ya usadas, acepta otro texto y propone «comprimido» a quien escribe «tableta», «gragea» o «pastilla».

### Editar un medicamento

1. Abrir la ficha y presionar {guilabel}`Editar`.
2. Cambiar los campos.
3. Presionar {guilabel}`Guardar`.

Si hay cambios sin guardar, {guilabel}`Cancelar` o salir del formulario pregunta entre {guilabel}`Descartar cambios` y {guilabel}`Seguir editando`.

### Marcar «Sin disponibilidad»

1. Abrir la ficha.
2. Presionar {guilabel}`Marcar sin disponibilidad`.

{guilabel}`Marcar disponible` quita la marca. Es una marca, no un inventario: no viaja en la planilla y una importación no la cambia.

### Retirar y restaurar

1. Abrir la ficha y presionar {guilabel}`Retirar`.
2. Leer el aviso «Sale de la lista, pero conserva sus datos y se puede restaurar.».
3. Presionar {guilabel}`Retirar` otra vez.

El aviso «… se retiró.» ofrece {guilabel}`Deshacer`. Sin ese aviso, se restaura así:

1. Escribir su nombre o su código en {guilabel}`Buscar`: quien edita ve «… está retirado.» bajo los resultados.
2. Presionar {guilabel}`Ver ficha`.
3. Presionar {guilabel}`Restaurar`.

También se retira y se restaura desde la revisión de una planilla.

Un medicamento retirado sale de la lista y de la planilla exportada, conserva todos sus datos y quien solo lee no lo ve.

### Completar las unidades que faltan

Los medicamentos con concentración y sin unidad, como los de una planilla antigua, muestran «(falta la unidad)». Mientras quede alguno, el menú muestra {guilabel}`Falta la unidad` bajo «Por completar».

1. Presionar {guilabel}`Falta la unidad`.
2. Elegir la unidad en la fila de cada medicamento, o marcar varios, elegirla en {guilabel}`Unidad para los marcados` y presionar {guilabel}`Asignar a los marcados`.

Ninguna unidad se supone ni se convierte.

### Mantener los trazadores

1. Presionar {guilabel}`Trazadores` bajo «Configuración», o {guilabel}`Administrar trazadores` con el filtro {guilabel}`Trazadores` puesto.
2. Elegir un medicamento en {guilabel}`Medicamento para agregar como trazador` y presionar {guilabel}`Agregar`.

{guilabel}`Quitar` lo saca de los trazadores.

### Mantener las categorías y los canales

1. Presionar {guilabel}`Categorías` o {guilabel}`Canales de abastece` bajo «Configuración».
2. Escribir el nombre en {guilabel}`Nueva categoría` o en {guilabel}`Nuevo canal` y presionar {guilabel}`Agregar`.

Para renombrar, presionar el nombre, escribir el nuevo y presionar {guilabel}`Guardar`. Para quitar, presionar {guilabel}`Quitar` y confirmar con {guilabel}`Quitar`.

Cada palabra dice cuántos medicamentos la usan, y no se puede quitar mientras la use alguno, retirados incluidos. Los nombres no pueden quedar vacíos, ni pasar de 128 caracteres, ni contener «|». Un nombre que coincide, sin contar acentos, mayúsculas ni signos, con el de otra palabra o con el nombre con que esa palabra se creó se rechaza con «Ya existe una categoría con ese nombre.» o «Ya existe un canal con ese nombre.». Renombrar cambia solo el nombre visible: la palabra conserva el identificador interno que se derivó del nombre con que se creó. Una planilla que traiga ese nombre original la sigue reconociendo; una planilla exportada después del cambio trae el nombre nuevo, y si este difiere del original en algo más que acentos, mayúsculas o signos, la fila queda con problemas en la revisión.

### Mantener los niveles de lactancia

1. Presionar {guilabel}`Niveles de lactancia` bajo «Configuración».
2. Para agregar, escribir el nombre en {guilabel}`Nuevo nivel` y presionar {guilabel}`Agregar`.
3. Para renombrar, presionar el nombre, escribir el nuevo y presionar {guilabel}`Guardar`.
4. Para cambiar el color, elegirlo en la lista de la fila: {guilabel}`Rojo`, {guilabel}`Naranja`, {guilabel}`Verde` o {guilabel}`Gris`.
5. Para ordenar, presionar {guilabel}`↑` o {guilabel}`↓`: la lista va de mayor a menor riesgo y ese es el orden del filtro, de la ficha y de la columna.
6. Para quitar, presionar {guilabel}`Quitar` y confirmar con {guilabel}`Quitar`.

La instalación trae «Evitar», «Precaución» y «Compatible». Renombrar un nivel lo cambia en todos los medicamentos, y un nivel en uso no se puede quitar. El embarazo usa las categorías FDA (A, B, C, D y X), que son fijas.

### Importar una planilla

1. Presionar {guilabel}`Importar planilla` en el menú izquierdo. Si hace falta un archivo en blanco, presionar {guilabel}`Descargar plantilla vacía`: es un Excel con todas las columnas y ninguna fila, con Código y «Mg» como texto.
2. Elegir el archivo Excel o CSV en {guilabel}`Archivo`.
3. Presionar {guilabel}`Revisar`.
4. Revisar cada grupo de filas y, en las que cambian, el valor anterior y el nuevo de cada campo.
5. Corregir las filas con problemas con {guilabel}`Corregir`: se abre el mismo formulario de un medicamento, con cada problema junto a su campo. Presionar {guilabel}`Guardar fila`. Si falta la categoría, el formulario ofrece crearla.
6. En {guilabel}`Están retirados`, marcar {guilabel}`Restaurar` en los que deben volver. Cada fila muestra lo que {guilabel}`Restaurar` cambiaría, antes → después, o el aviso «Hoy no cambia nada en este medicamento».
7. En {guilabel}`No vienen en la planilla`, marcar {guilabel}`Retirar` en los que deben salir de la lista.
8. Leer el resumen al pie y presionar {guilabel}`Aplicar`.

Revisar no escribe nada: la aplicación estudia cada fila por separado y muestra el lote («Lote #N en revisión») con sus filas en grupos, cada uno con su cantidad.

| Grupo | Qué contiene | Qué hace {guilabel}`Aplicar` |
|---|---|---|
| {guilabel}`Con problemas` | Una celda que no se puede leer, una categoría, un canal o un nivel de lactancia que no existe, o un código repetido. La nota de la fila dice cuál. | No entran; las demás sí. |
| {guilabel}`Nuevos` | Ningún medicamento tiene ese código. | Los crea. |
| {guilabel}`Cambian` | Un medicamento activo tiene ese código y la fila lo cambia. | Lo actualiza. |
| {guilabel}`Están retirados` | El medicamento con ese código está retirado. | Restaura solo los marcados, con los valores de la planilla. |
| {guilabel}`No vienen en la planilla` | Medicamentos activos que la planilla no trae. | Retira solo los marcados. |
| {guilabel}`Sin cambios` | La fila dice lo mismo que el medicamento. | Nada. |

Nada está marcado al principio. Un medicamento nuevo que tiene el mismo fármaco, concentración y presentación que otro activo lleva un aviso, y entra como cualquiera. En las filas nuevas y en las que cambian, {guilabel}`Editar` permite ajustar la fila antes de aplicar. {guilabel}`Aplicar` escribe todo en una sola operación y dice cuántas filas con problemas no entraron; si un medicamento marcado para retirar o restaurar cambió desde la revisión, o si hay marcados para retirar y otro medicamento pasó a faltar en la planilla, no aplica nada y el mensaje dice cuáles. Tampoco aplica nada si, después de la revisión, alguien editó un medicamento de {guilabel}`Cambian` o uno marcado en {guilabel}`Están retirados`: el mensaje dice cuál («… se editó») y la revisión vuelve a mostrar su antes → después. Si entretanto un medicamento de {guilabel}`Cambian` se retiró o su código ya no está en la lista, no se aplica nada y el mensaje dice la línea. Una revisión que quedó abierta en el navegador durante la actualización se recarga antes de {guilabel}`Aplicar`; después se abre el lote desde {guilabel}`Lotes recientes` y se marca de nuevo. {guilabel}`Descartar` cierra el lote sin escribir nada.

La planilla tiene estas columnas, las mismas de la plantilla y de la exportación:

| Columna | Qué lleva |
|---|---|
| Código | La identidad del medicamento. Obligatoria. |
| Producto | El nombre del producto. Obligatorio para un medicamento nuevo. |
| Fármaco (DCI) | El fármaco. |
| Mg | El valor de la concentración. |
| Unidad | La unidad de la concentración. |
| Presentación | La forma farmacéutica. |
| Categoría | El nombre de una categoría. Obligatoria para un medicamento nuevo. |
| Trazador | Sí o No. |
| GES | Números de problema GES, unidos con «\|». |
| Restricciones | Textos unidos con «\|». |
| Abastece | Nombres de canales, unidos con «\|». |
| Programa | El programa. |
| Indicación | Texto. |
| Dosificación | Texto. |
| Precauciones | Texto. |
| Observaciones | Los comentarios de farmacia. |
| Riesgo colinérgico AM | Sí o No. |
| FDA embarazo | A, B, C, D, X o vacía, que significa sin dato. |
| Embarazo nota | Texto. |
| Lactancia | El nombre de un nivel; se reconoce sin importar acentos ni mayúsculas. |
| Lactancia nota | Texto. |
| Ajuste renal | Texto. |

- **Encabezados.** Se reconocen sin importar acentos ni mayúsculas; las demás columnas se ignoran. «Comentarios» vale como «Observaciones», pero no las dos a la vez.
- **Columnas ausentes y celdas vacías.** Una columna que el archivo no trae deja ese dato como estaba; una celda vacía de una columna que sí trae lo borra, salvo en Código, Producto y Categoría, donde deja la fila en {guilabel}`Con problemas`.
- **Unidades.** Si la celda «Mg» trae una unidad conocida («500 mg»), se separa en valor y unidad. Un valor sin unidad entra y queda marcado «falta la unidad». Un valor que cambia sin unidad descarta la unidad guardada.
- **Separadores.** En CSV, las columnas van separadas por punto y coma o por coma.
- **Límites de un Excel.** Se lee solo la primera hoja. Una celda con error (#VALUE!, #REF!…) cuenta como vacía. Un valor de «Mg» como «3.125» puede ser 3,125 o 3125: la fila queda con problemas hasta que se escriba cuál es.

Un canal o un nivel de lactancia que falta se declara en «Configuración»; después se vuelve al lote desde {guilabel}`Lotes recientes` con {guilabel}`Revisar`, se abre la fila con {guilabel}`Corregir` y se presiona {guilabel}`Guardar fila`.

Un lote en revisión sobrevive al cierre de la página, con las correcciones guardadas. Un lote aplicado ofrece {guilabel}`Deshacer` en {guilabel}`Lotes recientes`: lo que creó se retira, lo que actualizó vuelve a como estaba, lo que retiró se restaura y lo que restauró se retira de nuevo. Lo que cambió después del lote se conserva, y el lote que deshace dice cuántos quedaron así («N deshechos · M sin deshacer: …»). Un deshacer no se puede deshacer; la salida es importar la planilla de nuevo.

### Exportar la planilla

1. Presionar {guilabel}`Exportar planilla` en el menú izquierdo.
2. Leer lo que lleva el archivo.
3. Presionar {guilabel}`Excel` o {guilabel}`CSV`.

El archivo `farmacia-AAAA-MM-DD.xlsx` o `.csv` lleva todos los medicamentos activos, con todas las columnas; el CSV va separado por punto y coma. Los retirados no van. {guilabel}`Cancelar` cierra el diálogo sin descargar. Ambos se pueden volver a importar y, sin cambios en el archivo, todas las filas quedan en {guilabel}`Sin cambios`. En el CSV, una celda que empieza con «=», «+», «-» o «@» sale con un apóstrofo delante, para que la hoja de cálculo no la ejecute como fórmula; la importación quita ese apóstrofo.

### Importar sin el navegador

La línea de comandos importa la misma planilla, Excel o CSV, con las mismas reglas que la pantalla {guilabel}`Importar planilla`, sin abrir el navegador. La ejecuta quien administra la instalación, desde el servidor.

1. Ejecutar el comando con la ruta del archivo y el nombre de quien lo corre:

   ```text
   occ farmacia:import /ruta/a/la/planilla.xlsx --actor="quien la corre"
   ```

2. Leer el número de lote («Lote #N») que informa el comando.
3. Abrir la aplicación {guilabel}`Farmacia`, presionar {guilabel}`Importar planilla` y abrir el lote desde {guilabel}`Lotes recientes`.
4. Revisar las filas y presionar {guilabel}`Aplicar`.

Sin `--apply`, el archivo queda en revisión. Con `--apply`, el lote se aplica de inmediato y las filas con problemas quedan fuera; el comando dice cuántas. El comando nunca retira ni restaura. `--actor` registra quién corrió la importación y, si se omite, vale «occ».

## Verificación

- Después de {guilabel}`Guardar`, la ficha termina con «Actualizado el …» con la fecha y el nombre de la cuenta.
- Un medicamento retirado aparece bajo los resultados al buscarlo, para quien edita.
- Después de {guilabel}`Aplicar`, la página dice «Lote aplicado.», la lista queda al día y {guilabel}`Lotes recientes` muestra el lote como «aplicado».
- Después de {guilabel}`Deshacer` un lote, {guilabel}`Lotes recientes` muestra un lote nuevo que «deshace el lote #N», con cuántos medicamentos deshizo («N deshechos») y, si dejó alguno como estaba, cuántos y por qué.
- Después de importar con `occ farmacia:import`, {guilabel}`Lotes recientes` muestra el lote con el número que informó el comando.
- Después de {guilabel}`Excel` o {guilabel}`CSV`, el navegador guarda el archivo `farmacia-AAAA-MM-DD` con la fecha del día.

## Problemas frecuentes

| Mensaje o síntoma | Qué hacer |
|---|---|
| «No se pudieron cargar los datos de la aplicación…» | Recargar la página; si persiste, avisar a la administración de la plataforma. |
| No aparece el menú izquierdo ni el botón {guilabel}`Editar` | La cuenta solo lee. Pedir a la administración que la agregue a `role-jefe-farmacia` o `role-quimico-farmaceutico` si corresponde. |
| «Todavía no hay medicamentos» | La lista está vacía: importar la planilla o agregar el primer medicamento. |
| «Nada coincide con lo que buscas» | Probar con menos palabras o quitar un filtro. |
| «Escribe la concentración o borra la unidad.» o «Elige la unidad.» | Completar los dos campos o dejar ambos vacíos. |
| {guilabel}`Aplicar` no se habilita («No hay nada que aplicar.») | Ninguna fila crea ni cambia un medicamento y no hay nada marcado. Corregir las filas con problemas o marcar lo que se quiera retirar o restaurar. |
| «El archivo supera los 8 MB.» | Elegir un archivo más pequeño. |
| «La primera fila debe ser el encabezado y no tiene una columna «Código». …» | Agregar la columna Código a la fila de encabezado. |
| {guilabel}`Quitar` no se habilita en una categoría o un canal («Está en uso») | Reclasificar los medicamentos que usan esa palabra, o quitarles el canal. Los retirados también cuentan. |
| La lista no muestra el cambio de un colega | Al volver a la ventana de Farmacia después de usar otra, la página se recarga sola, salvo que haya una ficha, la página de importación, una de configuración o un diálogo abierto. |
| Un mensaje de error rojo | El mensaje dice qué falló. Corregir lo que nombra y repetir la acción; si se repite, avisar a la administración de la plataforma. |
