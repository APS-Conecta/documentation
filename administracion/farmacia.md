---
tipo: guia
audiencia: administracion
apps: [farmacia, gestion-aio]
resumen: "Activar Farmacia, dar permiso para editar la lista de medicamentos, importar una planilla desde el servidor y saber qué guarda la aplicación."
perfil: Administradores de la suite en el establecimiento
version: Farmacia 0.17.1
---
# Administrar Farmacia

Farmacia es la lista de medicamentos del centro.
Esta guía explica cómo activarla, quién puede editarla y cómo importar una planilla desde el servidor.
El uso diario está en {doc}`/usuario/farmacia`.

## Requisitos

- Una cuenta de administración de la suite.
- Para importar sin el navegador, acceso con `sudo` al servidor y un archivo Excel (`.xlsx`) o CSV.

## Pasos

### Activar Farmacia

Farmacia es una aplicación opcional.
Si se marcó en «Revisar» durante la {doc}`instalación </administracion/instalar-gestion-aio>`, ya está activa.
Si no:

1. En el menú de tu cuenta, selecciona {guilabel}`Aplicaciones`.
2. Selecciona {guilabel}`Apps deshabilitadas`.
3. Junto a {guilabel}`Farmacia`, presiona {guilabel}`Activar`.
4. Si la suite pide tu contraseña, escríbela y presiona {guilabel}`Confirmar`.

La lista empieza vacía, con 16 categorías y 3 niveles de lactancia.
La farmacia agrega los medicamentos y sus canales de abastece.

(farmacia-permisos)=
### Dar permiso para editar

| Quién | Qué puede hacer |
|---|---|
| Cualquier cuenta de la suite | Consultar e imprimir la lista. |
| Jefe/a de Farmacia y Químico/a Farmacéutico/a | Además, agregar, editar, retirar, importar y exportar, y cambiar las categorías, los niveles y los canales. |
| Administradores de la suite | Lo mismo que la farmacia. |

El permiso viene con el cargo de la persona.
Los TENS de Farmacia consultan la lista.

1. En el menú de tu cuenta, selecciona {guilabel}`Cuentas`.
2. Dale a la persona el cargo que corresponde, como explica {ref}`usuarios-y-grupos-cambio-de-cargo`.
3. Pídele que recargue Farmacia. A la izquierda aparece {guilabel}`Agregar medicamento`.

### Revisar la configuración

Farmacia no tiene una página en {guilabel}`Configuraciones de administración`.
Sus ajustes están a la izquierda de la aplicación, en «Configuración»: {guilabel}`Trazadores`, {guilabel}`Categorías`, {guilabel}`Niveles de lactancia` y {guilabel}`Canales de abastece`.
Los mantiene la farmacia, como explica {doc}`/usuario/farmacia`.

(farmacia-importar-en-el-servidor)=
### Importar una planilla desde el servidor

La orden sigue las mismas reglas que {guilabel}`Importar planilla`.
Deja el lote en revisión y no cambia la lista.

1. Copia la planilla del servidor al contenedor de la suite.

   ```console
   sudo docker cp planilla.xlsx nextcloud-aio-nextcloud:/tmp/
   ```

2. Importa la planilla. La respuesta empieza con «Lote #N en revisión» y dice cuántas filas entran y cuántas tienen problemas.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ farmacia:import /tmp/planilla.xlsx --actor="<tu nombre>"
   ```

3. En Farmacia, presiona {guilabel}`Importar planilla`.
4. En {guilabel}`Lotes recientes`, presiona {guilabel}`Revisar` junto a ese lote.
5. Corrige las filas de {guilabel}`Con problemas`, o déjalas fuera.
6. Presiona {guilabel}`Aplicar`.

:::{figure} ../capturas/farmacia-administracion.png
:alt: «Importar planilla» con el lote 1 en revisión: una fila de ejemplo con problemas porque su categoría no existe, una nueva, y los botones «Descartar» y «Aplicar».

Un lote importado desde el servidor, en revisión.
:::

Con `--apply` al final de la orden, el lote se aplica de inmediato, sin las filas con problemas.
La orden nunca retira ni restaura medicamentos.

### Ver quién cambió un medicamento

La ficha muestra quién hizo el último cambio y su fecha.
Para ver los anteriores:

1. En {guilabel}`Configuraciones de administración`, selecciona {guilabel}`Registros`.
2. Busca las líneas que empiezan con `FARMACIA_AUDIT`. Cada una dice la acción, la cuenta, el código del medicamento, la dirección IP y la hora. Aplicar o deshacer un lote deja una sola línea, con el número del lote (`batch_id`) en lugar del código. Las anteriores a la versión 0.17.0 empiezan con `HIPAA_AUDIT`.

Una importación aplicada en el servidor con `--apply` no deja una línea: el lote aparece en {guilabel}`Lotes recientes`, con su archivo y su fecha.
La suite reemplaza ese registro cuando llega a 10 MB y conserva solo el anterior.

## Qué datos guarda

Farmacia guarda sus datos en la base de datos de la suite, y la copia de seguridad los incluye.
No guarda datos de pacientes, stock ni vencimientos.

| Dónde | Qué contiene | Datos de una persona |
|---|---|---|
| Tabla `oc_farmacia_medication` | Los medicamentos: identificación, seguridad, uso clínico, comentarios, disponibilidad, si están retirados y, cuando el último cambio vino de una importación, cuál fue. | Sí: la cuenta que hizo el último cambio. |
| Tablas `oc_farmacia_category`, `oc_farmacia_breastfeeding` y `oc_farmacia_abastece` | Las categorías, los niveles de lactancia y los canales. | No |
| Tablas `oc_farmacia_medication_ges`, `oc_farmacia_medication_restriction` y `oc_farmacia_medication_abastece` | Los números GES, las restricciones y los canales de cada medicamento. | No |
| Tabla `oc_farmacia_import` | Cada importación: archivo, fechas y cantidades. | Sí: la cuenta o el nombre de quien importó. |
| Tabla `oc_farmacia_import_row` | Las filas de cada planilla importada. | No |
| Registro de la suite | Las líneas `FARMACIA_AUDIT`. | Sí: la cuenta y la dirección IP. |

Retirar un medicamento lo saca de la lista y conserva sus datos.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| Farmacia no aparece en el menú | Comprueba que está activa. |
| Una persona de la farmacia no ve {guilabel}`Agregar medicamento` | Su cuenta solo lee. Revisa {ref}`su cargo <farmacia-permisos>`. |
| «No se puede leer …» al importar en el servidor | El archivo no está en el contenedor. Cópialo con `sudo docker cp` y usa la ruta `/tmp/…`. |
| «… fila(s) duplicadas o con problemas no entran.» | Abre el lote en {guilabel}`Importar planilla`: cada fila dice su problema. Corrígela allí o en la planilla. |
| «la categoría «…» no existe: declárala en la revisión» | Presiona {guilabel}`Corregir` en la fila y elige una categoría, o crea la que falta. |
| «… llegó sin lo que revisaste: recarga la página» al presionar {guilabel}`Aplicar` | La revisión estaba abierta desde antes de una actualización. Recarga la página y abre el lote otra vez desde {guilabel}`Lotes recientes`. |
