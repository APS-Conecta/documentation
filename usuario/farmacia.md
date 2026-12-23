---
tipo: guia
audiencia: usuario
apps: [farmacia]
resumen: "Consultar la lista de medicamentos del CESFAM en Farmacia y, para farmacia, mantenerla, completar unidades e importar o exportar la planilla CSV."
---
# Farmacia

## Objetivo

Farmacia es el vademécum digital del CESFAM: la lista de medicamentos que el centro receta y despacha, con su cobertura (GES, canales de abastece) y su seguridad clínica (categoría FDA en embarazo, ajuste renal, riesgo colinérgico en adulto mayor). No contiene información de pacientes y no gestiona stock ni vencimientos.

APS Conecta Gestión ofrece Farmacia como aplicación opcional: se instala solo cuando el operador la marca en «Aplicaciones opcionales» y queda habilitada para todas las cuentas, de modo que todo el equipo consulta la misma lista. Editan y exportan solo los integrantes de los grupos `role-jefe-farmacia` (Jefe/a de Farmacia) y `role-quimico-farmaceutico` (Químico/a Farmacéutico/a) y los administradores de la plataforma. Los demás, TENS de Farmacia incluidos, leen. Los grupos de cargo los crea la suite. La aplicación llega con 16 categorías terapéuticas y sin canales de abastece: cada CESFAM declara los suyos.

## Requisitos

- Una cuenta en la plataforma del establecimiento. Para leer no se necesita grupo ni rol.
- Para editar, importar o exportar, pertenecer a uno de los dos grupos de cargo de farmacia o ser administrador.
- Para importar, un archivo CSV con una fila de encabezado que tenga la columna «Código», de 8 MB como máximo.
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
| {guilabel}`Ajuste renal (ERC)` (Seguridad) | «Requiere ajuste» y «Sin dato». |
| {guilabel}`Adulto mayor` (Seguridad) | «Riesgo colinérgico». |

Cada opción dice cuántos medicamentos tiene, se elige una por desplegable y los desplegables se combinan. Sobre la lista, una línea dice en palabras qué se está filtrando y {guilabel}`Limpiar filtros` lo deshace. Al elegir un nivel de embarazo o de ajuste renal, un botón dice cuántos medicamentos no tienen ese dato y los muestra al presionarlo. Un dato vacío significa «sin dato», no que el medicamento sea seguro.

La lista se ve como {guilabel}`Tabla` o como {guilabel}`Tarjetas`, y en un teléfono siempre como tarjetas. La tabla muestra medicamento (fármaco y concentración, presentación y código), indicación y dosis, embarazo, ajuste renal, GES, abastece y comentarios; si falta ancho, oculta primero GES y Abastece, y después Comentarios e Indicación y dosis. Los títulos {guilabel}`Medicamento`, {guilabel}`Embarazo` y {guilabel}`GES` ordenan la lista.

La ficha es de solo lectura y empieza por la seguridad: embarazo y ajuste renal (con «Sin dato» si faltan) y riesgo en adulto mayor. Después muestra los datos que estén completos: uso clínico, comentarios de farmacia, cobertura, identificación y, al final, la fecha del último cambio y, si se conoce, quién lo hizo. Un medicamento que la farmacia no puede entregar lleva la marca «Sin disponibilidad», con la fecha desde la que rige en la ficha.

### Agregar un medicamento

Quien edita ve un menú a la izquierda; en una pantalla angosta se abre con {guilabel}`Menú`.

1. Presionar {guilabel}`Agregar medicamento`.
2. Completar {guilabel}`Producto (obligatorio)`, {guilabel}`Código (obligatorio)` y {guilabel}`Categoría terapéutica (obligatoria)`, y lo demás que se conozca.
3. Presionar {guilabel}`Guardar`.

| Sección | Campos |
|---|---|
| Identificación | {guilabel}`Fármaco (DCI)`, {guilabel}`Concentración`, {guilabel}`Unidad`, {guilabel}`Presentación`, {guilabel}`Producto (obligatorio)`, {guilabel}`Código (obligatorio)`, {guilabel}`Categoría terapéutica (obligatoria)` |
| Seguridad | {guilabel}`Categoría FDA en embarazo`, {guilabel}`Ajuste renal (ERC)`, {guilabel}`Riesgo colinérgico en adulto mayor` |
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

El aviso «… se retiró.» ofrece {guilabel}`Deshacer`. En la versión 0.15.0 el menú izquierdo queda encima de ese aviso y no deja presionarlo con el ratón; se puede llegar a él con el teclado (tecla Tab e Intro) o restaurar el medicamento así:

1. Escribir su nombre o su código en {guilabel}`Buscar`: quien edita ve «… está retirado.» bajo los resultados.
2. Presionar {guilabel}`Ver ficha`.
3. Presionar {guilabel}`Restaurar`.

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

Cada palabra dice cuántos medicamentos la usan, y no se puede quitar mientras la use alguno, retirados incluidos. Los nombres no pueden quedar vacíos, ni pasar de 128 caracteres, ni contener «|». Un nombre que coincide, sin contar acentos, mayúsculas ni signos, con el de otra palabra o con el nombre con que esa palabra se creó se rechaza con «Ya existe una categoría con ese nombre.» o «Ya existe un canal con ese nombre.». Renombrar cambia solo el nombre visible: la palabra conserva el identificador interno que se derivó del nombre con que se creó. Una planilla que traiga ese nombre original la sigue reconociendo; una planilla exportada después del cambio trae el nombre nuevo, y si este difiere del original en algo más que acentos, mayúsculas o signos, la revisión pide decidir esa palabra.

### Importar una planilla

1. Presionar {guilabel}`Importar planilla` en el menú izquierdo.
2. Elegir el archivo CSV en {guilabel}`Archivo`.
3. Presionar {guilabel}`Revisar`.
4. Leer el resumen del lote y el veredicto de cada fila.
5. Marcar {guilabel}`Solo filas que esperan una decisión`, si el resumen indica filas pendientes.
6. Presionar {guilabel}`Resolver` en una fila pendiente.
7. Elegir la {guilabel}`Categoría terapéutica` o los canales de {guilabel}`Abastece` que corresponden.
8. Presionar {guilabel}`Resolver` para guardar la decisión.
9. Repetir los pasos 6 a 8 hasta que ninguna fila espere una decisión.
10. Presionar {guilabel}`Aplicar`.

Revisar no escribe nada: la aplicación estudia cada fila por separado y muestra el lote («Lote #N en revisión») con su resumen y el veredicto de cada fila. {guilabel}`Aplicar` se habilita cuando ninguna fila espera una decisión, y escribe el lote completo en una sola operación: o entra todo lo revisado, o no entra nada. {guilabel}`Descartar` cierra el lote sin escribir nada.

| Veredicto | Significado |
|---|---|
| crear | Ningún medicamento tiene ese código: la fila crea uno nuevo. |
| actualizar | Un medicamento activo tiene ese código y la fila lo cambia. |
| sin cambios | Un medicamento activo tiene ese código y la fila dice lo mismo que él. |
| omitido | El medicamento con ese código está retirado: la importación no lo toca. |
| duplicado | La planilla repite un código; la nota indica en qué línea apareció primero. |
| con problemas | Una celda no se pudo leer; la nota dice cuál. La fila no entra y no impide que entren las demás. |

La planilla sigue estas reglas:

- **Columnas.** Se leen Código, Producto, Fármaco (DCI), Mg, Unidad, Presentación, Categoría, Trazador, GES, Restricciones, Abastece, Programa, Indicación, Dosificación, Precauciones, Observaciones (o «Comentarios»), Riesgo colinérgico AM, FDA embarazo y Ajuste renal; las demás se ignoran. Los encabezados se reconocen sin importar acentos ni mayúsculas.
- **Columnas ausentes.** Una columna que el archivo no trae deja ese dato del medicamento como estaba: una planilla con tres columnas actualiza solo esas tres.
- **Unidades.** Si la celda «Mg» trae una unidad conocida («500 mg»), se separa en valor y unidad. Un valor sin unidad entra y queda marcado «falta la unidad». Un valor que cambia sin unidad descarta la unidad guardada.
- **Separadores.** Las columnas van separadas por punto y coma o por coma. Las celdas con varios valores (GES, restricciones, abastece) van unidas con «|».
- **Valores.** Trazador y Riesgo colinérgico AM aceptan Sí o No; FDA embarazo acepta A, B, C, D, X o la celda vacía, que significa sin dato.
- **Palabras desconocidas.** Si la planilla nombra una categoría o un canal que no existe, la fila queda esperando una decisión. Si la palabra misma falta, cerrar el diálogo con {guilabel}`Cerrar` (el lote sigue en revisión), declararla en {guilabel}`Categorías` o {guilabel}`Canales de abastece` y volver a abrir el lote desde {guilabel}`Lotes recientes`. Al resolver los canales, no marcar ninguno deja el medicamento sin canal.

Un lote en revisión sobrevive al cierre de la página: {guilabel}`Lotes recientes` lo reabre con las decisiones ya tomadas. Un lote aplicado ofrece {guilabel}`Deshacer`: lo que la importación creó se retira y lo que actualizó vuelve a como estaba, salvo los medicamentos que alguien editó después de aplicar, que se conservan. Un deshacer no se puede deshacer; la salida es importar la planilla de nuevo.

### Exportar la planilla

1. Presionar {guilabel}`Exportar planilla` en el menú izquierdo.
2. Leer lo que lleva el archivo.
3. Presionar {guilabel}`Descargar`.

El archivo `farmacia-AAAA-MM-DD.csv` lleva todos los medicamentos activos, con todas las columnas y separado por punto y coma, listo para abrir en Excel o LibreOffice. Los retirados no van. {guilabel}`Cancelar` cierra el diálogo sin descargar. El archivo se puede reimportar: la revisión lo recibe fila por fila como cualquier planilla. Una celda que empieza con «=», «+», «-» o «@» sale con un apóstrofo delante, para que la hoja de cálculo no la ejecute como fórmula; la importación quita ese apóstrofo.

### Importar sin el navegador

La línea de comandos importa la misma planilla por el mismo camino que la pantalla {guilabel}`Importar planilla`, sin abrir el navegador. La ejecuta quien administra la instalación, desde el servidor.

1. Ejecutar el comando con la ruta del archivo y el nombre de quien lo corre:

   ```text
   occ farmacia:import /ruta/a/la/planilla.csv --actor="quien la corre"
   ```

2. Leer el número de lote («Lote #N») que informa el comando.
3. Abrir la aplicación {guilabel}`Farmacia`, presionar {guilabel}`Importar planilla` y abrir el lote desde {guilabel}`Lotes recientes`.
4. Revisar las filas, tomar las decisiones pendientes y presionar {guilabel}`Aplicar`.

Sin `--apply`, el archivo queda en revisión y las decisiones se toman en la aplicación. Con `--apply`, el lote se aplica de inmediato, pero solo si ninguna fila espera una decisión; si alguna la espera, el comando rechaza `--apply` y deja el lote en revisión. `--actor` registra quién corrió la importación y, si se omite, vale «occ». Las reglas del lote son las mismas que en la pantalla.

## Verificación

- Después de {guilabel}`Guardar`, la ficha termina con «Actualizado el …» con la fecha y el nombre de la cuenta.
- Un medicamento retirado aparece bajo los resultados al buscarlo, para quien edita.
- Después de {guilabel}`Aplicar`, la página se recarga con la lista al día, y {guilabel}`Lotes recientes` muestra el lote como «aplicado».
- Después de {guilabel}`Deshacer` un lote, el diálogo sigue abierto y {guilabel}`Lotes recientes` muestra un lote nuevo que «deshace el lote #N», con cuántos medicamentos deshizo («N deshechos») y, si dejó alguno como estaba, cuántos y por qué. Al cerrar el diálogo, la página se recarga.
- Después de importar con `occ farmacia:import`, {guilabel}`Lotes recientes` muestra el lote con el número que informó el comando.
- Después de {guilabel}`Descargar`, el navegador guarda el archivo `farmacia-AAAA-MM-DD.csv` con la fecha del día.

## Problemas frecuentes

| Mensaje o síntoma | Qué hacer |
|---|---|
| «No se pudieron cargar los datos de la aplicación…» | Recargar la página; si persiste, avisar a la administración de la plataforma. |
| No aparece el menú izquierdo ni el botón {guilabel}`Editar` | La cuenta solo lee. Pedir a la administración que la agregue a `role-jefe-farmacia` o `role-quimico-farmaceutico` si corresponde. |
| «Todavía no hay medicamentos» | La lista está vacía: importar la planilla o agregar el primer medicamento. |
| «Nada coincide con lo que buscas» | Probar con menos palabras o quitar un filtro. |
| «Escribe la concentración o borra la unidad.» o «Elige la unidad.» | Completar los dos campos o dejar ambos vacíos. |
| {guilabel}`Aplicar` no se habilita | Hay filas que esperan una decisión de vocabulario. Marcar {guilabel}`Solo filas que esperan una decisión` y resolverlas. |
| «El archivo supera los 8 MB.» | Elegir un archivo más pequeño. |
| «La primera fila debe ser el encabezado y no tiene una columna «Código». …» | Agregar la columna Código a la fila de encabezado. |
| {guilabel}`Quitar` no se habilita en una categoría o un canal («Está en uso») | Reclasificar los medicamentos que usan esa palabra, o quitarles el canal. Los retirados también cuentan. |
| La lista no muestra el cambio de un colega | Al volver a la ventana de Farmacia después de usar otra, la página se recarga sola, salvo que haya una ficha, una página de configuración o un diálogo abierto. |
| Un mensaje de error rojo | El mensaje dice qué falló. Corregir lo que nombra y repetir la acción; si se repite, avisar a la administración de la plataforma. |
