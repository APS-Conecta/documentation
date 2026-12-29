---
tipo: explicacion
audiencia: administracion
apps: [gestion-aio, files-upload-guard, files-fulltextsearch]
resumen: "El instalador de la suite: el arranque de una línea, el contenedor maestro, las aplicaciones y la actualización."
---
# AIO

## Contexto

APS Conecta Gestión se instala con APS Conecta Gestión AIO, un fork de [Nextcloud All-in-One](https://github.com/nextcloud/all-in-one) que APS Conecta mantiene para los CESFAM y la red de atención primaria de Chile, junto con el paquete del host, el Provisionador y la lista de aplicaciones de la suite, en el repositorio [APS-Conecta/gestion-aio](https://github.com/APS-Conecta/gestion-aio) — el repositorio APS-Conecta/AIO fue su primera casa y se eliminó una vez absorbido. Nextcloud GmbH no lo produce, no lo patrocina ni lo respalda.

Las páginas de {doc}`instalación </administracion/instalacion/index>`, tejidas del manual de {vendor}`Nextcloud`, llevan el aviso «En APS Conecta Gestión esto difiere» y remiten a esta página. Un establecimiento instala una etiqueta publicada de la suite, nunca una rama: el contenedor maestro de esa etiqueta crea y administra todos los contenedores, y el Provisionador configura después el establecimiento con los pasos de instalación.

La instalación completa es una línea en el servidor y el Provisionador en el navegador, descritos paso a paso en {doc}`/administracion/instalar-gestion-aio`. Esta página explica el diseño del instalador, lo que cambia y sus límites.

## Diseño

### El arranque de una línea

```console
curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
```

El ancla de confianza es el arranque que la publicación entrega por TLS: la publicación escribe en él su etiqueta y la suma sha256 de su paquete. El arranque verifica esa suma en la descarga antes de desempacar nada, y desempaca el paquete en una carpeta aparte que, completa, toma el lugar de `/opt/aps-conecta/gestion`. La copia del repositorio no instala: lleva la etiqueta y la suma vacías, y se niega a ejecutar.

Después, el mismo comando instala Docker Engine desde los paquetes oficiales de Docker si falta, prueba la {ref}`puerta de entrada <aio-puerta-de-entrada>`, inicia el contenedor maestro y el Provisionador, e imprime el enlace de un solo uso. El Provisionador, el asistente web que abre ese enlace, recorre las pantallas «Centro», «Dirección», «Equipos», «Almacenamiento», «Revisar» y «Listo».

Una instalación nueva que falla o se corta antes de imprimir el enlace quita lo que puso en el servidor, también Docker si lo instaló ella.

(aio-puerta-de-entrada)=
### La puerta de entrada y los puertos

La suite comparte los puertos 443 y 80 del servidor con cualquier otro programa que los use. Lo hace su puerta de entrada, el contenedor `nextcloud-aio-entrance`, que está en todos los servidores. Lee el nombre que pide cada visita, sin descifrarla: el de la suite va al proxy Caddy, o desde el 80 a su dirección segura, y lo demás va al otro programa, que recibe la dirección de la visita. {doc}`/administracion/arquitectura` dice de qué está hecha y cuáles son sus límites.

El comando la prueba antes de descargar la suite. Si no funciona en ese servidor, o si el otro programa deja de responder como antes, la instalación se deshace y el comando dice por qué. El paso «Inicio de la suite» vuelve a comparar las respuestas de ese programa: si cambian, cierra la puerta de entrada y termina con error.

Los demás puertos los elige el comando antes de iniciar el primer contenedor, y los guarda en `/var/lib/aps-conecta/ports`. Si otro programa tiene el habitual, toma el siguiente libre. Una actualización, un reinicio o ejecutar de nuevo el comando los conservan.

| Nombre en el archivo | Puerto habitual | Para qué |
|---|---|---|
| `aio` | 8080 | La página de AIO |
| `page` | 8081 | El asistente y la página de la desinstalación |
| `calls` | 3478 | Las videollamadas, por TCP y UDP |

{ref}`instalar-gestion-aio-puertos` lista los que la red del establecimiento debe permitir. `sudo aps-conecta` revisa la puerta de entrada con los demás contenedores: si no está en marcha, la nombra `entrance` y ofrece reiniciar la suite.

### Revisión del servidor

Antes de cambiar nada, el comando revisa el servidor: el procesador x86_64, la memoria, los núcleos de CPU, el espacio libre en `/var/lib/docker` (o en `/var/lib`, si esa carpeta no existe) y, si falta Docker, un sistema basado en Ubuntu o Debian, los únicos donde el comando lo instala. Un servidor que no cumple se rechaza con una línea por cada requisito que falta, sin modificar nada; {doc}`/administracion/instalar-gestion-aio` explica cada línea.

Otra instalación de Nextcloud All-in-One, o el volumen `nextcloud_aio_mastercontainer` que dejó, detiene la instalación sin modificar nada: elimínala o usa otro servidor. Un servidor con una versión de la suite más nueva que la del comando tampoco se modifica. Si falta la carpeta `/opt/aps-conecta/gestion` de una instalación de la misma versión, ejecutar de nuevo el comando la repone.

### El contenedor maestro

Nextcloud AIO administra Docker hablando directamente con su socket: un solo contenedor, iniciado con un solo comando, crea y administra todos los contenedores de la instalación.

En la suite ese contenedor es `nextcloud-aio-mastercontainer`, el contenedor maestro. Sirve en el puerto 8080, o en el siguiente libre, su interfaz web, la página de AIO, y administra los demás contenedores con las imágenes que fija la versión: las oficiales de `php/containers.json`, por su resumen; las propias de la suite, entre ellas el servidor de aplicaciones, Borg, el proxy Caddy y la puerta de entrada; y las de los contenedores comunitarios «ollama», «speech» y «reader» de «IA». Conserva el nombre de upstream, como los contenedores que crea, `nextcloud-aio-*`.

La orden `docker run` del contenedor maestro está en `aps/bootstrap/mastercontainer.sh`, el único código que lo inicia, y no se escribe a mano. Usa la imagen `ghcr.io/aps-conecta/gestion-mastercontainer`, fijada por su resumen en el paquete de la versión, en lugar de `ghcr.io/nextcloud-releases/all-in-one:latest`, y publica un solo puerto, el de la página de AIO.

La configuración del contenedor maestro vive en el volumen `nextcloud_aio_mastercontainer` y sobrevive a la eliminación del contenedor. El contenedor web no guarda estado: el contenedor maestro lo reconstruye desde esa configuración en cada inicio.

El contenedor maestro nunca vuelve a crear un contenedor que todavía existe. Por eso un directorio del host montado en un contenedor queda fijado al crear el contenedor: cambiarlo no mueve el montaje hasta recrear ese contenedor.

Mientras la suite está en ejecución, el inicio de sesión directo en la página de AIO queda bloqueado. La página muestra «El inicio de sesión directo está bloqueado porque APS Conecta Gestión está en ejecución.» y ofrece el «enlace de inicio de sesión desde APS Conecta Gestión» para desbloquearlo.

El paso «Inicio de la suite» del Provisionador pide a AIO, por su página, que inicie los contenedores, y lee la respuesta a medida que llega: el «Registro de la instalación» anota cada contenedor cuya imagen AIO empieza a descargar y cada cambio de estado de los contenedores. El paso da por iniciada la suite cuando la respuesta de AIO llega completa, y después espera hasta 15 minutos a que todos los contenedores estén en ejecución. Una respuesta que no avanza durante 15 minutos termina el paso con error.

Si el Provisionador se reinicia durante el inicio, AIO continúa el inicio que recibió, y el paso lo espera, hasta 15 minutos, en lugar de pedir otro.

(una-etiqueta-veinte-imagenes)=
### Imágenes de una versión

La publicación de una versión construye desde su commit las ocho imágenes propias de la suite —el contenedor maestro, el servidor de aplicaciones, Borg, el proxy Caddy, la puerta de entrada, el contenedor que publica la dirección interna del servidor, y «speech» y «reader», de «IA»— y comprueba que cada imagen oficial de `php/containers.json` esté fijada por su resumen al conjunto de upstream v14.4.3. El paquete de la versión lista esas imágenes en `images.lock`, cada una por su resumen.

El contenedor maestro descarga cada imagen de su `php/containers.json` por el resumen que la versión fija en ese archivo.

(lo-que-cambia-el-fork)=
### Servicios incluidos

La suite enciende, con los interruptores de AIO, los componentes Talk, Euro-Office, Imaginary, ClamAV (antivirus) y Búsqueda de texto completo, y el Grabador de Talk en un servidor con al menos 4 núcleos de CPU y 8 GiB de memoria. Los demás contenedores opcionales de AIO, HaRP entre ellos, quedan apagados.

La administración dimensiona el servidor según las personas activas, las aplicaciones y la actividad. Los [requisitos oficiales de Nextcloud 34](https://github.com/nextcloud/documentation/blob/655c01bf5cd7b71dca088b67f701b74c1aa74b0d/admin_manual/installation/system_requirements.rst#L66) describen la memoria por proceso.

La dirección de la suite es el nombre del establecimiento, `<slug>.gestion.apsconecta.cl`, que el Provisionador obtiene en «Dirección» del servicio de nombres de APS Conecta. La administración aplica las actualizaciones mediante la versión de la suite y conserva el control de la instalación.

### Las aplicaciones

Las aplicaciones propias y los forks vienen en la imagen de la suite; las de tienda llegan de la tienda de aplicaciones de {vendor}`Nextcloud`. `aps/pins.json`, en gestion-aio, es la única lista de las aplicaciones que la suite agrega, y cada fila nombra su propio canal.

- **Propias y forks** — Inicio (IntraVox), Epidemiología, Territorio, Protección de cargas de archivos, Búsqueda en archivos, Euro-Office y Menú personalizado (Custom Menu) se instalan sin pregunta. Cada una viene en la versión que fija `aps/pins.json`, en gestion-aio. Su publicación se comprueba al construir la imagen, antes de desempacarla: la clave de aplicaciones de la suite firmó su `SHA256SUMS`, que lleva la suma del paquete, y el paquete contiene solo la carpeta de la aplicación, en la versión que nombra su etiqueta.
- **De tienda** — Carpetas de equipo, Calendario y Contactos llegan de la tienda de aplicaciones abierta de Nextcloud, como en Nextcloud sin modificar. Las aplicaciones de los componentes (Talk, Euro-Office, el antivirus y la búsqueda de texto completo) las instala AIO con el interruptor de cada componente, salvo el proveedor de archivos de la búsqueda y el conector de Euro-Office, que los forks de esa lista reemplazan.
- **Opcionales** — La lista «Aplicaciones opcionales» de la pantalla «Revisar» ofrece Farmacia, Estadística, Tótem y Recursos Humanos, todas desmarcadas. También vienen en la imagen, y una aplicación no marcada queda sin activar. «IA» se activa con su propia casilla, «IA», en la misma pantalla.

Cada vez que inicia, el contenedor de Nextcloud copia las aplicaciones propias y los forks de la imagen a su carpeta de aplicaciones y actualiza las que ya están instaladas; el paso «Aplicaciones» del Provisionador las activa. Para cambiar de versión una aplicación propia o un fork, actualiza la suite.

### Credenciales y cuentas

El Provisionador entrega al contenedor de Nextcloud la primera contraseña de cada cuenta por la entrada estándar, y `occ user:add` la lee de su entorno (`--password-from-env`), no de la línea de órdenes. El archivo de contraseñas solo lo puede leer root en el servidor; «Listo» lo entrega.

El aprovisionamiento crea las cuentas y los grupos del establecimiento y conserva los documentos existentes. Las carpetas personales nuevas comienzan sin documentos de ejemplo. Las carpetas de equipo mantienen su organización y sus permisos.

### Copias de seguridad

La copia de la instancia es la de AIO, basada en BorgBackup: incremental, comprimida y cifrada. La clave de cifrado aparece en la página de AIO, y sin ella no se restaura ninguna copia.

El paso «Copias de seguridad» del Provisionador programa la copia nocturna de AIO a las 06:00 UTC (las 02:00 o las 03:00 en Chile continental) en el destino elegido en «Almacenamiento»: la carpeta de copias de seguridad del servidor, `/var/backups/aps-conecta`; la carpeta `aps-conecta/copias` de un disco de copias; o un repositorio en otro computador por SSH. El paso prueba el destino antes de entregarlo a AIO; después de «Listo», la página de AIO lo administra. El archivo de contraseñas guarda la contraseña de cifrado de la copia.

La copia detiene los contenedores en ejecución mientras se crea: la suite queda sin servicio durante esa ventana. El botón «Crear copia de seguridad» lo advierte con «Esto detendrá todos los contenedores en ejecución y creará la copia de seguridad.».

La restauración de la base de datos se detiene ante el primer error SQL y conserva la marca `import.failed`. El siguiente inicio exige recuperar un respaldo válido. Revisa `sudo docker logs --tail 80 nextcloud-aio-database` y restaura una copia desde la página de AIO.

En la carpeta `/var/backups/aps-conecta`, la copia queda en el disco del sistema, junto con la instancia: cópiela fuera del servidor. Durante la instalación, «Almacenamiento» ofrece en su lugar un disco de copias u otro computador. El mapa base no se respalda porque no está en el servidor: el navegador carga las teselas de OpenStreetMap.

Una copia hecha por un Nextcloud AIO sin modificar, o por la versión 1.4.0 de la suite o una anterior, no se restaura en la suite. Tras una reinstalación, el contenedor maestro nuevo no puede reutilizar el repositorio de copias anterior.

### Actualizaciones

Cada versión de la suite se publica primero como candidata, una versión previa que pasa a «Latest» después de que la prueba de aceptación la instala en una máquina Debian 12 limpia; una candidata que no pasa se retira junto con su etiqueta.

La suite se actualiza sola: de noche, después de la copia de seguridad, AIO instala la versión nueva cuando la hay. La versión 1.4.0 y las anteriores no se actualizan a la vigente: el comando de instalación lo dice y no cambia nada. En un servidor instalado, el comando de instalación de una versión nueva inicia de inmediato esa misma actualización. Con la misma versión, o con una anterior, muestra la dirección de la suite y la versión instalada, y dice que las actualizaciones son automáticas. {doc}`/administracion/instalar-gestion-aio` describe lo que se conserva.

Las aplicaciones de la tienda también se actualizan de noche, después de la copia. Las aplicaciones propias y los forks se mueven solo con una versión de la suite.

### La frontera con el aprovisionamiento

El contenedor maestro termina donde empieza el Provisionador. Al presionar «Instalar» en «Revisar», el Provisionador ejecuta los pasos de instalación de `aps/provisionador/steps/`, cada uno después de los pasos que necesita: el paso «Inicio de la suite» hace que el contenedor maestro inicie los contenedores, y los pasos que configuran Nextcloud ejecutan sus comandos en la instancia en marcha por `docker exec`, hasta «Listo». El aprovisionamiento se describe en {doc}`/administracion/aprovisionamiento`.

### Datos y registro de Nextcloud

Dentro del contenedor `nextcloud-aio-nextcloud`, la suite utiliza `/mnt/ncdata` para los datos y `/var/www/html/data/nextcloud.log` para el registro de Nextcloud. En el servidor, esa carpeta de datos es el volumen `nextcloud_aio_nextcloud_data` de AIO o, si «Almacenamiento» llevó los archivos del personal a otro disco, la carpeta de ese disco. Consulta los valores configurados en tu instalación:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ config:system:get datadirectory
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ config:system:get logfile
```

Después de una transferencia administrativa directa de archivos, actualiza su registro. Sustituye `USER` y `FOLDER` por la cuenta y la carpeta correspondientes:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ files:scan --path='USER/files/FOLDER'
```

### Carpeta de instalación

El comando de instalación desempaca el paquete de la versión en `/opt/aps-conecta/gestion`. El Provisionador guarda su estado en `/var/lib/aps-conecta/provisionador`.

### Antivirus de archivos

AIO instala la aplicación del antivirus con el interruptor del componente ClamAV, y el paso «Pasos de la suite» del Provisionador hace que borre lo que encuentre infectado. Cada carga se analiza antes de aceptarse; ClamAV analiza como máximo 2000 MiB de cada archivo, como lo configura AIO. La suite conserva el límite de AIO para las cargas sin fragmentar, `NEXTCLOUD_UPLOAD_LIMIT`, en su valor predeterminado, `1G` (1 GiB): rige para las cargas públicas, y una sesión iniciada carga archivos mayores por fragmentos desde el navegador y los clientes.

El analizador rechaza los archivos infectados; ante un rechazo de contenido, revisa el archivo. Si ClamAV no responde dentro de 90 segundos cuando se inicia Nextcloud, AIO desactiva la aplicación del antivirus y lo notifica a la administración con «¡ClamAV no se inició a tiempo!». Revisa los registros en el servidor con `sudo docker logs --tail 100 nextcloud-aio-clamav`; con ClamAV en marcha, el siguiente inicio de Nextcloud vuelve a activar la aplicación.

La protección de cargas viene en la imagen de la suite y conserva el archivo anterior cuando una sustitución se rechaza. La carga requiere una ubicación temporal con permiso de creación; revisa ese permiso si una carpeta compartida permite actualizar archivos y rechaza la operación. Ante un error HTTP 500, comprueba el resultado en Archivos antes de repetir la carga.

### Búsqueda en documentos

AIO instala la búsqueda de texto completo con el interruptor de su componente: el contenedor de Elasticsearch y las aplicaciones `fulltextsearch`, `fulltextsearch_elasticsearch` y `files_fulltextsearch`. El proveedor de archivos, `files_fulltextsearch`, es un fork de la suite, que reemplaza la copia de la tienda que instala AIO: viene en la imagen de la suite, con la corrección para identificadores de usuario que contienen puntos. El paso «Pasos de la suite» construye el índice con el comando de Nextcloud, y el trabajo de índice que ejecuta el cron de AIO lo mantiene al día.

### Configuración y revisión de llamadas

AIO configura Talk con el interruptor de su componente: en cada inicio de Nextcloud registra como servidor TURN y STUN la dirección de la suite en el {ref}`puerto de las videollamadas <aio-puerta-de-entrada>`, que publica el contenedor de Talk, y como servidor de señalización la ruta `/standalone-signaling/` de esa dirección.

La política TURN controla los destinos del relé y conserva las excepciones internas de Talk. La administración valida las llamadas desde cada red del establecimiento.

La aceptación de cada versión une a dos cuentas del personal, cada una en su navegador, a una misma llamada de Talk en la dirección de la suite, por HTTPS, y comprueba que cada navegador decodifica el audio del otro.

## Compromisos y límites

Con el Grabador de Talk encendido, el inicio de Nextcloud espera, sin plazo, a que responda el servidor de grabación de AIO, y después lo registra en Talk.

- **Mensajes en inglés.** La página de AIO muestra en inglés los textos que el fork no traduce; `aps/keep-list.txt` declara cada archivo cuyos textos traduce al español.
- **Red al instalar o actualizar.** El paso «Aplicaciones» nombra con su causa cada aplicación que no logra instalar, mientras instala las demás, y «Reintentar» instala las que fallaron. Revisa la conexión antes de presionar «Reintentar».
- **Montajes fijados.** Un directorio del host montado en un contenedor cambia solo al recrear ese contenedor.
- **Copias.** La copia nocturna detiene la suite mientras corre y, en la carpeta `/var/backups/aps-conecta`, comparte disco con la instancia. Su hora en Chile se desplaza una hora con cada cambio de horario.
- **Panel de registros.** Tras una actualización, un navegador con la hoja de estilos anterior en caché muestra el panel de registros de la página de AIO con la paleta previa hasta revalidarla, y un refresco forzado lo corrige: la página de AIO pide su hoja de estilos en la misma URL que upstream, `style.css?v14`.
- **Arquitectura.** La suite se instala solo en servidores x86-64.
- **Documentación.** La de la instalación y la actualización está en {doc}`/administracion/instalar-gestion-aio`; la de Nextcloud AIO upstream vive en su propio repositorio.
