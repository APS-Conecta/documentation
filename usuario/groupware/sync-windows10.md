---
tipo: guia
esqueleto: plataforma
audiencia: usuario
apps: [gestion-aio]
resumen: "Sincronizar calendario y contactos con la app Calendario de Windows 10 vía CalDAV y CardDAV, y resolver problemas de 2FA y TLSv1.2."
---
# Sincronizar con Windows 10

## Resumen

Esta página explica cómo sincronizar el calendario y los contactos con la aplicación Calendario de Windows 10, a través de una cuenta de iCloud cuyas direcciones CalDAV y CardDAV se reemplazan por las del servidor, y cómo resolver los problemas de autenticación de dos factores y de TLSv1.2. Está dirigida a usuarios de Windows 10.

````{upstream} user_manual/groupware/sync_windows10.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
(nc-calendar-section)=
### Calendario

1. En tu navegador, ve a la aplicación Calendario de Nextcloud. En «Configuración del calendario», copia la dirección al portapapeles con «Copy iOS/macOS CalDAV address».

2. Abre la aplicación Calendario de Windows 10. A continuación, haz clic en el icono de ajustes (engranaje) y selecciona "Gestionar cuentas".

3. Haz clic en "Añadir cuenta" y elige "iCloud".

4. Introduce un correo, nombre de usuario y contraseña cualesquiera. Estos datos no tienen por qué ser correctos, puesto que los modificaremos en los pasos siguientes.

5. Selecciona "Hecho". Aparecerá un mensaje confirmando el guardado de los ajustes.

6. En el menú "Gestionar cuentas", haz clic en la cuenta de iCloud que acabas de crear en los pasos anteriores, y selecciona "Cambiar ajustes". A continuación haz clic en "Cambiar ajustes de sincronización de correo".

7. Desplázate a la parte inferior del cuadro de diálogo y selecciona "Configuración avanzada de correo". Desplázate al final del cuadro de diálogo y pega tu URL CalDAV en el campo llamado "Servidor de calendario (CalDAV)".

8. Pulsa "Hecho". Introduce tu nombre de usuario y contraseña en los campos correspondientes y ajusta el nombre de la cuenta (por ejemplo "Calendario Nextcloud"). Pulsa "Guardar".

### Contactos

1. Repite los pasos 1–7 de las {nc-ref}`instrucciones del Calendario <calendar-section>`. Si ya configuraste la sincronización del Calendario, puedes usar la misma cuenta para esto.

2. Desde la pantalla «Configuración avanzada de correo», desplázate a la parte inferior del cuadro de diálogo y pega tu URL CardDAV en el campo llamado «Servidor de contactos (CardDAV)».

3. En la URL, reemplace la ruta "principals" por "addressbooks".

4. Pulsa "Hecho". Introduce tu nombre de usuario y contraseña de Nextcloud en los campos correspondientes y ajusta el nombre de la cuenta (por ejemplo "Nextcloud"). Pulsa "Guardar".

### Solución de problemas: 2FA

**NOTA: No le será posible sincronizar su calendario si ha habilitado el segundo factor de autenticación o autenticación en dos pasos. Siga los pasos a continuación para obtener una contraseña de aplicación que puede ser utilizada con la aplicación cliente de Calendario:**

1. Inicia sesión en Nextcloud. Pulsa tu icono de usuario, y a continuación en "Ajustes".

2. Haz clic en «Seguridad» y localiza un botón con la etiqueta «Crear nueva contraseña de app». Junto a este botón, introduce «Aplicación Calendario de Windows 10». A continuación, haz clic en el botón y copia y pega la contraseña. Usa esta contraseña en lugar de tu contraseña de Nextcloud cuando se te soliciten credenciales durante la configuración, por ejemplo en el paso 8 del Calendario o en el paso 4 de Contactos.

### Solución de problemas: TLSv1.2

- En Windows 10, tu servidor https de Nextcloud [debe admitir TLSv1.2](https://docs.microsoft.com/en-us/windows/win32/secauthn/protocols-in-tls-ssl--schannel-ssp-). Esto se pone de manifiesto cuando no se observa ningún intento de conexión en el servidor, y el Visor de eventos del cliente Windows mostrará errores TLS de Schannel en «Registros de Windows -> Sistema».

### Créditos

Un agradecimiento especial a este usuario de Reddit por su publicación: <https://www.reddit.com/r/Nextcloud/comments/5rcypb/using_the_windows_10_calendar_application_with/>
````
