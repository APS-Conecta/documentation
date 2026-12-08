---
tipo: explicacion
audiencia: administracion
apps: [gestion-aio]
resumen: "La instalación de un centro: contenedores, datos, red, dominios de fallo y dimensionamiento."
---
# Arquitectura

## Contexto

La plataforma corre sobre la imagen oficial publicada por {vendor}`Nextcloud`, sin bifurcación del código fuente del núcleo.
La instalación la arma el repositorio gestion-aio: el fork de Nextcloud All-in-One y, bajo `aps/`, el arranque, el Provisionador con el manifiesto de la suite, el registro de establecimientos y el tema.
Las aplicaciones de terceros que la suite modifica viven como forks en repositorios propios de la organización, con los cambios como commits; el núcleo nunca se modifica.
Las aplicaciones propias y los forks se instalan desde la publicación firmada de su propio repositorio, verificada contra la clave de aplicaciones de la suite, y las de tienda llegan de la tienda con la puerta acotada; unas y otras llegan a la plataforma solo por las interfaces públicas `OCP\…`.
La instancia en ejecución es una proyección de esa receta sobre la imagen oficial: reproducible y desechable.

Cada instalación sirve a un solo establecimiento, y el repositorio no contiene datos de pacientes.
La plataforma no está pensada para guardarlos, pero nada impide que el personal suba archivos clínicos, así que cada cuenta, cada enlace compartido y cada respaldo se protegen como si los tuvieran.

En la instalación de un centro, el asistente de {doc}`AIO </administracion/aio>` es dueño del conjunto de contenedores, y el Provisionador de gestion-aio ejecuta sus pasos contra él por `docker exec`.

Todavía no existe una instancia de producción: ningún centro corre una versión publicada.

## Diseño

### La instalación de un centro

Un centro corre en un solo host Ubuntu o Debian x86-64, con Docker de API 1.44 o superior.
El contenedor `nextcloud-aio-mastercontainer` sirve el asistente en el puerto 8080 y administra los demás mediante el conjunto de imágenes definido por el inventario de la suite bajo `ghcr.io/aps-conecta/*` que se actualiza completo, nunca por partes.
Los contenedores de la suite se llaman `nextcloud-aio-*`.

| Contenedor | Función que la suite usa |
|---|---|
| `nextcloud-aio-apache` | Publica la suite en el puerto 443 y termina TLS, y pasa la petición al servidor de aplicaciones. |
| `nextcloud-aio-nextcloud` | Servidor de aplicaciones; el aprovisionamiento ejecuta `occ` dentro de él. `cron.php` corre aquí, en un ciclo de cinco minutos, porque la instalación AIO no tiene contenedor `cron`. |
| `nextcloud-aio-database` | PostgreSQL. |
| `nextcloud-aio-redis` | Redis, con contraseña. |
| `nextcloud-aio-eurooffice` | Servidor de documentos. |
| `nextcloud-aio-notify-push` | Servidor de push de la aplicación `notify_push`. |

El respaldo diario lo hace el contenedor de borg del propio instalador.
Las aplicaciones y el tema vienen incorporados en la imagen del servidor, con la tienda de aplicaciones apagada desde la imagen.

### Datos y su único dueño

| Dato | Dónde vive |
|---|---|
| Documentos del establecimiento | El volumen de datos de la plataforma; nunca en git. |
| Cuentas, grupos, carpetas de grupo, permisos, índice de archivos | PostgreSQL. |
| Caché y bloqueos | Redis, efímero. |
| Receta del estado deseado y ejecutor de la instalación | El repositorio gestion-aio: el Provisionador, el manifiesto de la suite, el registro de establecimientos y el tema, bajo `aps/`. |
| Identidad, equipos, carpetas y matriz del establecimiento | `sites/<slug>/site.sh`, fuera de git. |
| Hoja de credenciales sellada y registro del sitio de un centro | `/opt/aps-conecta`, dentro del alcance del respaldo. |
| Mapa base | Ninguno en el servidor: el navegador de cada persona carga las teselas de OpenStreetMap, y la suite no guarda ninguna copia. |

### Red

```text
Navegador ──▶ nextcloud-aio-apache :443 ──▶ nextcloud-aio-nextcloud
Navegador ──▶ tile.openstreetmap.org   (teselas del mapa base, sin pasar por la suite)
nextcloud-aio-nextcloud ◀──▶ nextcloud-aio-database · nextcloud-aio-redis · nextcloud-aio-eurooffice
```

Entre contenedores, el tráfico va por nombre de servicio y nunca por `localhost` ni por un puerto publicado en el host.
`host.docker.internal` queda reservado para el sentido contenedor a host, y en Linux requiere la asociación `host-gateway`.
En un centro, el puerto interno 23973 de `nextcloud-aio-apache` es el tramo que usa, dentro de la red de la suite, el servidor de documentos en una instalación por IP.
El navegador recorre dos tramos propios: la URL pública del editor (`DocumentServerUrl`) y el servicio de teselas de OpenStreetMap, `tile.openstreetmap.org`, al que llega directamente.

### Dominios de fallo

- **Una fase de aprovisionamiento**: detiene la siembra con su nombre, sin ejecutar las fases siguientes; la misma orden la reintenta y salta lo ya aplicado.
- **Servidor de documentos**: su caída deja sin edición de documentos y no toca el resto.
- **Mapa base**: sin internet, o si OpenStreetMap no responde, Territorio muestra un fondo liso y un aviso, y la suite sigue sana: los registros, el dibujo y las capas no dependen del mapa. Un bloqueo de OpenStreetMap no muestra aviso; {doc}`/administracion/mapas-base` explica cómo se reconoce y se corrige.
- **Programador de tareas**: sin `cron`, las tareas vuelven a depender de las visitas y la limpieza se detiene cuando nadie navega.
- **Red externa**: al arrancar con una imagen nueva, un centro sin conexión espera en la consulta a la tienda de aplicaciones hasta que esa consulta vence o la red vuelve.
- **Deriva**: la re-provisión semanal falla como unidad de systemd, notifica al grupo `admin` en su siguiente inicio de sesión y deja el veredicto en `aps-conecta estado`.

### Dimensionamiento

- El servidor de documentos ocupa unos 2,5 GB y recomienda cerca de 8 GB de RAM para uso multiusuario; como forma parte de la suite, ese piso rige para todo host de centro.
- La revisión del host antes de instalar exige 8 GiB de RAM y 40 GB de disco libre.
- La integración continua mide la suite en reposo en cerca de 1,1 GiB.
- El mapa base no ocupa disco en el servidor. Una instalación anterior puede conservar un archivo de 1,04 GB hasta que se retire ({doc}`/administracion/mapas-base`).
- Talk es uno de los componentes que la suite enciende, y también su grabación en un servidor que supera el umbral de grabación.

## Compromisos y límites

- **El repositorio no tiene respaldo propio.** El de un centro es el borg del instalador: el paso 6 lo programa diario a las 04:00 de Santiago, pero el asistente guarda la hora en UTC, así que después de cada cambio de horario corre a las 03:00 o a las 05:00; vive en `/srv/aps-conecta/respaldos`, en el mismo disco, y hay que copiarlo fuera del servidor. Los directorios adicionales se respaldan, pero no se restauran con la instancia.
- **Quedan diferidos**, hasta que exista un host de destino: el proxy inverso con TLS y lista de acceso para el servidor de documentos, los objetivos de recuperación, el dimensionamiento y la alta disponibilidad, y la observabilidad de producción (#75).
- **El servidor de documentos usa un secreto JWT compartido** con el conector.
- **El tema del servidor** se apoya en un mecanismo sin documentación oficial y se vuelve a verificar en cada versión mayor.
- **El servidor de documentos no publica etiquetas de versión**: su imagen se fija por resumen sobre `latest`.
- **El flujo de actividad** puede mostrar nombres de elementos ocultos por permisos; los nombres sensibles no van en subcarpetas restringidas.
