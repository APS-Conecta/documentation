---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Comprobar la postura de seguridad que fija la instalación —TLS, sesiones, registro de auditoría, aplicaciones verificadas— y conocer lo que no fija."
---
# Seguridad

## Objetivo

Esta guía comprueba que una instalación conserva la postura de seguridad que fija el {doc}`aprovisionamiento </administracion/aprovisionamiento>`, y deja escrito lo que esa postura todavía no cubre.

La plataforma no está pensada para guardar datos de pacientes, pero nada impide que el personal suba archivos clínicos a Archivos, a Talk o al editor de documentos Euro-Office.
Por eso cada cuenta, cada enlace compartido y cada respaldo se tratan como si los tuvieran: cada valor que la suite fija, o que deja en su valor por defecto, es una salvaguarda.
Lo que un atacante busca es una cuenta del personal, un enlace público sin contraseña ni caducidad, un respaldo o un secreto expuesto, un acceso sin rastro y un transporte débil.

### Lo que fija la suite

| Medida | Dónde | Por qué |
|---|---|---|
| TLS en el nombre de la suite | La imagen Caddy de gestion-aio y el paso «Dirección de la suite» | La imagen Caddy, el proxy inverso de la suite, obtiene el certificado del nombre de la suite por el desafío DNS del servicio de nombres, sin abrir ningún puerto; la comprobación del paso espera a que la suite responda en ese nombre. |
| `trusted_domains` | Entrypoint del contenedor `nextcloud-aio-nextcloud` | La plataforma rechaza un host no declarado; en cada arranque, el entrypoint de AIO escribe el dominio de la instalación. |
| `remember_login_cookie_lifetime` en `0` | Paso «Pasos de la suite» | El formulario de inicio de sesión no ofrece recordar la sesión y el servidor la rechaza aunque se pida. |
| Tareas de fondo por `cron` | Paso «Pasos de la suite» | Las tareas de fondo corren desde el `cron` de AIO; las diarias más pesadas, en una ventana nocturna de cuatro horas que se cierra una hora antes de la copia de seguridad nocturna de AIO. |
| `admin_audit` habilitada | Paso «Pasos de la suite» | Las acciones de administración quedan en el registro de auditoría. |
| `survey_client` y `nextcloud_announcements` deshabilitadas | Paso «Pasos de la suite» | Quedan apagadas la encuesta de uso y los anuncios de {vendor}`Nextcloud`; cada actualización de la suite las vuelve a deshabilitar. |
| Sin firma de la tienda en aplicaciones propias y forks | La publicación de cada aplicación | Las publicaciones de la organización no llevan `appinfo/signature.json`: la {doc}`verificación de integridad </administracion/problemas/code-signing>` no puede verificarlas y no queda en rojo. El núcleo y las aplicaciones de tienda conservan su verificación. |
| Aplicaciones propias y forks verificadas | La imagen de la suite | Una aplicación propia o fork viene en la imagen, en la versión que fija la suite. Su publicación se verifica al construir la imagen, antes de desempaquetarla: la clave de aplicaciones firmó sus sumas SHA256, que incluyen la del tarball. Una aplicación de tienda llega de la tienda abierta de {vendor}`Nextcloud`, como en {vendor}`Nextcloud` sin modificar. |
| Archivo de contraseñas | Paso «Archivo de contraseñas» | La primera contraseña del administrador de la suite, la frase de paso de AIO, la contraseña de cifrado de su copia de seguridad y la primera contraseña de cada cuenta que crea la instalación quedan en `/var/lib/aps-conecta/provisionador/contrasenas.txt`, que solo `root` lee; el asistente lo entrega en «Listo». |

Cada actualización de la suite vuelve a poner estos ajustes, aunque alguien los haya cambiado:

- el inicio de sesión sin «Recordarme»;
- el registro de auditoría;
- el antivirus, que borra los archivos infectados que encuentra;
- la marca, con `survey_client` y `nextcloud_announcements` deshabilitadas.

«Configuraciones de administración → Registros» nombra los que volvió a poner, salvo el del antivirus. Los demás ajustes que cambies se conservan, con {ref}`pocas excepciones <aprovisionamiento-cambios>`.

:::{note}
La versión 1.4.0 vuelve a escribir todos los ajustes de la instalación cada vez que ejecutas su comando, y el registro no lo dice. Además, fija `session_lifetime` en `900` y `session_keepalive` en `false`: una sesión sin uso se cierra a los 15 minutos. No tiene el comando `aps_suite:steps`.
:::

### La sesión en un computador compartido

La suite no cierra ninguna sesión por tiempo. Mientras una de sus páginas siga abierta, la sesión sigue activa, aunque no haya nadie frente al computador.
Solo rige el límite propio de {vendor}`Nextcloud`: una sesión termina tras 24 horas sin ninguna consulta del navegador, por ejemplo con el computador apagado o suspendido.

En un box de atención, quien llega después puede usar esa cuenta.
Por eso, en cada computador compartido:

- Al irte, cierra la sesión de la suite con «Cerrar sesión», en el menú de tu cuenta. Cerrar solo la pestaña no la cierra.
- Si te alejas un momento, bloquea la pantalla del computador.
- Configura el bloqueo automático de la pantalla en el sistema operativo: la suite no lo hace.

### Lo que la suite no fija

Estas medidas quedan en el valor por defecto de la imagen fijada, y cada una es un objetivo de revisión:

- **{doc}`Autenticación de dos factores </administracion/usuarios-y-grupos/two-factor-auth>`**: no se exige al personal ni a quienes administran.
- **{doc}`Política de contraseñas </administracion/usuarios-y-grupos/user-password-policy>`**: la suite no fija ninguna regla; largo, contraseñas comunes, contraseñas filtradas y caducidad quedan por defecto.
- **{doc}`Compartición </administracion/archivos/file-sharing-configuration>`**: nada fija contraseña ni caducidad de los enlaces públicos, ni límites a la compartición por correo.
- **{doc}`Cifrado en reposo </administracion/archivos/encryption-configuration>`**: el cifrado del lado del servidor no está habilitado.
- **{doc}`Fuerza bruta </administracion/servidor/bruteforce-configuration>`**: rige la limitación integrada de la plataforma, sin configuración propia.
- **TLS y cabeceras**: la suite no fija versiones de TLS ni cabeceras de seguridad propias; de los ajustes de la imagen Caddy de la comunidad, la imagen de gestion-aio cambia solo el proveedor de DNS.

## Requisitos

- Un servidor con APS Conecta Gestión instalada con el {doc}`comando único </administracion/instalar-gestion-aio>`, cuyo asistente llegó a «Listo».
- Acceso de administrador (`sudo`) en el servidor.

## Pasos

1. En el servidor, leer los ajustes de la plataforma:

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ --no-ansi config:list
   ```

   La salida es un JSON con dos secciones: `system`, los ajustes del servidor, y `apps`, los de cada aplicación. El comando oculta los valores sensibles.

## Verificación

En la salida del paso 1:

- en `system`, `remember_login_cookie_lifetime` vale `0`, `maintenance_window_start` vale `1`, y `session_lifetime` y `session_keepalive` no aparecen;
- en `apps`, `admin_audit` tiene `enabled` en `yes`, `nextcloud_announcements` y `survey_client` lo tienen en `no`, y `core` tiene `backgroundjobs_mode` en `cron`.

La instalación deja todo así, pero su comprobación final no revisa estos valores.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| Un valor de la salida difiere del que indica la verificación | Alguien lo cambió después de «Listo» | Si es `remember_login_cookie_lifetime`, `admin_audit`, `nextcloud_announcements` o `survey_client`, vuelve solo en la próxima actualización de la suite. Para no esperarla, ejecuta `aps_suite:steps` con el mismo comienzo del comando del paso 1. `maintenance_window_start` vuelve solo a `1` cada vez que se inicia el contenedor de Nextcloud. Una actualización conserva el cambio en los demás: corrígelos con el mismo comienzo y `config:system:delete <clave>`, para `session_lifetime` y `session_keepalive`, o `config:app:set core backgroundjobs_mode --value=cron`. |
