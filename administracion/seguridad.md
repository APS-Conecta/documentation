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
| `remember_login_cookie_lifetime` en `0`, `session_lifetime` en `900` y `session_keepalive` en `false` | Paso «Pasos de la suite» | El formulario de inicio de sesión no ofrece recordar la sesión y el servidor la rechaza aunque se pida; una sesión termina tras 15 minutos sin uso, salvo con una de las pantallas de «La sesión en un computador compartido» abierta. |
| Tareas de fondo por `cron` | Paso «Pasos de la suite» | Las tareas de fondo corren desde el `cron` de AIO; las diarias más pesadas, en una ventana nocturna de cuatro horas que se cierra una hora antes de la copia de seguridad nocturna de AIO. |
| `admin_audit` habilitada | Paso «Pasos de la suite» | Las acciones de administración quedan en el registro de auditoría. |
| `survey_client` y `nextcloud_announcements` deshabilitadas | Paso «Tema y marca» | Quedan apagadas la encuesta de uso y los anuncios de {vendor}`Nextcloud`. |
| Sin firma de la tienda en aplicaciones propias y forks | La publicación de cada aplicación | Las publicaciones de la organización no llevan `appinfo/signature.json`: la {doc}`verificación de integridad </administracion/problemas/code-signing>` no puede verificarlas y no queda en rojo. El núcleo y las aplicaciones de tienda conservan su verificación. |
| Aplicaciones propias y forks verificadas | La imagen de la suite | Una aplicación propia o fork viene en la imagen, en la versión que fija la suite. Su publicación se verifica al construir la imagen, antes de desempaquetarla: la clave de aplicaciones firmó sus sumas SHA256, que incluyen la del tarball. Una aplicación de tienda llega de la tienda abierta de {vendor}`Nextcloud`, como en {vendor}`Nextcloud` sin modificar. |
| Archivo de contraseñas | Paso «Archivo de contraseñas» | La primera contraseña del administrador de la suite, la frase de paso de AIO, la contraseña de cifrado de su copia de seguridad y la primera contraseña de cada cuenta que crea la instalación quedan en `/var/lib/aps-conecta/provisionador/contrasenas.txt`, que solo `root` lee; el asistente lo entrega en «Listo». |

### La sesión en un computador compartido

El servidor cuenta los 15 minutos desde la última consulta del navegador.
Estas pantallas consultan por su cuenta, y la sesión no termina mientras una siga abierta, aunque no haya nadie frente al computador:

- **Talk**: cualquiera de sus pantallas.
- **Archivos**: un archivo de texto abierto, o una carpeta que muestra su descripción (`Readme.md`).
- **Inicio**: una página en edición. Una página con el widget «Fuente» también puede mantenerla.
- **Actividad** y **Territorio**: mientras su pestaña está a la vista.
- **Tótem**: la ventanilla elegida, y la pantalla de la sala de espera si se abre en un navegador con la sesión iniciada.
- **«IA»**: una reunión de «Escriba Virtual» abierta o en grabación, y una revisión en curso.
- **Configuraciones de administración**: «Sistema» y «Registros».

En un box de atención, quien llega después puede usar esa cuenta.
Además, una sesión que termina no borra la pantalla: lo que quedó abierto sigue a la vista.
Por eso, en cada computador compartido:

- Al irte, cierra la sesión de la suite con «Cerrar sesión», en el menú de tu cuenta. Cerrar solo la pestaña detiene las consultas, pero no cierra la sesión.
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

- en `system`, `remember_login_cookie_lifetime` vale `0`, `session_lifetime` vale `900`, `session_keepalive` vale `false` y `maintenance_window_start` vale `1`;
- en `apps`, `admin_audit` tiene `enabled` en `yes`, `nextcloud_announcements` y `survey_client` lo tienen en `no`, y `core` tiene `backgroundjobs_mode` en `cron`.

La instalación fija todos estos valores; antes de «Listo» compara con la suite en marcha solo los de `nextcloud_announcements` y `survey_client`.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| Un valor de la salida difiere del que indica la verificación | Alguien lo cambió después de «Listo» | Volver a escribir el valor con `occ`, con el mismo comienzo del comando del paso 1, porque una actualización conserva el cambio: `config:system:set <clave> --type=integer --value=<valor>` para `remember_login_cookie_lifetime` y `session_lifetime` (`--type=boolean` en `session_keepalive`), `app:enable admin_audit` y `config:app:set core backgroundjobs_mode --value=cron`. `maintenance_window_start` vuelve solo a `1` cada vez que se inicia el contenedor de Nextcloud. Para `nextcloud_announcements` y `survey_client`, actualizar con el {doc}`comando único </administracion/instalar-gestion-aio>`: vuelve a ejecutar «Tema y marca», que las deshabilita. |
