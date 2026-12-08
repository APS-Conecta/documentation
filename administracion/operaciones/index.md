---
tipo: explicacion
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio]
resumen: "Mantenimiento de la plataforma base y su forma en APS Conecta Gestión: copias de borg, actualización por conjunto, tareas periódicas y verificaciones."
---
# Operaciones

## Resumen

Esta sección reúne, para quienes administran el servidor, las páginas de la plataforma base sobre mantenimiento: copia de seguridad y restauración, actualización por sus distintas vías y migración a otro servidor. La sección «En APS Conecta Gestión», al final, describe cómo se mantiene una instalación de la suite en un centro.

````{upstream} admin_manual/maintenance/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
- {nc-doc}`admin_manual/maintenance/backup`
- {nc-doc}`admin_manual/maintenance/restore`
- {nc-doc}`admin_manual/maintenance/upgrade`
- {nc-doc}`admin_manual/maintenance/update`
- {nc-doc}`admin_manual/maintenance/manual_upgrade`
- {nc-doc}`admin_manual/maintenance/package_upgrade`
- {nc-doc}`admin_manual/maintenance/migrating`
- {nc-doc}`admin_manual/maintenance/migrating_owncloud`
````

## En APS Conecta Gestión

Un centro corre la suite sobre APS Conecta Gestión AIO. El contenedor maestro de AIO es dueño de los contenedores, un conjunto de imágenes versionadas que avanza junto, y el Provisionador de gestion-aio ejecuta los pasos de instalación sobre la instancia en marcha. Por eso el mantenimiento que describen las páginas de esta sección toma en la suite la forma que sigue.

### Calendario

Estas son las tareas periódicas que la suite programa o configura; las horas son UTC, como corre el reloj de AIO.

| Tarea | Cuándo | Dueño |
|---|---|---|
| Copia de seguridad de la instancia | Todos los días a las 06:00 (02:00 o 03:00 en Chile continental) | AIO (borg), a la hora que fija el paso «Copias de seguridad» |
| Trabajos diarios pesados de la plataforma | Todos los días, de 01:00 a 05:00 (desde las 21:00 o 22:00 en Chile continental) | El paso «Tareas en segundo plano» y la imagen de Nextcloud de la suite |
| Actualización de las aplicaciones de la tienda | Todos los días a las 06:15 | El temporizador `aps-apps.timer` de systemd |
| Publicación de la dirección interna del servidor | Cada 10 minutos | El temporizador `aps-address.timer` de systemd |

El arranque de una línea (`install.sh`) instala los dos temporizadores. El de las aplicaciones es persistente: un servidor apagado a la hora programada ejecuta la tarea pendiente al arrancar. Los trabajos en segundo plano corren por cron, no por ajax, porque con ajax solo corren cuando alguien carga una página; el paso «Tareas en segundo plano» fija el modo cron, y {doc}`/administracion/servidor/background-jobs-configuration` describe ambos modos. La ventana de los trabajos diarios dura cuatro horas y cierra una hora antes de la copia diaria, que detiene la suite. Su hora tiene dos escritores con el mismo valor: el paso «Tareas en segundo plano» escribe `maintenance_window_start`, y el entrypoint del contenedor de Nextcloud de AIO la vuelve a escribir en cada arranque desde `NEXTCLOUD_MAINTENANCE_WINDOW`, que la imagen de Nextcloud de la suite fija en la misma hora.

### Copias de seguridad

La copia de la instancia es la de AIO, basada en BorgBackup; {doc}`backup` y {doc}`restore` describen la copia manual de la plataforma base, que la suite no usa.

- **Alcance.** El paso «Copias de seguridad» del Provisionador programa la copia diaria de AIO en el destino elegido en «Almacenamiento»: sin disco de copias ni otro computador, la carpeta `/var/backups/aps-conecta` del disco del sistema. El paso no suma carpetas del servidor a la copia, así que la carpeta de instalación, `/opt/aps-conecta/gestion`, y la del Provisionador, `/var/lib/aps-conecta/provisionador`, quedan fuera. La copia de borg es incremental, comprimida y cifrada.
- **La clave.** La página de AIO muestra la clave de cifrado de las copias. Sin ella, ninguna copia se restaura: guardarla en un lugar seguro.
- **El disco.** La carpeta de las copias está en el mismo disco que la instancia. Copiarla fuera del servidor, a un disco externo u otra máquina, es lo que protege ante la falla de ese disco.
- **La restauración.** Borg restaura la instancia desde la página de AIO; el paso a paso, incluida la restauración en un servidor nuevo, está en {doc}`/administracion/copias-de-seguridad`.
- **El mapa base.** No hay nada que respaldar: el navegador carga las teselas de OpenStreetMap y la suite no guarda ninguna copia.

### Actualizaciones

La suite se actualiza como un conjunto, con cada versión publicada, y nunca un componente por separado; las imágenes de una versión publicada no cambian. {doc}`update`, {doc}`manual-upgrade` y {doc}`package-upgrade` describen vías que la suite no usa:

- AIO desactiva el actualizador web de la plataforma.
- La aplicación de avisos de actualización queda restringida al grupo `admin`, porque anuncia actualizaciones que no se pueden aplicar sobre una imagen fijada.
- La página de AIO no ofrece actualizar el contenedor maestro, que corre con la etiqueta de la versión publicada, y las actualizaciones automáticas de AIO, que el paso «Copias de seguridad» deja activadas, mantienen cada noche, después de la copia, los contenedores en las imágenes que fija la versión publicada y, los sábados, actualizan las aplicaciones de la tienda.

Cada versión pasa a «Latest» solo después de que la corrida de aceptación en máquina limpia la instala con el comando de instalación y pasan todos sus controles. Para actualizar un centro se ejecuta de nuevo el comando de instalación: la suite se detiene y cada paso de instalación salvo el de las personas se ejecuta de nuevo.

### Migración

{doc}`migrating` describe el traslado de una instancia a otro servidor. En la suite, el traslado restaura en el otro servidor una copia de AIO, con la contraseña de cifrado de la copia que guarda el archivo de contraseñas; el paso a paso está en {doc}`/administracion/copias-de-seguridad`.

### Compromisos y límites

- **Objetivos de recuperación.** No hay tiempos ni puntos de recuperación (RTO/RPO) definidos.
- **Hora de la copia.** AIO corre en UTC, y el paso «Copias de seguridad» fija las 06:00, que son las 02:00 o las 03:00 en Chile continental según el horario. La sección «Copias de seguridad y restauración» de la página de AIO acepta otra hora en UTC, pero una actualización de la suite vuelve a fijar las 06:00.
- **Centros sin conexión.** Al arrancar con una imagen nueva, un centro sin red queda esperando la consulta a la tienda de aplicaciones, que es comportamiento de la plataforma base y termina cuando la consulta vence o vuelve la red.
- **Otras instalaciones de Nextcloud All-in-One.** El comando de instalación no actualiza un servidor con otra instalación de Nextcloud All-in-One ni con el volumen `nextcloud_aio_mastercontainer` que una dejó: se detiene sin modificar nada.

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
