---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Instalar la suite en un servidor limpio: qué necesita el servidor, el comando, las seis pantallas del asistente, las contraseñas y la primera entrada."
perfil: Equipo de informática municipal
---
# Instalar APS Conecta Gestión

Instala la suite de un establecimiento en un servidor propio: ejecutas un comando y completas un asistente de seis pantallas en el navegador.
Al terminar, el personal la abre en `https://<centro>.gestion.apsconecta.cl`, con su certificado y sin abrir puertos en el router.

En una prueba con 6 núcleos y 16 GiB de memoria, tardó unos 15 minutos.

:::{note}
La versión 1.4.0 no entrega la hoja de recuperación ni muestra los grupos de equipo, y su planilla no tiene filas grises ni la columna «Sector o unidad». Si hay una tarjeta gráfica, marca el modelo de «IA» más grande.
:::

## Requisitos

El comando revisa esto al empezar. Si falta algo, dice qué es y termina sin cambiar nada.

| Qué | Mínimo |
|---|---|
| Procesador | x86_64, con 2 núcleos |
| Memoria | 6 GiB |
| Espacio libre en `/var/lib/docker`, o en `/var/lib` si esa carpeta no existe | 21 GB |
| Sistema, si no tiene Docker | Ubuntu, Debian o uno basado en ellos: el comando instala Docker |
| Otra instalación de {vendor}`Nextcloud` All-in-One, o su volumen `nextcloud_aio_mastercontainer` | Ninguna |

Esto lo compruebas tú:

- Tienes acceso con `sudo`, y el servidor tiene `curl` e internet.
- Los puertos 80, 443 (TCP y UDP), 8080, 8081 y 8443 están libres.
- Si el disco del sistema guardará también los archivos del personal y las copias, tiene unos 28 GB libres, más lo que ocuparán.
- En un Linux sin `apt`, ya están instalados Docker, `python3`, `openssl` y `qrencode`.

Algunas funciones necesitan un servidor mayor:

| Función | Mínimo |
|---|---|
| Grabar las llamadas de Talk | 4 núcleos y 8 GiB de memoria |
| «IA» | 12 GiB de memoria, un procesador con AVX2 y entre 12 y 15 GB más en el disco del sistema |
| El modelo de voz de «IA» | 14 GiB de memoria |

(instalar-gestion-aio-tarjeta-grafica)=
### La tarjeta gráfica (opcional)

Sin tarjeta, «IA» usa el procesador y responde más lento. APS Conecta no la ha probado con ninguna tarjeta.

Con tarjeta o sin ella, {guilabel}`Revisar`, la quinta pantalla del asistente, marca Gemma 4 E2B, el modelo más pequeño. También ofrece los mayores que caben en la memoria de la tarjeta o del servidor, y puedes marcar uno. Si hay una tarjeta, esos dicen «APS Conecta no lo ha probado en una tarjeta gráfica.».

{guilabel}`Revisar` dice además qué tarjeta encontró:

| Lo que dice | Qué instalar antes |
|---|---|
| «El servidor tiene una GPU NVIDIA con su NVIDIA Container Toolkit: …» | Nada, si su controlador es la versión 550 o posterior. El asistente no la comprueba. |
| «El servidor tiene una GPU NVIDIA, pero le falta su controlador o el NVIDIA Container Toolkit: …» | Lo que falte: [el controlador](https://github.com/ollama/ollama/blob/v0.40.16/docs/gpu.mdx) o [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html), configurado para Docker. |
| «El servidor tiene una GPU AMD (sin probar): …», o Intel | Nada: su controlador viene con Linux. |
| «El servidor no tiene ninguna GPU que «IA» pueda usar: …» | Nada. Los gráficos integrados no cuentan. |

Las tarjetas NVIDIA antiguas, de capacidad de cómputo 5.0 a 6.2, necesitan la versión 570 o posterior. Debian 12 trae [la 535](https://wiki.debian.org/NvidiaGraphicsDrivers), que no alcanza.

## Pasos

### 1. Ejecuta el comando

1. En el servidor, ejecuta:

   ```console
   curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
   ```

2. Espera la línea «Abre este enlace en un computador o teléfono conectado a la red del establecimiento:». Debajo están el enlace del asistente, su código QR y la huella SHA-256 de su certificado.

Si tu computador está en otra red, sigue las instrucciones del túnel SSH que aparecen ahí.

### 2. Abre el asistente

1. Abre el enlace, o lee el código QR.
2. El navegador advierte que la conexión no es privada. Compara la huella del certificado con la que mostró el comando.
3. Continúa solo si son iguales.

El enlace sirve una sola vez. Si cierras el navegador, ejecuta otra vez el comando: no reinstala nada, y el enlace nuevo te lleva a donde ibas.

### 3. Centro

:::{figure} ../capturas/asistente-centro.png
:alt: «Centro», con los filtros, la lista de establecimientos, el mapa y el botón «Confirmar centro».

{guilabel}`Centro`, antes de elegir el establecimiento.
:::

1. Busca el establecimiento con {guilabel}`Región`, {guilabel}`Comuna`, {guilabel}`Tipo` y {guilabel}`Nombre`.
2. Selecciónalo en la lista. El mapa muestra su punto oficial.
3. Si el marcador no está sobre el establecimiento, arrástralo hasta el lugar correcto.
4. Presiona {guilabel}`Confirmar centro`.

Cuando la dirección queda asignada, ya no puedes cambiarlo.

### 4. Dirección

:::{figure} ../capturas/asistente-direccion.png
:alt: «Dirección», con el nombre de la suite, el mensaje «Dirección asignada: https://…» y el botón «Continuar».

{guilabel}`Dirección` en una instalación de prueba. La tuya termina en `gestion.apsconecta.cl`.
:::

1. Espera el mensaje «Dirección asignada: https://…».
2. Presiona {guilabel}`Continuar`.

La dirección se forma con el nombre del establecimiento y no se edita. Funciona dentro de su red, y sigue al servidor si su dirección interna cambia.

(instalar-gestion-aio-liberar)=
Si ves «La dirección … ya está en uso por otra instalación. …»:

1. {doc}`Pide a APS Conecta </proyecto/resolver-un-problema>` que la libere. La instalación anterior la pierde.
2. Cuando te confirmen, presiona {guilabel}`Reintentar`.

### 5. Equipos

:::{figure} ../capturas/asistente-equipos.png
:alt: Parte de «Equipos»: los equipos con sus carpetas, los botones para guardarlos, descargar la planilla y subirla, y las primeras personas.

{guilabel}`Equipos`, con la planilla ya subida.
:::

1. Escribe los {guilabel}`Sectores`, los {guilabel}`Programas` y las {guilabel}`Unidades`, uno por línea.
2. Presiona {guilabel}`Guardar los equipos`. Aparece «Los equipos quedaron guardados.».
3. Presiona {guilabel}`Descargar la planilla`.
4. En la hoja «Personal», escribe una persona por fila, debajo de las filas grises.
5. En «Primer administrador», escribe «sí» solo para la persona que administrará la suite.
6. Guarda el libro y elígelo en {guilabel}`Subir la planilla completa`.
7. Revisa la lista de personas y presiona {guilabel}`Continuar`.

:::{warning}
Por una [falla conocida](https://github.com/APS-Conecta/gestion-aio/issues/394), {guilabel}`Unidades` se abre vacío y con un error en inglés, en vez de traer SOME, Farmacia, Dental, OIRS y Estadística-REM. Escribe todas las unidades cada vez que abras el asistente en este paso: se guardan solo las que están escritas.
:::

Cada equipo tendrá una carpeta compartida y una cuenta de jefatura. Después de {guilabel}`Instalar` no puedes cambiarlos aquí. Si los cambias antes, descarga la planilla de nuevo.

Las filas grises son las cuentas de cargo: dirección, subdirección y jefaturas. No las cambies. Cada puesto tiene un solo titular, su cuenta: quien lo ocupa va además en su propia fila, con el cargo de su profesión.

Deja vacío «Sector o unidad» en las personas del equipo directivo: quienes ocupan la dirección y la subdirección, y Secretario/a de Dirección. La jefatura de un sector o unidad podría cambiar su contraseña.

{ref}`La planilla del personal <usuarios-y-grupos-planilla>` detalla las columnas y los cargos, y cómo corregirla o retirar a alguien.

(instalar-gestion-aio-almacenamiento)=
### 6. Almacenamiento

:::{figure} ../capturas/asistente-almacenamiento.png
:alt: «Almacenamiento», con los archivos en un segundo disco y las copias en la carpeta del servidor.

{guilabel}`Almacenamiento` en un servidor con dos discos.
:::

El asistente no formatea ni borra ningún disco.

1. En «Archivos del personal», deja el disco marcado «Se usará» o elige otro. Después de {guilabel}`Instalar` no puedes cambiarlo.
2. En «Copias de seguridad», elige dónde se guarda la copia de cada noche.
3. Presiona {guilabel}`Continuar`.

| Destino | Qué pasa con las copias |
|---|---|
| {guilabel}`Carpeta de copias de este servidor` | Se pierden si falla el disco del sistema. |
| Otro disco del servidor, también USB | Quedan a salvo si falla el disco de los archivos. |
| {guilabel}`Otro computador (SSH)` | Quedan a salvo aunque pierdas el servidor. {ref}`Prepáralo antes <copias-otro-computador>`. |

### 7. Revisar

:::{figure} ../capturas/asistente-revisar.png
:alt: «Revisar», con el resumen de lo que se instalará, las aplicaciones opcionales e «IA» marcadas y el botón «Instalar».

{guilabel}`Revisar`, antes de instalar.
:::

1. Revisa el resumen. «Grupos de equipo» cuenta a las personas de cada sector y unidad, con su jefatura.
2. En «Aplicaciones opcionales», marca las que usará el establecimiento: Farmacia, Estadística, Tótem o Recursos Humanos. Después de {guilabel}`Instalar` no puedes cambiar esta elección.
3. Si usará «IA», márcala.
4. Presiona {guilabel}`Instalar`.

:::{figure} ../capturas/asistente-progreso.png
:alt: El estado de cada contenedor, de «En espera» a «En ejecución», y el registro de la instalación.

El avance de la instalación.
:::

La instalación sigue aunque cierres la página. Si un paso falla, su motivo aparece en rojo: corrígelo y presiona {guilabel}`Reintentar`.

(instalar-gestion-aio-ia-local)=
#### «IA»

«IA» revisa documentos y transcribe reuniones en el propio servidor: ningún dato sale de él.

El modelo usa como máximo la memoria que sobra tras reservar 6 GiB para la suite y, desde 14 GiB en total, otros 2 GiB para el modelo de voz.
Al terminar, {guilabel}`Registro de la instalación` dice si corre en la tarjeta o en el procesador.

### 8. Listo

:::{figure} ../capturas/asistente-listo.png
:alt: «Listo», con la dirección de la suite y los botones para descargar la hoja de recuperación y el archivo de contraseñas.

{guilabel}`Listo`, después de descargar la hoja de recuperación.
:::

La pantalla se titula «Falta la hoja de recuperación» hasta que la descargas.

1. Presiona {guilabel}`Descargar la hoja de recuperación`. Al descargarla, el asistente se cierra y su enlace deja de servir: no cierres esta página hasta tener también el archivo de contraseñas.
2. Presiona {guilabel}`Descargar el archivo de contraseñas`.
3. Imprime la hoja o guárdala fuera del servidor. Dice dónde quedan las copias y la clave que las abre.
4. Comprueba que la página diga «Este equipo abre https://… correctamente.».

(instalar-gestion-aio-router)=
Si dice «Este equipo no logra abrir https://…», la suite funciona, pero la red no deja llegar a ella:

1. En el router, agrega `gestion.apsconecta.cl` como excepción a la protección contra «DNS rebinding».
2. Vuelve a conectar el computador a la red.
3. Espera. La página lo comprueba cada 15 segundos.

Si APS Conecta acaba de liberar tu dirección, espera unos minutos antes de tocar el router. Si sigue igual, revisa que ningún cortafuegos bloquee el puerto 443 del servidor.

### 9. Guarda las contraseñas y entra

El archivo `contrasenas.txt` trae:

- la contraseña de `admin`, el administrador de la suite;
- la frase de contraseña de la página de AIO, donde se manejan los contenedores y las copias;
- la clave de las copias;
- la primera contraseña de cada persona y de cada cuenta de cargo.

1. Guarda el archivo en un lugar seguro, fuera del servidor. Queda otra copia en el servidor:

   ```console
   sudo cat /var/lib/aps-conecta/provisionador/contrasenas.txt
   ```

2. Abre la dirección de la suite y entra con la cuenta que marcaste en «Primer administrador».
3. En el menú de la cuenta, selecciona {guilabel}`Cuentas` y comprueba que esté el personal.
4. Entrega a cada persona la dirección, su usuario y su contraseña, nunca el archivo completo. {doc}`/usuario/primeros-pasos` les explica cómo cambiarla.

:::{figure} ../capturas/inicio-de-sesion.png
:alt: La página de inicio de sesión, con el nombre del centro y los campos de cuenta y contraseña.

El inicio de sesión de un centro de ejemplo.
:::

Quien llegue después se agrega en {guilabel}`Cuentas`, como explica {doc}`/administracion/usuarios-y-grupos/cuentas-del-personal`. {doc}`/administracion/operaciones/copias-de-seguridad` explica cómo restaurar una copia.

### Actualiza la suite

La suite se actualiza sola de noche, después de la copia de seguridad. Si no quieres esperar, ejecuta el mismo comando:

- Si hay una versión nueva, la actualización comienza de inmediato. Primero se hace la copia de seguridad. La suite no está disponible mientras tanto y vuelve sola cuando termina.
- Si esa versión se publicó hace menos de un día, puede llegar en una de las noches siguientes.
- Si ya tienes la última versión, el comando muestra la dirección de la suite y la versión instalada, y dice que las actualizaciones son automáticas.

Una actualización conserva los archivos, las cuentas como están en {guilabel}`Cuentas`, los permisos que agregaste, el destino de las copias y el modelo de «IA» en uso, si el servidor puede correrlo.

Si necesitas ayuda, {doc}`/proyecto/resolver-un-problema` dice cómo pedirla. El registro del asistente se lee con `sudo journalctl -u aps-provisionador`.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Docker conserva el volumen nextcloud_aio_mastercontainer de una instalación anterior …» | Usa otro servidor. Si no necesitas esa instalación, elimina el volumen y repite el comando. |
| «Error: no se pudo iniciar el contenedor maestro. …» | Libera los puertos 80, 8080 y 8443 y repite el comando. |
| «Este enlace ya se usó o fue reemplazado. …» | Repite el comando y abre el enlace nuevo. |
| «La dirección … ya está en uso por otra instalación. …» | {ref}`Pide que liberen la dirección <instalar-gestion-aio-liberar>`. |
| «Línea …: «Secretario/a de Dirección» es un cargo del equipo directivo y no va en un sector o unidad, porque su jefatura podría cambiar la contraseña de esta persona. Deja vacía la columna «Sector o unidad».» | Borra el sector o la unidad de esa línea de la planilla y súbela de nuevo. |
| Un disco aparece como «No disponible» | Lee el motivo bajo su nombre. Necesita espacio libre y formato ext4, xfs o btrfs; uno USB sirve solo para las copias. |
| Falta un disco en {guilabel}`Almacenamiento` | Si está cifrado, desbloquéalo; si es LVM o RAID, actívalo. Después vuelve a abrir el paso. |
| «El modelo … que publica Ollama ya no es el que fija esta versión de APS Conecta Gestión, …» | Desmarca «IA» para terminar la instalación y contacta a APS Conecta. |
| «Este equipo no logra abrir https://…» | {ref}`Revisa la red <instalar-gestion-aio-router>`. |
| «Error: las actualizaciones automáticas de este servidor están pausadas, o su copia de seguridad diaria está apagada. …» | Quita la pausa en «Administración de la suite», o activa la copia en la página de AIO, y repite el comando. |
| «No se pudo confirmar el cierre del asistente. …» | Repite el comando: te da un enlace nuevo o la ruta del archivo de contraseñas. |
