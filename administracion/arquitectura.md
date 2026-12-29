---
tipo: explicacion
audiencia: administracion
apps: [gestion-aio]
resumen: "La instalación de un centro: contenedores, datos, red, dominios de fallo y dimensionamiento."
---
# Arquitectura

## Contexto

La plataforma corre sobre la imagen que {vendor}`Nextcloud` publica para AIO; la imagen propia de la suite la extiende sin bifurcación del código fuente del núcleo.
La instalación la arma el repositorio gestion-aio: el fork de Nextcloud All-in-One y, bajo `aps/`, el arranque, el Provisionador, la lista de aplicaciones de la suite, el registro de establecimientos y el tema.
Las aplicaciones de terceros que la suite modifica viven como forks en repositorios propios de la organización, con los cambios como commits; el núcleo nunca se modifica.
Las aplicaciones propias y los forks vienen en la imagen de la suite, cada una en la versión que fija la suite; al construir la imagen, su publicación se verifica contra la clave de aplicaciones de la suite. Las de tienda llegan de la tienda de aplicaciones abierta de Nextcloud, como en Nextcloud sin modificar.
Los pasos de instalación del Provisionador aplican esa receta a la instancia en ejecución, y el trabajo de cada paso es idempotente.

Cada instalación sirve a un solo establecimiento, y el repositorio no contiene datos de pacientes.
La plataforma no está pensada para guardarlos, pero nada impide que el personal suba archivos clínicos, así que cada cuenta, cada enlace compartido y cada respaldo se protegen como si los tuvieran.

En la instalación de un centro, el contenedor maestro de {doc}`AIO </administracion/aio>` crea y administra los contenedores de la suite, y el Provisionador de gestion-aio ejecuta sus pasos de instalación en la suite en marcha por `docker exec`.

Todavía no existe una instancia de producción: ningún centro corre una versión publicada.

## Diseño

### La instalación de un centro

Un centro corre en un solo servidor Linux x86_64, con Docker de API 1.44 o superior.
Si Docker falta, el comando de instalación lo instala, y solo en Ubuntu, Debian o un sistema basado en ellos; con Docker ya instalado, acepta cualquier sistema Linux x86_64.
El contenedor maestro, `nextcloud-aio-mastercontainer`, sirve la página de AIO en el puerto 8080, o en el siguiente libre, y administra los demás contenedores con las imágenes que fija la versión de la suite: las oficiales, por su resumen en `php/containers.json`; la de Ollama, del paso «IA», por su resumen en `community-containers/ollama/ollama.json`, y las propias de la suite, bajo `ghcr.io/aps-conecta/`, en el `images.lock` del paquete; solo una versión de la suite las mueve.
Los contenedores de la suite se llaman `nextcloud-aio-*`.

| Contenedor | Función que la suite usa |
|---|---|
| `nextcloud-aio-entrance` | Puerta de entrada, con la imagen propia de la suite `ghcr.io/aps-conecta/gestion-entrance`: comparte los puertos 443 y 80 del servidor con los otros programas, según el nombre que pide cada visita. |
| `nextcloud-aio-caddy` | Proxy inverso, con la imagen propia de la suite `ghcr.io/aps-conecta/gestion-caddy`: recibe las visitas de la puerta de entrada por un socket Unix, sin publicar puertos en el host, termina TLS con el certificado que obtiene mediante el desafío DNS del servicio de nombres y pasa la petición a `nextcloud-aio-apache`. |
| `nextcloud-aio-apache` | Recibe las peticiones del proxy inverso en el puerto interno 11000, que no publica en el host, y las pasa al servidor de aplicaciones. |
| `nextcloud-aio-nextcloud` | Servidor de aplicaciones; el aprovisionamiento ejecuta `occ` dentro de él. `cron.php` corre aquí, en un ciclo de cinco minutos, porque la instalación AIO no tiene contenedor `cron`. |
| `nextcloud-aio-database` | PostgreSQL. |
| `nextcloud-aio-redis` | Redis, con contraseña. |
| `nextcloud-aio-eurooffice` | Servidor de documentos. |
| `nextcloud-aio-notify-push` | Servidor de push de la aplicación `notify_push`. |

La copia de seguridad nocturna la hace el contenedor de Borg de AIO, `nextcloud-aio-borgbackup`, con la imagen propia de la suite.
Las aplicaciones de la lista de la suite (`aps/pins.json`) las instala el paso «Aplicaciones» del Provisionador; las de los componentes (Talk, Euro-Office, el antivirus y la búsqueda de texto completo), AIO con el interruptor de cada componente, salvo el proveedor de archivos de la búsqueda y el conector de Euro-Office, que los forks de esa lista reemplazan. El tema viene en la imagen de la suite, y el contenedor de Nextcloud lo copia en su carpeta de temas cada vez que se inicia.

### Datos y su único dueño

| Dato | Dónde vive |
|---|---|
| Documentos del establecimiento | El volumen de datos de AIO o, si «Almacenamiento» llevó los archivos del personal a otro disco, la carpeta `aps-conecta/archivos` de ese disco; nunca en git. |
| Cuentas, grupos, carpetas de grupo, permisos, índice de archivos | PostgreSQL. |
| Caché y bloqueos | Redis, efímero. |
| Receta del estado deseado y ejecutor de la instalación | El repositorio gestion-aio: el Provisionador, la lista de aplicaciones de la suite, el registro de establecimientos y el tema, bajo `aps/`. |
| Lo que el operador declara en el Provisionador: el establecimiento, los equipos, la planilla del personal, el almacenamiento y las aplicaciones opcionales | `state.json`, en la carpeta del Provisionador (`/var/lib/aps-conecta/provisionador`) del servidor; nunca en git. |
| Archivo de contraseñas | `contrasenas.txt`, legible solo por root, en la carpeta del Provisionador, que la copia de AIO no incluye. |
| Mapa base | Ninguno en el servidor: el navegador de cada persona carga las teselas de OpenStreetMap, y la suite no guarda ninguna copia. |

### Red

```text
Navegador ──▶ nextcloud-aio-entrance :443 ──▶ nextcloud-aio-caddy ──▶ nextcloud-aio-apache :11000 ──▶ nextcloud-aio-nextcloud
                         └──▶ otro programa del servidor   (cualquier otro nombre)
Navegador ──▶ tile.openstreetmap.org   (teselas del mapa base, sin pasar por la suite)
nextcloud-aio-nextcloud ◀──▶ nextcloud-aio-database · nextcloud-aio-redis · nextcloud-aio-eurooffice
```

La puerta de entrada usa la red del host. Una regla de nftables redirige las conexiones nuevas a los puertos 443 y 80 hacia HAProxy, que lee el nombre pedido sin descifrar.
El otro programa recibe cada conexión con la dirección de la visita, y el cortafuegos del servidor la deja pasar o la detiene como si la suite no estuviera. La suite responde aunque ese cortafuegos cierre los dos puertos.
Las reglas están solo en la memoria del servidor y valen mientras la puerta de entrada responde.

Entre contenedores, el tráfico va por nombre de servicio y nunca por `localhost` ni por un puerto publicado en el host.
`host.docker.internal` queda reservado para el sentido contenedor a host, y en Linux requiere la asociación `host-gateway`.
En un centro, el puerto interno 23973 de `nextcloud-aio-apache` es el tramo por el que el servidor de documentos alcanza al servidor de aplicaciones dentro de la red de la suite (`StorageUrl` del conector `eurooffice`).
El navegador recorre dos tramos propios: la URL pública del editor (`DocumentServerUrl`) y el servicio de teselas de OpenStreetMap, `tile.openstreetmap.org`, al que llega directamente.

### Dominios de fallo

- **Un paso de instalación**: un paso del Provisionador que falla muestra su motivo; los pasos que lo necesitan esperan, los demás se ejecutan igual, y «Reintentar» repite los fallidos y los que esperan, nunca uno completado.
- **Puerta de entrada**: su caída deja a todos sin la suite, y en 3 segundos como máximo el otro programa vuelve a recibir sus visitas directamente. Docker o el contenedor maestro la inician de nuevo.
- **Servidor de documentos**: su caída deja sin edición de documentos y no toca el resto.
- **Mapa base**: sin internet, o si OpenStreetMap no responde, Territorio muestra un fondo liso y un aviso, y la suite sigue sana: los registros, el dibujo y las capas no dependen del mapa. Un bloqueo de OpenStreetMap no muestra aviso; {doc}`/administracion/mapas-base` explica cómo se reconoce y se corrige.
- **Programador de tareas**: sin `cron`, las tareas vuelven a depender de las visitas y la limpieza se detiene cuando nadie navega.
- **Red externa**: cuando una imagen nueva trae una versión de Nextcloud más nueva que la instalada, el servidor de aplicaciones, al arrancar, consulta la tienda de aplicaciones cada 5 segundos hasta que responde, así que un centro sin conexión no termina de arrancar hasta que la red vuelve.

### Dimensionamiento

- El servidor de documentos ocupa unos 2,5 GB y recomienda cerca de 8 GB de RAM para uso multiusuario.
- Antes de instalar, el comando de instalación exige al menos 6 GiB de memoria, 2 núcleos de CPU y 21 GB libres en `/var/lib/docker` (o en `/var/lib`, si esa carpeta no existe) para la suite.
- Los pisos de memoria y de disco son el uso máximo de la suite, con todos los componentes encendidos, en la prueba de aceptación en una máquina limpia, más un 25 %, redondeado hacia arriba a un GiB o GB entero: la prueba midió 4,50 GiB de memoria y, en una ejecución con los archivos del personal en un segundo disco, 16,5 GB en el disco del sistema.
- El mapa base no ocupa disco en el servidor.
- Talk es uno de los componentes que la suite enciende, y también su grabación en un servidor que alcanza el umbral de grabación.

## Compromisos y límites

- **El repositorio no tiene respaldo propio.** La copia de un centro es la de AIO, con Borg: el paso «Copias de seguridad» del Provisionador la programa cada noche a las 06:00 UTC, la hora que AIO guarda, así que en Chile continental corre a las 02:00 o a las 03:00, según el horario. Va al destino elegido en «Almacenamiento»: la carpeta `/var/backups/aps-conecta`, en el disco del sistema, que hay que copiar fuera del servidor; la carpeta `aps-conecta/copias` de un disco de copias, o un repositorio en otro computador por SSH. Los directorios adicionales se respaldan, pero no se restauran con la instancia.
- **La puerta de entrada no protege al otro programa desde dentro del servidor.** Un contenedor o una máquina virtual del mismo servidor, salvo los contenedores de la suite, puede llegar a ese programa aunque el cortafuegos se lo impidiera antes, y el programa ve la dirección del servidor en vez de la suya.
- **El nombre de la suite puede llegar al otro programa**: mientras la puerta de entrada no responde, y siempre para quien entra por una VPN del servidor a un puerto que ese programa tiene.
- **Un cortafuegos escrito a mano en nftables que descarta todo lo que no nombra** deja a la suite sin visitas. El comando de instalación no la instala en un servidor así. Si aparece después, la puerta de entrada suelta los puertos y vuelve a probar cada cierto tiempo.
- **El servidor de documentos usa un secreto JWT compartido** con el conector.
- **El tema del servidor** se apoya en un mecanismo sin documentación oficial, y la prueba de aceptación lo comprueba en cada versión de la suite antes de que pase a «Latest».
- **El flujo de actividad** puede mostrar nombres de elementos ocultos por permisos; los nombres sensibles no van en subcarpetas restringidas.
