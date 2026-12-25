---
tipo: guia
audiencia: usuario
apps: [farmacia]
resumen: "Buscar un medicamento, leer su ficha e imprimir la lista; y, para la farmacia, corregirla, importarla y exportarla."
perfil: Personal clínico y administrativo
version: Farmacia 0.17.1
---
# Farmacia

Farmacia es el vademécum de tu centro: la lista de medicamentos que receta y despacha, con su cobertura y su seguridad clínica.
No guarda datos de pacientes, stock ni vencimientos.

## Requisitos

- Una cuenta de la suite. Con ella puedes consultar e imprimir la lista.
- Para agregar, corregir, importar o exportar: un cargo que lo permita. {ref}`Quién puede hacer qué <permisos-farmacia>` dice cuáles.
- Que la administración haya activado la aplicación ({doc}`/administracion/farmacia`).

## Pasos

:::{figure} ../capturas/farmacia.png
:alt: La lista de Farmacia con cinco medicamentos inventados, el menú de la farmacia a la izquierda, el cuadro «Buscar», los filtros y las columnas de embarazo, lactancia y ajuste renal.

La lista como la ve la farmacia, con medicamentos inventados. Quien solo consulta no tiene el menú de la izquierda.
:::

### Buscar un medicamento

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Farmacia`.
3. Escribe en {guilabel}`Buscar` parte del nombre, del código, de la categoría, de la indicación o del programa.
4. Para acotar la lista, elige una opción en un filtro, como {guilabel}`Categoría` o {guilabel}`Embarazo`. En un teléfono, presiona antes {guilabel}`Filtros`.
5. Presiona {guilabel}`Limpiar filtros` para volver a la lista completa.

Los filtros se combinan, y sobre la lista se lee qué se está filtrando.
{guilabel}`Seguimiento` reúne {guilabel}`GES`, {guilabel}`Trazadores` y {guilabel}`Sin disponibilidad`.
Al filtrar por un dato de seguridad, un botón como «3 sin dato de embarazo: revísalos aparte» muestra los medicamentos que no lo tienen.

### Leer un medicamento

1. En la lista, lee la fila: nombre, indicación y dosis, embarazo, lactancia y ajuste renal.
2. Presiona la fila para abrir la ficha, con todos los datos.

**«Sin dato» no significa que el medicamento sea seguro:** la farmacia todavía no completa ese dato.
Al final de la ficha está la fecha del último cambio y quién lo hizo.

Para ordenar, presiona {guilabel}`Medicamento`, {guilabel}`Embarazo`, {guilabel}`Lactancia` o {guilabel}`GES`; embarazo y lactancia van de mayor a menor riesgo.
Si la pantalla es angosta, algunas columnas se ocultan: esos datos están en la ficha.
{guilabel}`Tarjetas` muestra cada medicamento en un recuadro.

### Imprimir la lista

:::{figure} ../capturas/farmacia-imprimir.png
:alt: El diálogo «Imprimir» con los tres diseños, los tamaños Carta y Oficio y la vista previa de una hoja con cinco medicamentos inventados.

{guilabel}`Imprimir`, con la vista previa.
:::

1. Busca o filtra lo que quieres llevar al papel.
2. Presiona {guilabel}`Imprimir`.
3. Elige el {guilabel}`Diseño`: {guilabel}`Tabla completa`, {guilabel}`Tarjetas` o {guilabel}`Fichas completas`.
4. Elige el {guilabel}`Tamaño de hoja`: {guilabel}`Carta` u {guilabel}`Oficio`.
5. Revisa en la vista previa cuántas hojas salen.
6. Presiona {guilabel}`Imprimir` en el diálogo. Se abre la impresión del navegador.

Cada hoja dice qué se filtró, la fecha y su número.

### Agregar un medicamento

Desde aquí, los pasos son para quien puede editar la lista.
En una pantalla angosta, abre el menú con {guilabel}`Menú`.

:::{figure} ../capturas/farmacia-formulario.png
:alt: El formulario «Agregar medicamento» a la derecha de la lista, con un medicamento inventado, su concentración, su unidad, su código y su categoría.

{guilabel}`Agregar medicamento`.
:::

1. Presiona {guilabel}`Agregar medicamento`.
2. Escribe el {guilabel}`Producto (obligatorio)`.
3. Escribe el {guilabel}`Código (obligatorio)`. Cada medicamento tiene el suyo.
4. Elige la {guilabel}`Categoría terapéutica (obligatoria)`.
5. Completa los demás datos que conozcas.
6. Presiona {guilabel}`Guardar`. Se abre la ficha.

{guilabel}`Concentración` y {guilabel}`Unidad` van juntas: escribe «500» y elige «mg».
Si la unidad no está en la lista, escríbela.
Si ya hay un medicamento igual, un aviso lo nombra; puedes guardar el tuyo si es otro producto.

### Corregir un medicamento

1. Presiona su fila.
2. Presiona {guilabel}`Editar`.
3. Cambia los datos.
4. Presiona {guilabel}`Guardar`.

Para salir sin guardar, presiona {guilabel}`Cancelar` y después {guilabel}`Descartar cambios`.
Un cambio guardado se corrige editando otra vez.

### Avisar que no hay disponibilidad

1. Abre la ficha.
2. Presiona {guilabel}`Marcar sin disponibilidad`. La lista muestra la marca, y la ficha, desde cuándo.

{guilabel}`Marcar disponible` la quita.
Una importación no cambia esta marca.

### Retirar un medicamento

1. Abre la ficha.
2. Presiona {guilabel}`Retirar`.
3. Presiona {guilabel}`Retirar` otra vez para confirmar.
4. Si te equivocaste, presiona {guilabel}`Deshacer` en el aviso «… se retiró.».

Un medicamento retirado sale de la lista y conserva sus datos.
Si el aviso ya no está, restáuralo así:

1. Escribe su nombre o su código en {guilabel}`Buscar`. Bajo la lista aparece «… está retirado.».
2. Presiona {guilabel}`Ver ficha`.
3. Presiona {guilabel}`Restaurar`.

(farmacia-importar)=
### Importar una planilla

Una planilla agrega y corrige muchos medicamentos a la vez.
Puede ser un Excel (`.xlsx`), del que se lee la primera hoja, o un CSV, de 8 MB como máximo.

:::{figure} ../capturas/farmacia-importar.png
:alt: «Importar planilla» con un lote en revisión: los seis grupos con su cantidad, un medicamento inventado con dos cambios, antes y después, y los botones «Descartar» y «Aplicar».

La revisión de una planilla inventada, en el grupo {guilabel}`Cambian`.
:::

1. Presiona {guilabel}`Importar planilla`.
2. Si partes de cero, presiona {guilabel}`Descargar plantilla vacía` y complétala.
3. Elige tu archivo en {guilabel}`Archivo`.
4. Presiona {guilabel}`Revisar`. Todavía no cambia nada en la lista.
5. Revisa cada grupo.
6. Lee el resumen, abajo.
7. Presiona {guilabel}`Aplicar`. Aparece «Lote aplicado.».

| Grupo | Qué hace {guilabel}`Aplicar` |
|---|---|
| {guilabel}`Con problemas` | Los deja fuera. La nota dice qué falla. |
| {guilabel}`Nuevos` | Los agrega. |
| {guilabel}`Cambian` | Los actualiza. Cada dato muestra el valor de antes y el nuevo. |
| {guilabel}`Están retirados` | Restaura solo los que marques con {guilabel}`Restaurar`. |
| {guilabel}`No vienen en la planilla` | Retira solo los que marques con {guilabel}`Retirar`. |
| {guilabel}`Sin cambios` | Nada. |

Para arreglar una fila de {guilabel}`Con problemas`:

1. Presiona {guilabel}`Corregir`.
2. Cambia el dato que señala el formulario. Si falta la categoría, puedes crearla ahí mismo.
3. Presiona {guilabel}`Guardar fila`.

{guilabel}`Descartar` cierra el lote sin cambiar la lista.
Si sales antes de aplicar, el lote queda en {guilabel}`Lotes recientes`: presiona {guilabel}`Revisar` para seguir.

Al preparar la planilla:

- La columna «Código» es obligatoria. Un medicamento nuevo necesita además «Producto» y «Categoría».
- Una columna que no viene deja ese dato como estaba; una celda vacía lo borra, salvo en «Código», «Producto» y «Categoría», donde la fila queda en {guilabel}`Con problemas`.
- «GES», «Restricciones» y «Abastece» aceptan varios valores, separados por «|».
- La concentración va en «Mg», y su unidad, en «Unidad». Sin unidad, el medicamento entra y queda en {guilabel}`Falta la unidad`.

### Deshacer una importación

1. Presiona {guilabel}`Importar planilla`.
2. En {guilabel}`Lotes recientes`, presiona {guilabel}`Deshacer` junto al lote.

Los medicamentos que el lote agregó quedan retirados, y los demás vuelven a como estaban.
Los que alguien cambió después, o cuya categoría o canal ya no existe, quedan como están.
En {guilabel}`Lotes recientes` se lee cuántos se deshicieron y cuántos no.
Este paso no se puede deshacer; para repetir los cambios, importa la planilla de nuevo.

### Exportar la planilla

1. Presiona {guilabel}`Exportar planilla`.
2. Presiona {guilabel}`Excel` o {guilabel}`CSV`.

El archivo lleva todos los medicamentos de la lista, sin los retirados y sin importar los filtros.
Puedes corregirlo e importarlo.

### Completar las unidades que faltan

{guilabel}`Falta la unidad` aparece en el menú, bajo «Por completar», mientras haya un medicamento con concentración y sin unidad.

1. Presiona {guilabel}`Falta la unidad`.
2. Elige la unidad en la fila del medicamento.

Para dar la misma unidad a varios:

1. Marca los medicamentos.
2. Elige la unidad en {guilabel}`Unidad para los marcados`.
3. Presiona {guilabel}`Asignar a los marcados`.

### Elegir los trazadores

1. Presiona {guilabel}`Trazadores`, bajo «Configuración».
2. Elige uno en {guilabel}`Medicamento para agregar como trazador`.
3. Presiona {guilabel}`Agregar`. {guilabel}`Quitar` lo saca.

### Cambiar categorías, canales y niveles de lactancia

La lista llega con 16 categorías y tres niveles de lactancia, y sin canales de abastece: agrega los de tu centro.

1. Presiona {guilabel}`Categorías`, {guilabel}`Niveles de lactancia` o {guilabel}`Canales de abastece`, bajo «Configuración».
2. Escribe el nombre en {guilabel}`Nueva categoría`, {guilabel}`Nuevo nivel` o {guilabel}`Nuevo canal`.
3. Presiona {guilabel}`Agregar`.

- **Cambiar un nombre:** presiónalo, escribe el nuevo y presiona {guilabel}`Guardar`. Cambia en todos los medicamentos.
- **Quitar:** presiona {guilabel}`Quitar` y confirma con {guilabel}`Quitar`. Solo se puede si ningún medicamento lo usa, tampoco uno retirado.
- **Ordenar los niveles de lactancia:** usa {guilabel}`↑` y {guilabel}`↓`; van de mayor a menor riesgo. El color se elige en la misma fila.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «No se pudieron cargar los datos de la aplicación. Recarga la página; si persiste, avisa al administrador.» | Recarga la página. Si sigue igual, avisa a quien administra la suite. |
| No aparece {guilabel}`Agregar medicamento` ni {guilabel}`Editar` | Tu cuenta solo consulta. Si trabajas en la farmacia, pide a la administración que revise tu cargo. |
| «Nada coincide con lo que buscas» | Prueba con menos palabras o presiona {guilabel}`Limpiar filtros`. |
| «El código «EJ001» ya existe.» | Usa otro código, o busca ese medicamento y corrígelo. Puede estar retirado. |
| «Elige la unidad.» o «Escribe la concentración o borra la unidad.» | Completa los dos datos o deja los dos vacíos. |
| «Escribe «UI»: una «U» sola se puede leer como un cero.» | Elige «UI» en {guilabel}`Unidad`. |
| «Este medicamento cambió después de que abriste el formulario y no se guardó nada. Copia lo que escribiste, recarga la página y vuelve a editarlo.» | Otra persona lo cambió mientras escribías. Haz lo que dice el mensaje. |
| «El archivo supera los 8 MB.» | Quita imágenes y hojas que sobren, o divide la planilla. |
| «La primera fila debe ser el encabezado y no tiene una columna «Código». …» | Pon los títulos en la primera fila, con «Código» entre ellos. |
| «el canal «…» no existe: decláralo en «Configuración»» | Agrega el canal en {guilabel}`Canales de abastece`. Vuelve al lote desde {guilabel}`Lotes recientes`, presiona {guilabel}`Corregir` y después {guilabel}`Guardar fila`. |
| ««3.125» puede ser 3,125 o 3125: escribe cuál es» | Presiona {guilabel}`Corregir` y escribe la concentración correcta. |
| «No hay nada que aplicar.» | La planilla no cambia la lista. Corrige las filas con problemas o marca lo que quieras retirar o restaurar. |
| «No se aplicó nada, porque la lista cambió desde la revisión: … Revisa el lote y vuelve a aplicar.» | Lee qué medicamento cambió, revisa el lote y presiona {guilabel}`Aplicar`. |
| {guilabel}`Quitar` no se puede presionar en una categoría, un nivel o un canal | Algún medicamento lo usa. Cámbialo en esos medicamentos, incluidos los retirados. |
| La lista no muestra el cambio de otra persona | Recarga la página. |
