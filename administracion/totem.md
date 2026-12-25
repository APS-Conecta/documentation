---
tipo: guia
audiencia: administracion
apps: [totem, gestion-aio]
resumen: "Activar Tótem, crear las unidades, las ventanillas, los tótems y las pantallas, imprimir con o sin impresora de red y saber qué guarda la aplicación."
perfil: Administradores de la suite en el establecimiento
version: Tótem 0.5.2
---
# Administrar Tótem

Tótem ordena los turnos del centro.
Esta guía explica cómo activarlo, crear las unidades y las ventanillas, y dejar cada tótem imprimiendo.
El uso diario está en {doc}`/usuario/totem`.

## Requisitos

- Una cuenta de administración de la suite, para activar la aplicación.
- Para cada tótem, un equipo con pantalla táctil y navegador, y una impresora de tickets de 80 mm.
- Para imprimir por la red, una impresora compatible con ESC/POS a la que el servidor de la suite pueda conectarse.
- Para la sala de espera, una pantalla con navegador y parlantes.

## Pasos

### Activar Tótem

Tótem es una aplicación opcional.
Si se marcó en «Revisar» durante la {doc}`instalación </administracion/instalar-gestion-aio>`, ya está activa.
Si no:

1. En el menú de tu cuenta, selecciona {guilabel}`Aplicaciones`.
2. Selecciona {guilabel}`Apps deshabilitadas`.
3. Junto a {guilabel}`Totem`, presiona {guilabel}`Activar`.
4. Si la suite pide tu contraseña, escríbela y presiona {guilabel}`Confirmar`.

La configuración está dentro de la aplicación: abre {guilabel}`Totem` en el menú de aplicaciones.

### Crear las unidades

Una unidad es un lugar al que va el paciente, como Farmacia o Vacunatorio.

1. En «Configuración», selecciona {guilabel}`Unidades`.
2. Presiona {guilabel}`Nueva unidad`.
3. Escribe el {guilabel}`Nombre`.
4. Escribe el {guilabel}`Prefijo`, de hasta 4 caracteres. Es el comienzo de cada turno: con `FAR`, el primero es `FAR-G-001`.
5. Si la unidad entrega un número limitado de turnos al día, escríbelo en {guilabel}`Cupo diario`.
6. En {guilabel}`Abre` y {guilabel}`Cierra`, elige el horario en que entrega turnos.
7. En {guilabel}`Color`, elige uno cuyo contraste aparezca en verde.
8. Si es un sector del centro, marca {guilabel}`Es un sector`. Las estadísticas lo cuentan aparte.
9. Presiona {guilabel}`Guardar unidad`. Aparece «Guardado.».

Una unidad no se elimina: apaga {guilabel}`Activa` para que el tótem deje de ofrecerla.

### Crear las ventanillas

1. Selecciona {guilabel}`Ventanillas`.
2. Presiona {guilabel}`Nueva ventanilla`.
3. Escribe el {guilabel}`Nombre`, por ejemplo «Ventanilla 1».
4. En {guilabel}`Atiende`, marca al menos una unidad.
5. Presiona {guilabel}`Guardar ventanilla`.

### Crear un tótem

:::{figure} ../capturas/totem-administracion.png
:alt: «Tótems» con el tótem de ejemplo «Entrada», que dice «Imprime el navegador», y su panel con el nombre, las unidades que ofrece, la dirección de la impresora, el puerto y la dirección del tótem.

Un tótem sin impresora de red: imprime su navegador.
:::

1. Selecciona {guilabel}`Tótems`.
2. Presiona {guilabel}`Nuevo tótem`.
3. Escribe el {guilabel}`Nombre`, por ejemplo «Entrada».
4. En {guilabel}`Unidades que ofrece (ninguna marcada = todas)`, marca las suyas.
5. Presiona {guilabel}`Guardar tótem`. Aparece {guilabel}`Dirección del tótem`: es la página que abre el equipo, sin iniciar sesión.

Después, elige cómo imprime.

(totem-impresora-de-red)=
### Imprimir con una impresora de red

El servidor de la suite envía el ticket a la impresora.
Los dos deben estar en la misma red.

1. En la impresora o en el router, fija una dirección que no cambie. Debe empezar con `10.`, con `192.168.` o estar entre `172.16.` y `172.31.`.
2. En {guilabel}`Tótems`, abre el tótem y escríbela en {guilabel}`Dirección de la impresora`.
3. Deja {guilabel}`Puerto` en `9100`, salvo que la impresora use otro.
4. Presiona {guilabel}`Guardar tótem`.
5. Presiona {guilabel}`Probar impresión`. Sale un ticket de prueba.

(totem-impresora-del-equipo)=
### Imprimir sin una impresora de red

Sin una dirección de impresora, imprime el navegador del tótem, en la impresora instalada en ese equipo.
Un navegador común abre su ventana de impresión con cada turno.
Para que el ticket salga solo, abre Google Chrome o Microsoft Edge en modo quiosco con impresión directa:

1. En el tótem, conecta e instala la impresora de tickets.
2. Déjala como impresora predeterminada del equipo.
3. En las preferencias de la impresora, elige el papel de 80 mm.
4. En la suite, deja vacía la {guilabel}`Dirección de la impresora` y presiona {guilabel}`Guardar tótem`.
5. Presiona {guilabel}`Copiar dirección`.
6. En el tótem, cierra todas las ventanas del navegador.
7. Crea un acceso directo que abra el navegador con esa dirección. En Windows, con Google Chrome, el destino es:

   ```text
   "C:\Program Files\Google\Chrome\Application\chrome.exe" --kiosk --kiosk-printing "<dirección del tótem>"
   ```

8. Abre el acceso directo y saca un turno. El ticket sale sin que aparezca una ventana.
9. Deja el acceso directo en el inicio automático del equipo.

El turno de prueba queda en las estadísticas del día.

### Crear una pantalla de la sala de espera

1. Selecciona {guilabel}`Pantallas`.
2. Presiona {guilabel}`Nueva pantalla`.
3. Escribe el {guilabel}`Nombre`.
4. En {guilabel}`Unidades que muestra (ninguna marcada = todas)`, marca las suyas.
5. Ajusta el volumen y elige la {guilabel}`Voz del aviso`.
6. Presiona {guilabel}`Guardar pantalla`. Aparece {guilabel}`Dirección de la pantalla`: es la página que abre el equipo de la sala, sin iniciar sesión.
7. Presiona {guilabel}`Probar aviso` para escucharlo.

### Conocer los permisos

| Quién | Qué puede hacer |
|---|---|
| Cualquier cuenta de la suite | Llamar turnos, ver las estadísticas y cambiar la configuración: unidades, ventanillas, tótems y pantallas. |
| Cualquiera que abra la dirección de un tótem o de una pantalla, sin cuenta | Sacar un turno o ver los llamados. |

Tótem no tiene un permiso aparte para configurar.
Acuerda con el equipo quién lo hace.

## Qué datos guarda

Tótem guarda sus datos en la base de datos de la suite, y la copia de seguridad los incluye.
No guarda datos personales: no pregunta quién es el paciente ni anota qué cuenta llamó el turno.

| Tabla | Qué contiene | Datos de una persona |
|---|---|---|
| `oc_totem_turno` | Cada turno: código, unidad, día, si es preferente, estado, ventanilla y horas. | No |
| `oc_totem_llamado` | Cada llamado de un turno. | No |
| `oc_totem_servicio` | Las unidades. | No |
| `oc_totem_box` y `oc_totem_box_servicio` | Las ventanillas y las unidades que atienden. | No |
| `oc_totem_totem` y `oc_totem_totem_servicio` | Los tótems, su impresora, el resultado de la última impresión y las unidades que ofrecen. | No |
| `oc_totem_pantalla` y `oc_totem_pantalla_servicio` | Las pantallas, su volumen, su voz y las unidades que muestran. | No |

Los turnos no se borran: son la fuente de {guilabel}`Estadísticas`.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «No se pudo imprimir: la impresora no respondió. Revisa que esté encendida y conectada a la red.» | Comprueba la dirección y el puerto. Si son correctos, el servidor no llega a la impresora: revisa la red, o {ref}`imprime desde el equipo <totem-impresora-del-equipo>`. |
| «La impresora debe estar en la red de la clínica (direcciones 10.x, 172.16 a 172.31 o 192.168.x).» | Escribe la dirección de la impresora en la red del centro, no una de internet. |
| No se guarda el tótem con otro {guilabel}`Puerto` | Usa uno entre 9100 y 9109. |
| Se abre una ventana de impresión con cada turno | Cierra todas las ventanas del navegador y ábrelo con {ref}`el acceso directo <totem-impresora-del-equipo>`. |
| El ticket sale en una hoja grande o por otra impresora | En el equipo del tótem, deja la impresora de tickets como predeterminada, con papel de 80 mm. |
| «Elige al menos una unidad para la ventanilla.» | Marca una unidad en {guilabel}`Atiende`. |
| «Ya existe una unidad con el prefijo …» | Elige otro prefijo. |
| «Esta ventanilla tiene un turno en curso.» | Termina ese turno en {guilabel}`Ventanilla` y elimínala después. |
| Una unidad no aparece en el tótem | Comprueba que esté {guilabel}`Activa` y marcada en ese tótem. |
| «… atiende de … a ….» o «… ya entregó todos los turnos de hoy.» en el tótem | La unidad está fuera de su horario o completó su cupo. Si corresponde, cambia {guilabel}`Abre`, {guilabel}`Cierra` o {guilabel}`Cupo diario`. |
