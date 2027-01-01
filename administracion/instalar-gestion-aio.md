---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Instalar la suite en un servidor: qué necesita, el comando, las seis pantallas del asistente, las contraseñas y la primera entrada."
perfil: Equipo de informática municipal
---
# Instalar APS Conecta Gestión

Instala la suite de un establecimiento en un servidor propio: ejecutas un comando y completas un asistente de seis pantallas en el navegador.
Al terminar, el personal la abre en `https://<centro>.gestion.apsconecta.cl`, con su certificado y sin abrir puertos en el router.

En una prueba con 6 núcleos y 16 GiB de memoria, tardó unos 15 minutos.

:::{note}
La versión 1.4.0 y las anteriores no se actualizan a la vigente, y sus copias de seguridad no se restauran en ella. Si tu servidor tiene una de ellas, instala la suite en otro servidor.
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
- Si el disco del sistema guardará también los archivos del personal y las copias, tiene unos 28 GB libres, más lo que ocuparán.
- En un Linux sin `apt`, ya están instalados Docker, `python3`, `openssl` y `qrencode`.

Algunas funciones necesitan un servidor mayor:

| Función | Mínimo |
|---|---|
| Grabar las llamadas de Talk | 4 núcleos y 8 GiB de memoria |
| «IA» | 12 GiB de memoria, un procesador con AVX2 y entre 12 y 15 GB más en el disco del sistema |
| El modelo de voz de «IA» | 14 GiB de memoria |

(instalar-gestion-aio-puertos)=
### Los puertos que usa el personal

Los computadores y teléfonos del personal deben llegar a estos puertos del servidor. Dale la lista a quien administra la red del establecimiento.

| Puerto | Para qué |
|---|---|
| 443 (TCP) | Abrir la suite |
| 80 (TCP) | Llegar a la dirección segura cuando alguien la escribe con `http://` |
| 3478 (TCP y UDP) | Las videollamadas. Si otro programa del servidor ya lo usa, la suite toma otro, y {guilabel}`Listo` dice cuál. |

(instalar-gestion-aio-compartir)=
### Un servidor con otros programas

La suite puede compartir el servidor con otros programas, también si usan el 443 o el 80. Su puerta de entrada recibe las visitas de esos dos puertos: las que piden la dirección de la suite llegan a la suite, y las demás, al otro programa, que queda como estaba. No tienes que liberar ni elegir ningún puerto.

Tampoco tienes que abrirlos en el cortafuegos del servidor. Si los tiene cerrados, o abiertos solo para algunas direcciones, la suite responde igual y el otro programa sigue tan oculto como antes.

Aun así, es mejor un servidor solo para la suite, porque AIO, la parte que maneja sus contenedores, controla todo Docker en ese servidor. El asistente da otras razones en su primera pantalla: «Este servidor ya tiene otro programa que usa el puerto 443 o el 80. La suite los comparte con él, pero funciona mejor en un servidor propio: aquí los dos se reparten la memoria, el procesador y el disco, y un problema de uno puede detener al otro.».

(instalar-gestion-aio-tarjeta-grafica)=
### La tarjeta gráfica (opcional)

Sin tarjeta, «IA» usa el procesador y responde más lento.
APS Conecta la ha probado con una sola tarjeta: una NVIDIA Tesla T4 de 16 GB, también limitada a 8 GB. No ha probado ninguna de AMD ni de Intel.

{guilabel}`Revisar`, la quinta pantalla del asistente, dice qué encontró:

| Lo que dice | Qué hacer |
|---|---|
| «El servidor tiene una GPU NVIDIA con su NVIDIA Container Toolkit: …» | Nada, si su controlador es la versión 550 o posterior (570 en las tarjetas antiguas, de capacidad de cómputo 5.0 a 6.2). El asistente no la comprueba. |
| «El servidor tiene una GPU NVIDIA, pero le falta su controlador o el NVIDIA Container Toolkit: …» | Presiona {guilabel}`Instalar lo que falta`, antes de {guilabel}`Instalar`. |
| «El servidor tiene una GPU AMD (sin probar): …», o Intel | Nada: su controlador viene con Linux. |
| «El servidor no tiene ninguna GPU que «IA» pueda usar: …» | Nada. Los gráficos integrados no cuentan. |

#### Instalar lo que falta a una NVIDIA

El controlador es el programa con que el servidor usa la tarjeta. El NVIDIA Container Toolkit se la presta a los contenedores de la suite. El asistente instala los dos solo si lo aceptas, y solo en Debian y Ubuntu.

1. Presiona {guilabel}`Instalar lo que falta` y espera. Puede tardar varios minutos.
2. Si la pantalla te pide reiniciar, hazlo con `sudo reboot` y vuelve a abrirla.
3. Comprueba que {guilabel}`Revisar` encuentra la tarjeta y sigue con la instalación.

Mientras instala, Docker puede reiniciarse y detener un momento los contenedores de otros programas. La pantalla los nombra antes.
Si algo falla, el asistente quita lo que alcanzó a instalar y «IA» usa el procesador.

| Si la pantalla dice | Qué hacer |
|---|---|
| Que el arranque seguro (Secure Boot) está activado | Reinicia el servidor, entra a la configuración de su BIOS o UEFI, desactiva «Secure Boot», guarda y vuelve a la pantalla. Si prefieres dejarlo activado, «IA» usa el procesador. |
| «El controlador NVIDIA de este sistema es anterior al que «IA» necesita …» | Para usar la tarjeta, el servidor necesita Debian 13 o una versión LTS de Ubuntu desde la 22.04. |
| «El controlador NVIDIA de este servidor es la versión …» | Actualiza tú el controlador, a la versión 550 o posterior, y vuelve a la pantalla. Las tarjetas antiguas, de capacidad de cómputo 5.0 a 6.2, necesitan la 570. |

#### Qué modelo usa la tarjeta

En una NVIDIA de 8 GB o más, {guilabel}`Revisar` marca Gemma 4 E4B. En las demás, y sin tarjeta, marca Gemma 4 E2B. Puedes elegir otro: {ref}`la lista <ia-modelo>` dice cuánta memoria pide cada uno. Los que dicen «APS Conecta no lo ha probado en una tarjeta gráfica.» no se han probado en una como la tuya.

La tarjeta recibe primero el modelo que escribe, después el que busca por significado y al final el de voz. El que no cabe completo usa el procesador. Por ejemplo, con 8 GB, Gemma 4 E4B va en la tarjeta y la búsqueda por significado, en el procesador.

#### Agregar una tarjeta después

El asistente ofrece instalar lo que falta solo antes de instalar la suite. Si agregas una NVIDIA después, instala tú [el controlador](https://github.com/ollama/ollama/blob/v0.40.16/docs/gpu.mdx) y el [NVIDIA Container Toolkit](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html), configurado para Docker. El controlador debe ser la versión 550 o posterior (570 en las tarjetas antiguas, de capacidad de cómputo 5.0 a 6.2). El que trae Debian 12 no alcanza.

1. Instala la tarjeta y enciende el servidor. La suite empieza a usarla sola, con el mismo modelo.
2. Si la tarjeta puede con Gemma 4 E4B, quienes administran la suite reciben el aviso ««IA» puede usar un modelo mejor». {ref}`Cambia el modelo <ia-modelo>` si quieres: la suite no lo cambia ni descarga nada por su cuenta.

Si no puede usar la tarjeta, «IA» sigue en el procesador y lo intenta de nuevo cuando el servidor se reinicie.
Si quitas la tarjeta, «IA» vuelve al procesador. Si el modelo en uso solo cabía en ella, pasa a Gemma 4 E2B y avisa.

## Pasos

(instalar-gestion-aio-comando)=
### 1. Ejecuta el comando

1. En el servidor, ejecuta:

   ```console
   curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
   ```

2. Espera la línea «Abre este enlace en un computador o teléfono conectado a la red del establecimiento:». Debajo están el enlace del asistente, su código QR y la huella SHA-256 de su certificado.

Si tu computador está en otra red, sigue las instrucciones del túnel SSH que aparecen ahí.

Antes de descargar la suite, el comando prueba su puerta de entrada. Si otro programa usa el puerto 443 o el 80, lo nombra en una línea como estas y sigue. No tienes que hacer nada.

- «Este servidor ya usa el puerto 443 con Nginx. La suite lo comparte y Nginx sigue igual.»
- «Este servidor ya usa los puertos 80 y 443 con Nginx. La suite los comparte y Nginx sigue igual.»
- «Este servidor ya usa el puerto 80 con Apache2 y el 443 con Nginx. La suite los comparte y ambos siguen igual.»

Si no sabe qué programa es, dice «otro programa» y «ese programa».

Si una instalación nueva falla antes de mostrar el enlace, el comando dice por qué, escribe «Deshaciendo la instalación...» y quita lo que puso en el servidor. Termina con «El servidor quedó como estaba.» o con la lista de lo que no pudo quitar. {ref}`instalar-gestion-aio-problemas` explica cada mensaje.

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

1. Si el servidor que la tiene todavía funciona, {ref}`libera el nombre <instalar-gestion-aio-liberar-el-nombre>` en él. Si no, {doc}`pide a APS Conecta </proyecto/resolver-un-problema>` que la libere. La instalación anterior la pierde.
2. Cuando quede libre, presiona {guilabel}`Reintentar`.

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
5. Muestra a quien administra la red la línea «Las videollamadas usan el puerto … (TCP y UDP) de este servidor: dale este dato a quien administra la red del establecimiento.».

(instalar-gestion-aio-router)=
Si dice «Este equipo no logra abrir https://…», la suite funciona, pero la red no deja llegar a ella:

1. En el router, agrega `gestion.apsconecta.cl` como excepción a la protección contra «DNS rebinding».
2. Vuelve a conectar el computador a la red.
3. Espera. La página lo comprueba cada 15 segundos.

Si APS Conecta acaba de liberar tu dirección, espera unos minutos antes de tocar el router. Si sigue igual, revisa que ningún cortafuegos de la red bloquee el puerto 443 entre ese computador y el servidor.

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

La suite se actualiza sola de noche, después de la copia de seguridad. Si no quieres esperar, ejecuta el mismo comando y, en el menú, presiona {kbd}`Enter`:

- Si hay una versión nueva, la actualización comienza de inmediato. Primero se hace la copia de seguridad. La suite no está disponible mientras tanto y vuelve sola cuando termina.
- Si esa versión se publicó hace menos de un día, puede llegar en una de las noches siguientes.
- Si ya tienes la última versión, el comando muestra la dirección de la suite y la versión instalada, y dice que las actualizaciones son automáticas.

Una actualización conserva los archivos, las cuentas como están en {guilabel}`Cuentas`, los permisos que agregaste, el destino de las copias y el modelo de «IA» en uso, si el servidor puede correrlo.

Si necesitas ayuda, {doc}`/proyecto/resolver-un-problema` dice cómo pedirla. El registro del asistente se lee con `sudo journalctl -u aps-provisionador`.

### Quita la suite

El mismo menú permite desinstalarla. {doc}`/administracion/desinstalar` explica qué hacer antes, qué se conserva y cómo volver a instalarla con sus datos.

(instalar-gestion-aio-liberar-el-nombre)=
### Liberar el nombre

El nombre es la dirección de la suite, `<centro>.gestion.apsconecta.cl`, y solo un servidor puede tenerlo. Si vas a instalar la suite en otro servidor, o a retirar este, libera el nombre en el servidor que lo tiene.

Si ese servidor ya no funciona, {ref}`pide a APS Conecta que lo libere <instalar-gestion-aio-liberar>`. Si vas a {ref}`restaurar una copia en el servidor nuevo <copias-restaurar>`, no tienes que liberarlo: el asistente lo trae.

1. En el servidor, ejecuta:

   ```console
   sudo aps-conecta liberar
   ```

2. El comando pregunta «¿Liberar el nombre …? La dirección dejará de responder y su certificado no se renovará. (s/N)». Escribe «s» y presiona {kbd}`Enter`. Con cualquier otra respuesta, también «S» o «sí», dice «No se liberó el nombre.» y no cambia nada.
3. Espera la línea «Se liberó el nombre de ….».

En unos minutos la dirección deja de responder y el personal ya no puede entrar a la suite. Este servidor no puede recuperar el nombre: para volver a usarlo, hay que desinstalar la suite e instalarla otra vez, o instalarla en otro servidor.

Los archivos, las cuentas y las copias de seguridad siguen en el servidor: este comando no borra ninguno. Tampoco sirve para {doc}`desinstalar la suite </administracion/desinstalar>`. Eso se hace con `sudo aps-conecta desinstalar`, que también libera el nombre.

Si el comando dice otra cosa, busca el mensaje en esta tabla. A veces sale antes una línea en inglés que empieza con `name service`: le sirve a APS Conecta si necesitas ayuda.

| Lo que ves | Qué hacer |
|---|---|
| «No se liberó el nombre: hay que confirmarlo en una terminal. Ábrela en el servidor y ejecuta: sudo aps-conecta liberar» | El comando no tenía una terminal donde preguntar, como en una tarea programada. Ejecútalo tú en una terminal del servidor. |
| «Ejecuta este comando como administrador: sudo aps-conecta No se cambió nada.» | Repite el comando con `sudo` delante. |
| «La instalación está en curso. Espera a que termine antes de liberar el nombre.» | Espera a que el asistente termine y repite el comando. |
| «Esta máquina no tiene un nombre reclamado.» | Nada: este servidor no tiene un nombre que liberar. |
| «No se pudo conectar con el servicio de nombres de APS Conecta. Revisa la conexión a internet del servidor y presiona «Reintentar».» | Aquí no hay un botón: comprueba que el servidor tenga internet, espera unos minutos y repite el comando. |
| «El servicio de nombres de APS Conecta rechazó la solicitud (HTTP …). Contacta a APS Conecta.» | Si el número es 401, el nombre ya no es de este servidor: se liberó antes o lo tiene otro. No hagas nada más. Con otro número, espera un minuto y repite el comando. Si vuelve a ocurrir, contacta a APS Conecta con todo lo que mostró el comando. |
| «No se encuentra la instalación de APS Conecta Gestión. Vuelve a ejecutar el instalador. No se cambió nada.» | Comprueba que estés en el servidor de la suite. Si lo es, ejecuta el {ref}`comando de instalación <instalar-gestion-aio-comando>` y después libera el nombre. |
| «La desinstalación está en curso y sigue sola. No apagues el servidor.», «La desinstalación está en pausa y espera tu respuesta en el navegador. No apagues el servidor.» o «La desinstalación se cortó. Sigue desde donde iba cuando abras el enlace, sin volver a preguntar.» | Alguien está desinstalando la suite, y eso también libera el nombre. Si está en pausa o se cortó, abre el enlace que muestra el comando. |
| «La desinstalación terminó. El informe quedó en ….» | Lee en el informe si el nombre quedó libre. |
| «la desinstalación no pudo terminar. Vuelve a ejecutar el comando.», «la página se está abriendo o cerrando. Espera un momento y vuelve a ejecutar el comando.», «no se pudo abrir la página de desinstalación, que quedó a medias. Vuelve a ejecutar el comando.» o «La página no responde. Revisa su registro con: journalctl -u aps-uninstall» | Espera un momento y repite el comando. Si vuelve a ocurrir, contacta a APS Conecta con el mensaje completo. |

(instalar-gestion-aio-problemas)=
## Problemas frecuentes

Busca aquí el mensaje con {kbd}`Ctrl+F`. Donde esta tabla dice «…», el comando pone un dato de tu servidor.

| Lo que ves | Qué hacer |
|---|---|
| «No se puede instalar aquí: el sistema de este servidor no permite que la suite comparta los puertos 443 y 80.» o «No se puede instalar aquí: otro programa usa el puerto …, y por la conexión de red de este servidor, como una VPN, la suite no puede compartirlo.» | Instala la suite en otro servidor. |
| «No se puede instalar aquí: el firewall de este servidor descarta las visitas que la puerta de entrada de la suite recibe.» | Muestra el mensaje a quien configuró el cortafuegos del servidor, o instala la suite en otro. Abrir el 443 y el 80 no lo corrige: ese cortafuegos descarta todo lo que no nombra. |
| «No se puede instalar aquí: la puerta de entrada de la suite no respondió en la prueba.», «No se puede instalar aquí: durante la prueba, el programa que usa el puerto … dejó de responder igual que antes.» o «No se puede instalar aquí: la prueba de la puerta de entrada de la suite no terminó.» | Repite el comando. Si vuelve a ocurrir, instala la suite en otro servidor, o contacta a APS Conecta con lo que muestra `sudo journalctl -t aps-conecta`. |
| «Otro programa de este servidor, el que usa el puerto …, dejó de responder igual que antes cuando partió la puerta de entrada de la suite. La puerta de entrada se cerró y ese programa tiene su puerto como antes. Presiona «Reintentar»; si vuelve a ocurrir, contacta a APS Conecta.» | Presiona {guilabel}`Reintentar`. Mientras tanto, la suite no abre y el otro programa funciona. |
| «No se puede instalar Docker en este servidor: habría que quitar paquetes que otro programa puede estar usando (…). Si nada los usa, quítalos con «apt-get remove …» y vuelve a ejecutar el instalador.», o lo mismo con `python3`, `openssl` o `qrencode` en vez de Docker | Pregunta a quien mantiene los otros programas del servidor si alguno usa esos paquetes. Si ninguno los usa, quítalos con la orden del mensaje, con `sudo` delante, y repite el comando. Si alguno los usa, instala la suite en otro servidor. |
| «este servidor tiene APS Conecta Gestión …, que esta versión no puede actualizar. Para tener la versión vigente, instálala en otro servidor. No se modificó nada.» | Tu servidor tiene la versión 1.4.0 o una anterior. Instala la suite en otro servidor. |
| «Este servidor no cumple los requisitos de APS Conecta Gestión. No se modificó nada.», con una línea por cada cosa que falta: «la arquitectura del procesador es …; se requiere x86_64», «tiene … GiB de memoria; se requieren al menos 6 GiB», «tiene … núcleo(s) de CPU; se requieren al menos 2», «tiene … GB libres en …; se requieren al menos 21 GB» o «Docker no está instalado y el instalador solo lo instala en Ubuntu, Debian o un sistema basado en ellos (este servidor tiene …)» | Libera espacio en el disco o instala Docker, si es lo que falta, y repite el comando. Si no, usa otro servidor. |
| «Docker conserva el volumen nextcloud_aio_mastercontainer de una instalación anterior de Nextcloud All-in-One, que el instalador no toca; elimínalo, o usa otro servidor, antes de volver a ejecutar el instalador», «Docker conserva el contenedor nextcloud-aio-mastercontainer de una instalación anterior de Nextcloud All-in-One, que el instalador no toca; elimínalo, o usa otro servidor, antes de volver a ejecutar el instalador» o «este servidor ya tiene otra instalación de Nextcloud All-in-One (imagen …), que el instalador no toca. Elimínala, o usa otro servidor, antes de volver a ejecutar el instalador. No se modificó nada.» | Usa otro servidor. Si no necesitas esa instalación, elimínala y repite el comando. |
| «no se pudo descargar …. Revisa la conexión a internet del servidor y vuelve a ejecutar el instalador.», «no se pudo descargar la clave de los paquetes de Docker. Revisa la conexión a internet del servidor.», «no se pudo descargar la puerta de entrada de la suite. Revisa la conexión a internet y vuelve a ejecutar el instalador.», «no se pudo descargar el contenedor maestro. Revisa la conexión a internet y vuelve a ejecutar el instalador.», «el paquete descargado no coincide con su suma de verificación. No se instaló nada; vuelve a ejecutar el instalador.» o «la instalación se interrumpió.» | Comprueba que el servidor tenga internet y repite el comando. |
| «no se pudo instalar … con apt-get. Revisa el mensaje anterior y vuelve a ejecutar el instalador.» o «instala … con el gestor de paquetes de este sistema y vuelve a ejecutar el instalador.» | Haz lo que dice el mensaje y repite el comando. |
| «ejecuta el instalador como administrador: …», «este archivo es la copia del repositorio y no trae la suma del paquete. Usa el instalador publicado en …» o «este servidor tiene APS Conecta Gestión …, una versión más nueva que …. Usa el instalador de la versión vigente: … No se modificó nada.» | Copia completo el comando de {ref}`instalar-gestion-aio-comando`, también `sudo`. |
| «Docker no responde en este servidor. Revisa: systemctl status docker. Después, vuelve a ejecutar el instalador.», «no se pudieron elegir los puertos de la suite. Revisa el mensaje anterior y vuelve a ejecutar el instalador.», «no se pudo iniciar el contenedor maestro. Revisa que el puerto … esté libre y vuelve a ejecutar el instalador.», «no se pudo reiniciar el contenedor maestro. Revisa el mensaje anterior y vuelve a ejecutar el instalador.», «no se pudo iniciar el Provisionador. Revisa su registro con: journalctl -u aps-provisionador», «El Provisionador no responde. Revisa su registro con: journalctl -u aps-provisionador», «no se pudo activar la revisión del modelo de «IA» al iniciar el servidor. Revisa: systemctl status aps-model» o «el paquete no indica la imagen del contenedor maestro. Infórmalo a APS Conecta.» | Repite el comando. En una instalación nueva, busca por sí solo otro puerto si uno está ocupado. Si vuelve a ocurrir, contacta a APS Conecta con el mensaje completo. |
| «Esto sigue en el servidor; lo demás quedó como estaba:» | Busca en esta tabla cada línea de la lista. Si no está, o es el nombre de una carpeta o de un paquete, contacta a APS Conecta con la lista. |
| «Las reglas de red de la prueba, hasta que el servidor se reinicie» | Reinicia el servidor cuando puedas. |
| «Docker: ya tiene algo más, …» o «…: apt-get lo actualizó» | Nada. Docker se queda porque otro programa lo usa, y el paquete, en su versión nueva. |
| «…: lo que había ahí está en …» | Copia a la primera ruta lo que hay en la segunda. |
| «…, en Docker», «Lo que la suite creó en Docker», «Docker: no responde», «La tarjeta de red docker0» o «El grupo docker» | Contacta a APS Conecta con la lista. |
| «hay una copia de seguridad, una restauración o una actualización en curso. Espera a que termine y vuelve a ejecutar el instalador. No se modificó nada.», «Hay otra tarea en curso: la copia de seguridad y la actualización nocturnas. Espera a que termine y vuelve a ejecutar el instalador. No se modificó nada.», a veces con otra tarea, o «La suite se está actualizando. Espera a que termine y vuelve a ejecutar el instalador. No se modificó nada.» | Espera a que termine y repite el comando. Si además dice «Si la copia nocturna quedó atascada, ejecuta «sudo aps-conecta destrabar» en el servidor.» y lleva muchas horas, ejecuta esa orden. |
| «este servidor está volviendo a la versión anterior. Termina primero con «sudo aps-conecta». Después, vuelve a ejecutar el instalador. No se modificó nada.» o «El servidor está volviendo a la versión anterior. Si eso se cortó, ejecuta «sudo aps-conecta» en el servidor.» | Ejecuta `sudo aps-conecta` y espera a que termine. |
| «Este enlace ya se usó o fue reemplazado. …» | Repite el comando y abre el enlace nuevo. |
| «La dirección … ya está en uso por otra instalación. …» | {ref}`Pide que liberen la dirección <instalar-gestion-aio-liberar>`. |
| «Línea …: «Secretario/a de Dirección» es un cargo del equipo directivo y no va en un sector o unidad, porque su jefatura podría cambiar la contraseña de esta persona. Deja vacía la columna «Sector o unidad».» | Borra el sector o la unidad de esa línea de la planilla y súbela de nuevo. |
| Un disco aparece como «No disponible» | Lee el motivo bajo su nombre. Necesita espacio libre y formato ext4, xfs o btrfs; uno USB sirve solo para las copias. |
| Falta un disco en {guilabel}`Almacenamiento` | Si está cifrado, desbloquéalo; si es LVM o RAID, actívalo. Después vuelve a abrir el paso. |
| «El modelo … que publica Ollama ya no es el que fija esta versión de APS Conecta Gestión, …» | Desmarca «IA» para terminar la instalación y contacta a APS Conecta. |
| «Este equipo no logra abrir https://…» | {ref}`Revisa la red <instalar-gestion-aio-router>`. |
| «Error: las actualizaciones automáticas de este servidor están pausadas, o su copia de seguridad diaria está apagada. Quita la pausa en «Administración de la suite» y vuelve a ejecutar el instalador. No se modificó nada.» | Quita la pausa en «Administración de la suite», o activa la copia en la página de AIO, y repite el comando. |
| «No se pudo confirmar el cierre del asistente. …» | Repite el comando: te da un enlace nuevo o la ruta del archivo de contraseñas. |
