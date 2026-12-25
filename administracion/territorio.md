---
tipo: guia
audiencia: administracion
apps: [territorio, gestion-aio]
resumen: "Elegir la comuna de Territorio, cargar sus calles y unidades vecinales, revisar quién exportó datos de contacto y saber qué guarda la aplicación."
perfil: Administradores de la suite en el establecimiento
version: Territorio 0.84.2
---
# Administrar Territorio

Territorio viene activo en la suite y funciona sin configurarlo.
Esta guía explica cómo elegir la comuna, cargar sus calles y unidades vecinales y revisar las exportaciones con datos de contacto.
El uso diario está en {doc}`/usuario/territorio`.

## Requisitos

- Una cuenta de administración de la suite.
- Para cargar las calles, acceso con `sudo` al servidor, con salida HTTPS a `raw.githubusercontent.com` y `overpass-api.de`.
- Para preparar las unidades vecinales, un computador con PHP y GDAL. En Ubuntu se instalan con `sudo apt install php-cli gdal-bin`.
- Internet en cada computador, para el {doc}`mapa de fondo </administracion/mapas-base>`.

## Pasos

### Comprobar que está activa

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Si no aparece {guilabel}`Territorio`, selecciona {guilabel}`Aplicaciones` en el menú de tu cuenta.
3. Selecciona {guilabel}`Apps deshabilitadas`.
4. Junto a {guilabel}`Territorio`, presiona {guilabel}`Activar`.
5. Si la suite pide tu contraseña, escríbela y presiona {guilabel}`Confirmar`.

(territorio-comuna)=
### Elegir la comuna

:::{figure} ../capturas/territorio-administracion.png
:alt: La página Territorio de la administración, con el aviso «Todavía no se ha elegido comuna.», los campos «Código CUT» y «Nombre (opcional)», el botón «Guardar» y la sección «Exportaciones con datos de contacto» vacía.

La página de Territorio en la administración de la suite.
:::

1. En el menú de tu cuenta, selecciona {guilabel}`Configuraciones de administración`.
2. Selecciona {guilabel}`Territorio`.
3. En {guilabel}`Código CUT`, escribe los cinco dígitos de la comuna, por ejemplo `14101` para Valdivia.
4. En {guilabel}`Nombre (opcional)`, escribe el nombre de la comuna.
5. Presiona {guilabel}`Guardar`. Aparece «Guardado.».

Con la comuna elegida, un mapa sin registros abre sobre ella y Territorio rechaza las unidades vecinales de otra comuna.

(territorio-calles)=
### Cargar las calles

Las calles, los canales y las líneas de tren con nombre vienen de OpenStreetMap.
Sirven para buscar una calle y para describir los límites de un sector.
Todas las órdenes se escriben en el servidor.

1. En [openstreetmap.org](https://www.openstreetmap.org/export), presiona {guilabel}`Exportar` y encuadra la comuna. La página muestra cuatro números: arriba, izquierda, derecha y abajo.
2. Descarga el programa que lee las calles.

   ```console
   curl -fsSLO https://raw.githubusercontent.com/APS-Conecta/territorio/v0.84.2/tools/boundary-features.php
   ```

3. Cópialo al contenedor de la suite.

   ```console
   sudo docker cp boundary-features.php nextcloud-aio-nextcloud:/tmp/
   ```

4. Pide las calles, con los cuatro números en este orden: abajo, izquierda, arriba y derecha. La orden dice cuántas líneas con nombre encontró.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php /tmp/boundary-features.php --bbox=<abajo>,<izquierda>,<arriba>,<derecha> > calles.geojson
   ```

5. Copia el resultado al contenedor.

   ```console
   sudo docker cp calles.geojson nextcloud-aio-nextcloud:/tmp/
   ```

6. Importa las calles. La respuesta empieza con «Importado a "calles"» y dice cuántas creó.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ territorio:import /tmp/calles.geojson --dataset=calles --label="Calles" --boundary --actor="<tu nombre>"
   ```

7. En Territorio, escribe el nombre de una calle en {guilabel}`Buscar lugares, activos o calles…`. La calle aparece en la lista.

Para actualizar las calles, repite los pasos con el mismo `--dataset=calles`.

### Cargar las unidades vecinales

El Ministerio de Desarrollo Social y Familia publica un solo archivo con las unidades vecinales de todo el país, `UnidadesVecinales_2024v4.shp`.
Territorio recibe solo las de tu comuna.

1. {ref}`Elige la comuna <territorio-comuna>`.
2. Busca «Unidades vecinales» en [geoportal.cl](https://geoportal.cl/geoportal/catalog/search?q=unidades%20vecinales), descarga el archivo nacional y descomprímelo en el computador con PHP y GDAL.
3. En esa carpeta, descarga el programa que separa una comuna.

   ```console
   curl -fsSLO https://raw.githubusercontent.com/APS-Conecta/territorio/v0.84.2/tools/comuna-cut.php
   ```

4. Separa tu comuna, con su código CUT. Si el archivo `.shp` tiene otro nombre, usa el suyo. La orden dice cuántas unidades vecinales encontró.

   ```console
   php comuna-cut.php --file=UnidadesVecinales_2024v4.shp --comuna=<CUT> > unidades-vecinales.geojson
   ```

5. En Territorio, presiona {guilabel}`Más`.
6. Selecciona {guilabel}`Importar`.
7. En {guilabel}`Conjunto de datos`, escribe `unidades-vecinales`.
8. En {guilabel}`Archivo`, elige `unidades-vecinales.geojson`.
9. Presiona {guilabel}`Importar`. Un aviso verde dice cuántas creó.

### Conocer los permisos

| Quién | Qué puede hacer |
|---|---|
| Cualquier cuenta de la suite | Ver, agregar, editar y retirar registros, cambiar las categorías, importar, deshacer una importación y exportar. Para exportar datos de contacto escribe su contraseña. |
| Administradores de la suite | Además, elegir la comuna y ver las exportaciones con datos de contacto. |

Territorio no tiene un permiso de solo lectura: cada cambio queda en el historial del registro, con la cuenta que lo hizo.

### Revisar las exportaciones con datos de contacto

1. En {guilabel}`Configuraciones de administración`, selecciona {guilabel}`Territorio`.
2. Revisa {guilabel}`Exportaciones con datos de contacto`: cada fila dice la fecha, el usuario, el formato, cuántos registros llevó y su alcance.

El registro no se borra.

## Qué datos guarda

Territorio guarda sus datos en la base de datos de la suite, y la copia de seguridad los incluye.
No guarda datos de pacientes.

| Tabla | Qué contiene | Datos de una persona |
|---|---|---|
| `oc_territorio_feature` | Cada lugar, ruta, sector, calle y unidad vecinal: nombre, ubicación, dirección, horario, población y notas. | Sí: el nombre, el cargo, el teléfono y el correo de la persona de contacto. |
| `oc_territorio_revision` | El historial: qué cambió en cada registro, con el valor anterior y el nuevo. | Sí: la cuenta que hizo el cambio, y los datos de contacto que cambiaron. |
| `oc_territorio_import` | Cada importación: fecha, conjunto de datos y cantidades. | Sí: la cuenta o el nombre de quien importó. |
| `oc_territorio_export` | Cada exportación con datos de contacto: fecha, formato, cantidad y alcance. | Sí: la cuenta que exportó. |
| `oc_territorio_dataset` | Los conjuntos de datos importados, como `calles`. | No |
| `oc_territorio_category` y `oc_territorio_subcategory` | Las categorías y las subcategorías. | No |
| `oc_territorio_cursor` | El número del último cambio. | No |

Retirar un registro lo saca del mapa y conserva sus datos y su historial.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «"…" no es un código CUT: se esperan cinco dígitos.» | Escribe los cinco dígitos del código, sin puntos ni espacios. |
| «No se pudo guardar. Revisa la conexión e inténtalo de nuevo.» | Recarga la página, comprueba que tu sesión sigue abierta y guarda otra vez. |
| «El archivo es de la comuna … y esta instalación es la …» | Separa las unidades vecinales con el código CUT de tu comuna e importa ese archivo. Si la comuna elegida está mal, {ref}`corrígela <territorio-comuna>`. |
| «No hay calles cargadas en este mapa.» | {ref}`Carga las calles <territorio-calles>`. |
| «No se pudo contactar a Overpass: …» o «Overpass no devolvió un resultado usable: …» | El servicio de OpenStreetMap está ocupado o el servidor no llega a él. Comprueba la salida HTTPS a `overpass-api.de` y repite la orden más tarde. |
| «No se puede leer …» al importar en el servidor | El archivo no está en el contenedor. Cópialo con `sudo docker cp` y usa la ruta `/tmp/…`. |
| «No se pudo leer el registro de exportaciones.» | Presiona {guilabel}`Reintentar`. |
| El mapa muestra una imagen de acceso bloqueado, o no carga el fondo | Sigue {doc}`/administracion/mapas-base`. |
