---
tipo: guia
audiencia: usuario
apps: [estadistica]
resumen: "Ver el avance de las Metas Sanitarias, crear, llenar y corregir las planillas REM, imprimir el informe del mes y completar la configuración."
perfil: Personal clínico y administrativo
version: Estadística 0.7.0
---
# Estadística

Estadística lee las planillas REM de tu centro y calcula con ellas las Metas Sanitarias del año.
Llenas el formulario oficial del DEIS dentro de la suite, y el avance se actualiza solo.

## Requisitos

- Una cuenta de la suite.
- Que tu centro haya activado Estadística, que es opcional.
- Para llenar planillas: una jefatura, el cargo Encargado/a de Estadística (REM), administrar la suite, o un grupo elegido en {ref}`Planillas y permisos <estadistica-planillas-y-permisos>`.
- Para {guilabel}`Configuración`: una jefatura, el cargo Encargado/a de Estadística (REM), o administrar la suite.

Todo el personal ve el avance y las planillas ({ref}`Quién puede hacer qué <permisos-estadistica>`).
El REM lleva solo totales: no escribas nombres ni RUT de pacientes en una planilla.

## Pasos

### Ver cómo van las metas

:::{figure} ../capturas/estadistica.png
:alt: «Resumen» con 4 metas bajo la meta, 3 sobre la meta y 1 que espera un dato; cada meta con su barra, su porcentaje y las personas que faltan.

{guilabel}`Resumen`, con datos de ejemplo.
:::

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Estadística`. Se abre en {guilabel}`Resumen`.
3. Mira arriba cuántas metas están «bajo la meta» y «sobre la meta», y cuántas «esperan un dato».
4. Lee bajo cada meta cuántas personas faltan.
5. Haz clic en el nombre de una meta para ver su detalle.

En cada grupo aparece primero la meta más lejana.
La línea gris bajo el título dice hasta qué mes llegan los datos.
Más abajo, «Evolución» muestra cada meta mes a mes.

### Revisar una meta en detalle

:::{figure} ../capturas/estadistica-metas.png
:alt: «Metas Sanitarias» con la tabla de metas y, a la derecha, el panel de la Meta I en la pestaña «Avance», con 44 de 54 personas y el estado «No cumple».

{guilabel}`Metas Sanitarias` con el panel de una meta abierto, con datos de ejemplo.
:::

1. Presiona {guilabel}`Metas Sanitarias`.
2. Haz clic en el nombre de una meta. Su panel se abre a la derecha.
3. Lee en {guilabel}`Avance` el resultado y las personas que faltan.
4. Presiona {guilabel}`Por mes` para ver cada mes y si su cifra viene de tu planilla o del DEIS.
5. Presiona {guilabel}`Cálculo` para leer qué cuenta la meta y en qué hoja del REM.
6. Cierra el panel con la {guilabel}`×`.

«Cumple» quiere decir que el resultado llegó a la meta comprometida por el centro o, si no hay una escrita, a la meta nacional.
«Sin informar» no es 0: nadie ha escrito esa cifra.

### Crear la planilla de un mes

:::{figure} ../capturas/estadistica-planillas.png
:alt: «Planillas REM» de 2027: una fila por serie y una columna por mes, con planillas leídas, una en llenado, una rechazada y botones «Crear».

{guilabel}`Planillas REM`, con datos de ejemplo. El número del menú cuenta las rechazadas.
:::

1. Presiona {guilabel}`Planillas REM`.
2. Elige el año.
3. Presiona {guilabel}`Crear` en la fila de la serie y la columna del mes. El formulario oficial en blanco se abre en Euro-Office.

El archivo queda en Archivos con su nombre puesto, por ejemplo `REM / 2027 / Serie A / 2027-03 Serie A.xlsm`.
No le cambies el nombre: empieza con el año y el mes de la planilla.
Si alguien ya creó la de ese mes, se abre la misma y no se borra nada.

Si un mes dice {guilabel}`DEIS`, presiónalo: {guilabel}`Crear` está en su panel.
La Serie P se llena solo en junio y diciembre.

(estadistica-llenar)=
### Llenar y guardar la planilla

:::{figure} ../capturas/estadistica-formulario.png
:alt: La hoja NOMBRE del formulario de la Serie A en Euro-Office, con la comuna, el establecimiento, un dígito del código en cada celda y el mes de enero.

La hoja NOMBRE en Euro-Office, con un código de ejemplo.
:::

Para volver a una planilla ya creada, presiona su mes en {guilabel}`Planillas REM` y luego {guilabel}`Abrir en Euro-Office`.

1. Abre la hoja {guilabel}`NOMBRE`, la primera.
2. Escribe en la fila 2 el nombre de la comuna y su código, un dígito por celda.
3. Escribe en la fila 3 el nombre del centro y su código DEIS, un dígito por celda, de C3 a H3.
4. Elige el mes en la celda B6, en la lista de su flecha.
5. Presiona abajo la hoja que te toca, por ejemplo {guilabel}`A03`.
6. Escribe las cifras en las celdas amarillas. Los totales se calculan solos.
7. Repite los pasos 5 y 6 en las demás hojas.
8. Espera a que abajo diga que todos los cambios se han guardado.
9. Cierra la pestaña.

El botón {guilabel}`Buscar Establecimiento` del formulario no sirve aquí, porque la suite no ejecuta macros: escribe los códigos a mano.
Deja en blanco lo que no se hizo o no sabes; escribe 0 solo si la cifra es 0.
Puedes guardar a medias y seguir otro día: el mes cuenta lo que la planilla tenga.

### Comprobar que la planilla se leyó

1. Espera unos minutos después de cerrar la planilla.
2. Presiona {guilabel}`Planillas REM`.
3. Busca la serie y el mes.

| Estado | Qué significa |
|---|---|
| Leída | Sus cifras ya se usan en las metas. |
| En llenado | El formulario está en blanco, o se guardó y todavía no se lee. |
| Rechazada | Sus cifras no se usan hasta corregirla. |
| Falta | Todavía no hay planilla de ese mes. |
| DEIS | No hay planilla propia: se usan las cifras que publicó el DEIS. |

Una cifra corregida cambia el {guilabel}`Resumen` unos minutos después de la lectura.

(estadistica-corregir)=
### Corregir una planilla rechazada

Si la suite rechaza tu planilla, te llega una notificación con el motivo.

1. Presiona la campana, arriba a la derecha.
2. Lee el motivo bajo «La planilla «…» fue rechazada».
3. Haz clic en la notificación. La planilla se abre en Euro-Office.
4. Corrige lo que dice el motivo; la tabla de {ref}`Problemas frecuentes <estadistica-problemas>` explica cada uno.
5. Cierra la pestaña.
6. Comprueba en {guilabel}`Planillas REM` que diga {guilabel}`Leída`.

También puedes presionar {guilabel}`Rechazada` en la tabla: el panel muestra el motivo y {guilabel}`Abrir en Euro-Office`.

### Usar una planilla llenada en Excel

1. Guarda el formulario oficial del DEIS con el año y el mes al comienzo del nombre, por ejemplo `2027-03 Serie A.xlsm`.
2. Abre {guilabel}`Archivos`.
3. Entra a la carpeta {guilabel}`REM`, luego al año y a la serie. Si no existen, créalas con los nombres `2027` y `Serie A`.
4. Sube el archivo.
5. Comprueba en {guilabel}`Planillas REM` que diga {guilabel}`Leída`.

Se aceptan archivos `.xlsm` y `.xlsx` de hasta 64 MB.

### Imprimir el informe del mes

:::{figure} ../capturas/estadistica-informe.png
:alt: «Informe del mes» de julio de 2027 con el botón «Imprimir», el nombre del centro, las ocho metas, las planillas del mes y las fuentes.

{guilabel}`Informe del mes`, con datos de ejemplo.
:::

1. Presiona {guilabel}`Resumen`.
2. Presiona {guilabel}`Informe del mes`.
3. Presiona {guilabel}`Imprimir`.
4. Elige la impresora, o guárdalo como PDF, en la ventana del navegador.

El informe ocupa una hoja carta, lleva el nombre del centro y dice de dónde sale cada cifra.

### Completar los datos de las metas

Esta tarea y las dos siguientes son para las jefaturas, el cargo Encargado/a de Estadística (REM) y quien administra la suite.

:::{figure} ../capturas/estadistica-configuracion.png
:alt: «Configuración», «Metas Sanitarias»: por cada meta, el numerador, el denominador, la proyección, el mínimo a comprometer y la meta comprometida, con el aviso «Bajo el mínimo» en la Meta II.

{guilabel}`Configuración`, con datos de ejemplo.
:::

1. Presiona {guilabel}`Configuración`.
2. Busca en «Metas Sanitarias» las casillas que dicen «por llenar».
3. Escribe el {guilabel}`Denominador` de las Metas II, III y IV: las personas inscritas validadas por FONASA que pide «Qué se cuenta».
4. Escribe el {guilabel}`Numerador` y el {guilabel}`Denominador` de la Meta VIII.
5. Revisa la {guilabel}`Proyección a dic. 2026`. Si no es la correcta, escribe otra.
6. Marca {guilabel}`Cumple la de 2026` en la Meta II si el centro la cumplió.
7. Escribe la {guilabel}`Meta comprometida 2027` de cada meta.

Cada casilla se guarda al salir de ella.
Lo que dice «del REM» no se cambia aquí: se corrige en la planilla.
«Mínimo a comprometer» sale de la regla de la resolución de metas; «Bajo el mínimo» avisa que lo comprometido es menor.
El {guilabel}`Resumen` se vuelve a calcular en unos minutos.

(estadistica-planillas-y-permisos)=
### Elegir quién llena las planillas

1. Presiona {guilabel}`Configuración`.
2. Baja a «Planillas y permisos».
3. Marca en «Quién llena las planillas» cada grupo que las llenará.
4. Desmarca en «Series que informa el centro» las que tu centro no informa.

Cada cambio se guarda al marcarlo y dice «Guardado. Rige desde ahora.».
Las jefaturas, Encargado/a de Estadística (REM) y quienes administran la suite siempre pueden llenarlas: aparecen marcados y no se desmarcan.
Todo el personal puede verlas.
Una serie desmarcada dice «Este centro no la informa» y no cuenta como pendiente.

### Cargar un formulario del DEIS a mano

La suite revisa cada día el sitio del DEIS y trae sola las versiones nuevas.
Hazlo a mano solo si el servidor no tiene internet o si una versión no llegó.

1. Guarda en {guilabel}`Archivos` el formulario y su diccionario, sin cambiarles el nombre que les puso el DEIS.
2. Presiona {guilabel}`Configuración`.
3. Baja a «Formularios del DEIS».
4. Presiona {guilabel}`Cargar una versión a mano`.
5. Elige el formulario y presiona {guilabel}`Seleccionar`.
6. Elige su diccionario, el que empieza con «DICCIONARIO CODIGOS», y presiona {guilabel}`Seleccionar`.

Al terminar dice, por ejemplo, «SA_27_V1.0 quedó en uso.».

(estadistica-problemas)=
## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «La planilla no trae el código del establecimiento (hoja NOMBRE, un dígito en cada celda de C3 a H3).» | Escribe los seis dígitos del código DEIS, uno por celda. |
| «La planilla es del establecimiento …, no del configurado en esta instalación (…).» | Corrige el código en la fila 3 de la hoja NOMBRE. Si está bien, avisa a quien administra la suite. |
| «La planilla no dice su mes (hoja NOMBRE, celda B6).» | Elige el mes en la celda B6. |
| «La planilla dice febrero, pero está guardada como enero.» | Corrige el mes en la celda B6. Si el error está en el nombre del archivo, cámbialo en Archivos. |
| «No hay diccionario de la versión … del formulario de …» | No cambies la planilla: se lee sola cuando llega esa versión. Quien usa {guilabel}`Configuración` puede cargarla en «Formularios del DEIS». |
| «El archivo no es un formulario REM del DEIS…» | Usa el formulario que entrega {guilabel}`Crear` y copia en él tus cifras. |
| Un mes dice «repetida» | Dos o más archivos dicen esa serie y ese mes, y cuenta el más nuevo. Presiona el mes para ver sus nombres y borra en Archivos el que sobra. |
| No aparece {guilabel}`Crear` | Tu grupo no llena planillas, el mes todavía no empieza o falta el formulario de ese año. Pregunta a tu jefatura. |
| El botón dice {guilabel}`Ver en Euro-Office` | Puedes leer la planilla, no cambiarla. Pide el permiso a tu jefatura. |
| «Falta el denominador oficial de 2027.» | Una jefatura, Encargado/a de Estadística (REM) o quien administra la suite lo escribe en {guilabel}`Configuración`. |
| «… escribe un porcentaje, como 62,5, o deja la casilla en blanco.» | Escribe solo el número, sin «%». |
| «Esta instalación todavía no tiene su establecimiento configurado…» | Avisa a quien administra la suite: sin ese código no hay cifras REM. |
