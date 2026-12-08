---
tipo: explicacion
audiencia: administracion
apps: [gestion-aio, files-upload-guard, files-fulltextsearch]
resumen: "El instalador de la suite: el arranque de una línea, el asistente, las aplicaciones desde sus publicaciones firmadas, el candado y la actualización."
---
# AIO

## Contexto

APS Conecta Gestión se instala con APS Conecta Gestión AIO, un fork de [Nextcloud All-in-One](https://github.com/nextcloud/all-in-one) que APS Conecta mantiene para los CESFAM y la red de atención primaria de Chile, junto con el paquete del host, el Provisionador y el manifiesto de la suite, en el repositorio [APS-Conecta/gestion-aio](https://github.com/APS-Conecta/gestion-aio) — el repositorio APS-Conecta/AIO fue su primera casa y se eliminó una vez absorbido. Nextcloud GmbH no lo produce, no lo patrocina ni lo respalda.

Las páginas de {doc}`instalación </administracion/instalacion/index>`, tejidas del manual de {vendor}`Nextcloud`, llevan el aviso «En APS Conecta Gestión esto difiere» y remiten a esta página. Un establecimiento instala una etiqueta publicada de la suite, nunca una rama: el asistente de esa etiqueta crea y administra todos los contenedores, y el Provisionador configura después el establecimiento con los pasos de instalación.

La instalación completa es una línea en el servidor y el Provisionador en el navegador, descritos paso a paso en {doc}`/administracion/instalar-gestion-aio`. Esta página explica el diseño del instalador, lo que cambia y sus límites.

## Diseño

### El arranque de una línea

```console
curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
```

El ancla de confianza es el arranque que la publicación entrega por TLS: la publicación escribe en él su etiqueta y la suma sha256 de su paquete. El arranque verifica esa suma en la descarga antes de desempacar nada, y desempaca el paquete en una carpeta aparte que, completa, toma el lugar de `/opt/aps-conecta/gestion`. La copia del repositorio no instala: lleva la etiqueta y la suma vacías, y se niega a ejecutar.

Después, el mismo comando instala Docker Engine desde los paquetes oficiales de Docker si falta, inicia el contenedor maestro y el Provisionador, e imprime el enlace de un solo uso. El Provisionador, el asistente web que abre ese enlace, recorre las pantallas «Centro», «Dirección», «Equipos», «Almacenamiento», «Revisar» y «Listo».

### Revisión del servidor

Antes de cambiar nada, el comando revisa el servidor: el procesador x86_64, la memoria, los núcleos de CPU, el espacio libre en `/var/lib/docker` (o en `/var/lib`, si Docker no está instalado) y, si falta Docker, un sistema basado en Ubuntu o Debian, los únicos donde el comando lo instala. Un servidor que no cumple se rechaza con una línea por cada requisito que falta, sin modificar nada; {doc}`/administracion/instalar-gestion-aio` explica cada línea.

Otra instalación de Nextcloud All-in-One, o el volumen `nextcloud_aio_mastercontainer` que dejó, detiene la instalación sin modificar nada: elimínela o use otro servidor. Un servidor con una versión de la suite más nueva que la del comando tampoco se modifica. Si falta la carpeta `/opt/aps-conecta/gestion` de una instalación de la misma versión, ejecutar de nuevo el comando la repone.

### El contenedor maestro

Nextcloud AIO administra Docker hablando directamente con su socket: un solo contenedor, iniciado con un solo comando, crea y administra todos los contenedores de la instalación.

En la suite ese contenedor es `nextcloud-aio-mastercontainer`, que la interfaz llama «el asistente» («Registros del asistente»). Sirve su interfaz web en el puerto 8080 y administra los demás contenedores con las imágenes que fija la versión: las oficiales de `php/containers.json`, por su resumen; las propias de la suite para Nextcloud, Borg y el proxy Caddy; y las de los contenedores comunitarios «ollama» y «speech» de la IA local. Conserva el nombre de upstream, como los contenedores que crea, `nextcloud-aio-*`.

La orden `docker run` del asistente está en `aps/bootstrap/mastercontainer.sh`, el único código que lo inicia, y no se escribe a mano. Usa la imagen `ghcr.io/aps-conecta/gestion-mastercontainer`, fijada por su resumen en el paquete de la versión, en lugar de `ghcr.io/nextcloud-releases/all-in-one:latest`, y publica los puertos 80, 8080 y 8443, como upstream.

La configuración del asistente vive en el volumen `nextcloud_aio_mastercontainer` y sobrevive a la eliminación del contenedor. El contenedor web no guarda estado: el asistente lo reconstruye desde esa configuración en cada inicio.

El asistente nunca vuelve a crear un contenedor que todavía existe. Por eso un directorio del host montado en un contenedor queda fijado al crear el contenedor: cambiarlo no mueve el montaje hasta recrear ese contenedor.

Mientras la suite está en ejecución, el inicio de sesión directo en el asistente queda bloqueado. El asistente muestra «El inicio de sesión está bloqueado porque la suite está en ejecución.» y remite al inicio de sesión automático desde la administración de APS Conecta Gestión.

La consola confirma el resultado final del asistente antes de informar que inició la suite. Una descarga lenta continúa mientras avance; la espera se detiene tras 20 minutos sin avances de descarga ni cambios nuevos de estado de los contenedores. El instalador recupera una sesión vencida una vez.

Si la conexión se interrumpe, revise el estado en el asistente antes de iniciar otra vez: la operación puede continuar en el servidor. La consola conserva la causa del fallo cuando recibe un resultado final de error.

(una-etiqueta-veinte-imagenes)=
### Imágenes de una versión

La construcción obtiene el conjunto completo desde `php/containers.json` y los Dockerfiles de ejecución. Todas las imágenes se construyen desde un mismo commit y el manifiesto registra sus resúmenes. PostgreSQL se prueba antes de publicarse.

El asistente usa la etiqueta de su propia imagen para seleccionar las imágenes de los demás servicios. La publicación verifica el conjunto completo y conserva los resúmenes de las versiones publicadas.

(lo-que-cambia-el-fork)=
### Servicios incluidos

La suite enciende, con los interruptores de AIO, los componentes Talk, Euro-Office, Imaginary, ClamAV (antivirus) y Búsqueda de texto completo, y el Grabador de Talk en un servidor con al menos 4 núcleos de CPU y 8 GiB de memoria. Los demás contenedores opcionales de AIO, HaRP entre ellos, quedan apagados.

La administración dimensiona el servidor según las personas activas, las aplicaciones y la actividad. Los [requisitos oficiales de Nextcloud 34](https://github.com/nextcloud/documentation/blob/655c01bf5cd7b71dca088b67f701b74c1aa74b0d/admin_manual/installation/system_requirements.rst#L66) describen la memoria por proceso.

El establecimiento aporta su dominio o dirección IP. La administración aplica las actualizaciones mediante la versión de la suite y conserva el control de la instalación.

El asistente publica los puertos 80, 8080 y 8443; {doc}`/administracion/instalar-gestion-aio` lista los puertos que la instalación necesita libres.

### Las aplicaciones, desde sus publicaciones

Las aplicaciones propias y los forks llegan de la publicación firmada de cada repositorio; las de tienda, de la tienda de aplicaciones de {vendor}`Nextcloud`. El manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio) es la única lista de las aplicaciones que la suite agrega, y cada fila nombra su propio canal.

- **Propias y forks** — Inicio (IntraVox), Epidemiología, Territorio, Protección de cargas de archivos y Búsqueda en archivos se instalan sin pregunta. Cada una llega de la publicación más reciente de su repositorio que admite la versión de Nextcloud en marcha, y se comprueba antes de desempacarla: la clave de aplicaciones de la suite firmó su `SHA256SUMS`, que lleva la suma del paquete, y el paquete contiene solo la carpeta de la aplicación, en la versión que nombra su etiqueta.
- **De tienda** — Carpetas de equipo, Calendario, Contactos y Menú personalizado llegan de la tienda de aplicaciones abierta de Nextcloud, como en Nextcloud sin modificar. Las aplicaciones de los componentes (Talk, Euro-Office, el antivirus y la búsqueda de texto completo) las instala AIO con el interruptor de cada componente, salvo el proveedor de archivos de la búsqueda, que el fork del manifiesto reemplaza.
- **Opcionales** — La lista «Aplicaciones opcionales» de la pantalla «Revisar» ofrece, del manifiesto, Farmacia, Estadística, Tótem, Recursos Humanos e «IA», todas desmarcadas. Una aplicación no marcada no se instala.

El **candado de aplicaciones** (`apps.lock.json`, en la carpeta del Provisionador, `/var/lib/aps-conecta/provisionador`) registra la etiqueta de cada aplicación propia o fork instalada. Una aplicación que el candado nombra se instala de nuevo en esa etiqueta, nunca en una más nueva.

### Credenciales y cuentas

En la próxima versión, los scripts de instalación de APS Conecta entregan las contraseñas y claves de servicio por el entorno o por la entrada estándar. Mantenga los archivos de configuración y las copias cifradas bajo acceso administrativo.

El aprovisionamiento crea las cuentas y los grupos del establecimiento y conserva los documentos existentes. Las carpetas personales nuevas comienzan sin documentos de ejemplo. Las carpetas de equipo mantienen su organización y sus permisos.

### Copias de seguridad

La copia de la instancia es la de AIO, basada en BorgBackup: incremental, comprimida y cifrada. La clave de cifrado aparece en la interfaz del asistente, y sin ella no se restaura ninguna copia.

El paso «Copias de seguridad» del Provisionador programa la copia nocturna de AIO a las 06:00 UTC (las 02:00 o las 03:00 en Chile continental) en el destino elegido en «Almacenamiento»: la carpeta de copias de seguridad del servidor, `/var/backups/aps-conecta`; la carpeta `aps-conecta/copias` de un disco de copias; o un repositorio en otro computador por SSH. El paso prueba el destino antes de entregarlo a AIO; después de «Listo», la página de AIO lo administra. El archivo de contraseñas guarda la contraseña de cifrado de la copia.

La copia detiene los contenedores en ejecución mientras se crea: la suite queda sin servicio durante esa ventana. El botón «Crear copia de seguridad» lo advierte con «Esto detendrá todos los contenedores en ejecución y creará la copia de seguridad.».

La restauración de la base de datos se detiene ante el primer error SQL y conserva la marca `import.failed`. El siguiente inicio exige recuperar un respaldo válido. Revise `sudo docker logs --tail 80 nextcloud-aio-database` y restaure una copia desde el asistente.

En la carpeta `/var/backups/aps-conecta`, la copia queda en el disco del sistema, junto con la instancia: cópiela fuera del servidor. Durante la instalación, «Almacenamiento» ofrece en su lugar un disco de copias u otro computador. El mapa base no se respalda porque no está en el servidor: el navegador carga las teselas de OpenStreetMap.

Una copia hecha por un Nextcloud AIO sin modificar no se restaura en la suite. Tras una reinstalación, el asistente nuevo no puede reutilizar el repositorio de copias anterior.

### Actualizaciones

Cada versión de la suite se publica primero como candidata, una versión previa que pasa a «Latest» después de que la prueba de aceptación la instala en una máquina Debian 12 limpia; una candidata que no pasa se retira junto con su etiqueta.

Para actualizar un servidor, el administrador ejecuta de nuevo el comando de instalación: el paquete y el contenedor maestro pasan a la versión del comando, la suite se detiene, cada paso de instalación salvo el de las personas se ejecuta de nuevo y el Provisionador se reabre con su avance hasta «Listo». {doc}`/administracion/instalar-gestion-aio` describe lo que se conserva.

Entre versiones, el trabajo nocturno de AIO, después de la copia de las 06:00 UTC, mantiene los contenedores en las imágenes que fija la versión, y un temporizador del servidor actualiza cada noche las aplicaciones de la tienda. Las aplicaciones propias y los forks se mueven solo con una versión de la suite.

### La frontera con el aprovisionamiento

El asistente termina donde empieza el Provisionador. Al presionar «Instalar» en «Revisar», el Provisionador ejecuta los pasos de instalación de `aps/provisionador/steps/`, cada uno después de los pasos que necesita: el paso «Inicio de la suite» hace que el asistente inicie los contenedores, y los pasos que configuran Nextcloud ejecutan sus comandos en la instancia en marcha por `docker exec`, hasta «Listo». El aprovisionamiento se describe en {doc}`/administracion/aprovisionamiento`.

### Datos y registro de Nextcloud

La suite utiliza `/mnt/ncdata` para los datos y `/var/www/html/data/nextcloud.log` para el registro de Nextcloud. Consulte los valores configurados en su instalación:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ config:system:get datadirectory
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ config:system:get logfile
```

Después de una transferencia administrativa directa de archivos, actualice su registro. Sustituya `USER` y `FOLDER` por la cuenta y la carpeta correspondientes:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php /var/www/html/occ files:scan --path='USER/files/FOLDER'
```

### Carpeta de instalación

El comando de instalación desempaca el paquete de la versión en `/opt/aps-conecta/gestion`. El Provisionador guarda su estado y el candado de aplicaciones en `/var/lib/aps-conecta/provisionador`.

### Antivirus de archivos

AIO instala la aplicación del antivirus con el interruptor del componente ClamAV, y el paso «Antivirus» del Provisionador la configura. Cada carga se analiza antes de aceptarse. El límite se obtiene de `NEXTCLOUD_UPLOAD_LIMIT` y se aplica también a ClamAV; el valor predeterminado es `1G` (1 GiB). El máximo admitido por el analizador es 2.147.483.645 bytes.

Las cargas fragmentadas conservan el límite del archivo completo. El analizador rechaza los archivos infectados y los resultados que indican límites de análisis o archivos comprimidos cifrados. Ante una indisponibilidad, revise los registros en el servidor con `sudo docker logs --tail 100 nextcloud-aio-clamav`. Restablezca el servicio y repita la carga. Para un rechazo de contenido, revise el archivo y su tamaño.

La protección de cargas se instala desde una publicación firmada y conserva el archivo anterior cuando una sustitución se rechaza. La carga requiere una ubicación temporal con permiso de creación; revise ese permiso si una carpeta compartida permite actualizar archivos y rechaza la operación. Ante un error HTTP 500, compruebe el resultado en Archivos antes de repetir la carga.

La versión 0.1.2 de Protección de cargas permite cargar en sectores y unidades desde el primer acceso. La preparación es automática y conserva los permisos de cada grupo. La aplicación llega por el canal firmado de la suite; Nextcloud y DAV conservan sus archivos originales.

### Búsqueda en documentos

AIO instala la búsqueda de texto completo con el interruptor de su componente: el contenedor de Elasticsearch y las aplicaciones `fulltextsearch`, `fulltextsearch_elasticsearch` y `files_fulltextsearch`. El proveedor de archivos, `files_fulltextsearch`, es el fork del manifiesto de la suite, que reemplaza la copia de la tienda que instala AIO: llega de una publicación firmada de APS Conecta con la corrección para identificadores de usuario que contienen puntos. El paso «Índice de búsqueda de texto completo» construye el índice con el comando de Nextcloud, y el trabajo de índice que ejecuta el cron de AIO lo mantiene al día.

### Configuración y revisión de llamadas

En la próxima versión, el aprovisionamiento configura Talk después de instalar su paquete oficial. El inicio reutiliza la misma rutina. TURN y STUN usan la dirección del servidor en el puerto 3478; la señalización utiliza la ruta pública `/standalone-signaling/`.

La política TURN controla los destinos del relé y conserva las excepciones internas de Talk. La administración valida las llamadas desde cada red del establecimiento.

La aceptación de la versión comprueba el envío y la lectura del mismo texto entre dos cuentas ordinarias, por HTTPS, en la instalación de prueba por IP. El ensayo elimina su conversación temporal.

## Compromisos y límites

La próxima versión prepara la confianza del grabador oficial con la CA pública de la instalación por IP. Python y Firefox verifican el certificado de la suite. La grabación dispone de un tiempo limitado para responder durante el inicio; una demora conserva Talk y deja pendiente su configuración.

- **Mensajes en inglés.** El asistente muestra 68 mensajes que nacen en código PHP que el fork no traduce: los cambios PHP declarados son de comportamiento, no de textos. La declaración del fork lleva la lista completa, por archivo.
- **Red al actualizar.** La tienda de aplicaciones dispone de 90 segundos para responder. Si continúa inaccesible, el inicio termina con error. Revise la conexión y repita la operación.
- **Montajes fijados.** Un directorio del host montado en un contenedor cambia solo al recrear ese contenedor.
- **Dominio o IP.** Una suite iniciada para un dominio no pasa a una dirección IP, ni al revés: se reinstala.
- **Copias.** La copia nocturna detiene la suite mientras corre y, en la carpeta `/var/backups/aps-conecta`, comparte disco con la instancia. Su hora en Chile se desplaza una hora con cada cambio de horario.
- **Panel de registros.** Tras una actualización, un navegador con la hoja de estilos anterior en caché muestra el panel de registros del asistente con la paleta previa hasta revalidarla, y un refresco forzado lo corrige: el PHP que fija la URL de su hoja de estilos no se modifica.
- **Arquitectura.** Las imágenes construidas son solo x86-64.
- **Documentación.** La de la instalación y la actualización está en {doc}`/administracion/instalar-gestion-aio`; la de Nextcloud AIO upstream vive en su propio repositorio.
