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

Un centro corre la suite sobre APS Conecta Gestión AIO. El asistente de instalación es dueño de los contenedores, un conjunto de imágenes versionadas que avanza junto, y el Provisionador de gestion-aio ejecuta los pasos de instalación sobre la instancia en marcha. Por eso el mantenimiento que describen las páginas de esta sección toma en la suite la forma que sigue.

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

La copia de la instancia es la de borg que trae el asistente; {doc}`backup` y {doc}`restore` describen la copia manual de la plataforma base, que la suite no usa.

- **Alcance.** El paso 6 del instalador programa la copia diaria en `/srv/aps-conecta/respaldos` y suma `/opt/aps-conecta`, con las credenciales selladas y el registro del sitio, a su alcance. La copia de borg es incremental, comprimida y cifrada.
- **La clave.** El asistente muestra la clave de cifrado de las copias. Sin ella, ninguna copia se restaura: guardarla en un lugar seguro.
- **El disco.** La carpeta de las copias está en el mismo disco que la instancia. Copiarla fuera del servidor, a un disco externo u otra máquina, es lo que protege ante la falla de ese disco.
- **La restauración.** Borg restaura la instancia desde el asistente. Los directorios adicionales se respaldan pero no se restauran con ella: `/opt/aps-conecta` se recupera a mano desde el archivo de borg, con la receta de la [documentación de AIO](https://github.com/nextcloud/all-in-one#pro-tip-backup-archives-access).
- **El mapa base.** No hay nada que respaldar: el navegador carga las teselas de OpenStreetMap y la suite no guarda ninguna copia. Una instalación anterior puede conservar un archivo de 1,04 GB, fuera de la copia, hasta que se retire ({doc}`/administracion/mapas-base`).

### Actualizaciones

La suite se actualiza como un conjunto, con cada versión publicada, y nunca un componente por separado; las imágenes de una versión publicada no cambian. {doc}`update`, {doc}`manual-upgrade` y {doc}`package-upgrade` describen vías que la suite no usa:

- AIO desactiva el actualizador web de la plataforma.
- La aplicación de avisos de actualización queda restringida al grupo `admin`, porque anuncia actualizaciones que no se pueden aplicar sobre una imagen fijada.
- El asistente de la suite no ofrece actualizar su propio contenedor, y la casilla de actualización automática de su pantalla de copias se deja sin marcar.

Cada versión nueva se instala primero en un servidor de ensayo, exactamente como lo haría un centro, y ese ensayo es el registro de aceptación. Después de actualizar un centro, la revalidación corre tres verificaciones de solo lectura —humo, oficina y divergencia— y las informa todas, aunque una falle: el resultado es el conjunto. La guía clínica, en «Tras actualizar», da el comando, y su sección 10 lista ocho revisiones manuales para cada actualización mayor.

### Migración

{doc}`migrating` describe el traslado de una instancia a otro servidor. En la suite, un centro que corre la versión anterior, sobre Docker Compose, pasa a AIO solo con la herramienta de MIGRATION.md, ensayada antes contra un servidor desechable. Una copia hecha por un Nextcloud AIO estándar no se restaura en la suite.

### Compromisos y límites

- **Objetivos de recuperación.** No hay tiempos ni puntos de recuperación (RTO/RPO) definidos: el documento de arquitectura los mantiene diferidos, con el resto de la postura de producción.
- **Hora de la copia.** AIO corre en UTC, y el paso «Copias de seguridad» fija las 06:00, que son las 02:00 o las 03:00 en Chile continental según el horario. La sección de copias del asistente de AIO acepta otra hora en UTC, pero una actualización de la suite vuelve a fijar las 06:00.
- **Centros sin conexión.** Al arrancar con una imagen nueva, un centro sin red queda esperando la consulta a la tienda de aplicaciones, que es comportamiento de la plataforma base y termina cuando la consulta vence o vuelve la red.
- **Instalaciones antiguas.** Una instalación de la versión 0.3.0 o anterior usa los nombres de contenedor de AIO original y no se actualiza: se reinstala.

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
