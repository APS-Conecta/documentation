---
tipo: guia
esqueleto: plataforma
audiencia: usuario
apps: [gestion-aio]
resumen: "Sincronizar archivos y notificaciones con el cliente Android, y contactos y calendarios con DAVx⁵, con o sin la aplicación móvil."
---
# Sincronizar con Android

## Resumen

Esta página explica cómo configurar el cliente Android para archivos y notificaciones, y cómo sincronizar contactos y calendarios con DAVx⁵, con o sin la aplicación móvil. Está dirigida a usuarios que usan la plataforma desde un teléfono o tableta Android.

````{upstream} user_manual/groupware/sync_android.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
### Archivos y notificaciones

1. Instala el cliente Android de {vendor}`Nextcloud` [desde Google Play Store](https://play.google.com/store/apps/details?id=com.nextcloud.client) o [desde F-Droid](https://f-droid.org/packages/com.nextcloud.client/).
2. Inicia la aplicación. Hay dos maneras de configurarla:

   *O bien*: introduce la URL de tu servidor, pulsa continuar, introduce tu usuario y contraseña y confirma que permites el acceso a tu cuenta.

   *O*: en la interfaz web de Nextcloud, ve a las {nc-doc}`preferencias de usuario <user_manual/userpreferences>` y luego a **Seguridad**. Genera una contraseña de aplicación, pulsa "Generar código QR", toca el icono del escáner QR en la aplicación de Nextcloud y apunta la cámara de tu teléfono hacia la pantalla.

### Contactos y Calendario

#### Con la aplicación móvil de {vendor}`Nextcloud`

1. Instala [DAVx⁵ (antes conocida como DAVDroid)](https://www.davx5.com/download/) en tu dispositivo Android, [desde Google Play Store](https://play.google.com/store/apps/details?id=at.bitfire.davdroid) o [desde F-Droid](https://f-droid.org/packages/at.bitfire.davdroid/).
2. En la aplicación móvil de {vendor}`Nextcloud`, ve a **Ajustes**/**Más** y toca "**Sincronizar calendarios y contactos**".
3. Ahora DAVx⁵ abrirá la ventana de inicio de sesión Webflow de Nextcloud, donde tendrás que introducir tus credenciales y conceder el acceso.
4. DAVx⁵ se abrirá y te pedirá que crees una cuenta. Asigna a la cuenta el nombre que prefieras y establece **Método de grupos de contactos** en **Los grupos son categorías por contacto**.
5. Después de esto, DAVx⁵ se cerrará y volverá a aparecer la aplicación de Nextcloud. Para terminar la configuración, tienes que volver a abrir DAVx⁵ manualmente.
6. Toca el icono de la cuenta que DAVx⁵ acaba de crear y, cuando se te solicite, concede a DAVx⁵ acceso a tus calendarios y contactos.
7. Al tocar el icono de la cuenta que DAVx⁵ ha configurado, la aplicación descubrirá las libretas de direcciones y los calendarios disponibles. Elige cuáles deseas sincronizar y termina.

#### Sin la aplicación móvil de {vendor}`Nextcloud`

Si no desea instalar la aplicación móvil de {vendor}`Nextcloud`, siga los siguientes pasos:

1. Instala [DAVx⁵ (antes conocida como DAVDroid)](https://www.davx5.com/download/) en tu dispositivo Android, [desde Google Play Store](https://play.google.com/store/apps/details?id=at.bitfire.davdroid) o [desde F-Droid](https://f-droid.org/packages/at.bitfire.davdroid/).
2. Opcionalmente, instala OpenTasks ([Google Play Store](https://play.google.com/store/apps/details?id=org.dmfs.tasks) o [F-Droid](https://f-droid.org/packages/org.dmfs.tasks/)).
3. Crea una cuenta nueva (botón "+").
4. Selecciona **Conexión con URL y nombre de usuario** y completa el formulario. **URL base** es la URL de tu instancia de Nextcloud (p. ej., `https://sub.example.com/remote.php/dav`), **Nombre de usuario** es tu nombre de usuario de Nextcloud y, como **Contraseña**, usa una {nc-ref}`contraseña de aplicación dedicada <managing_devices>` en lugar de la contraseña de tu cuenta.
5. Pulsa **Registrar**.
6. En **Método de grupos de contactos**, elige la opción `Groups are per-contact categories`; luego selecciona **Crear cuenta**.
7. Selecciona los datos que deseas sincronizar.
8. Cuando se te solicite, concede a DAVx⁵ permisos de acceso a tus contactos, tus calendarios y, opcionalmente, tus tareas.

:::{note}
Introduce tu dirección de correo electrónico como nombre de la cuenta de DAVx⁵ (obligatorio si deseas poder enviar invitaciones de calendario). Si tu dirección de correo electrónico está registrada en tus preferencias de Nextcloud y configuraste tu cuenta con la aplicación móvil de {vendor}`Nextcloud`, esto ya debería ser así.
:::

:::{note}
Usar el nombre de usuario y la contraseña no funcionará si la autenticación de dos factores está habilitada, y producirá un error genérico «Unknown resource». En su lugar, usa una {nc-ref}`contraseña de aplicación dedicada <managing_devices>`. Si habilitaste la 2FA después de haber configurado DAVx⁵, actualiza tu cuenta de DAVx⁵ para reemplazar tu contraseña de inicio de sesión por una contraseña de aplicación.
:::

:::{tip}
DAVx⁵ muestra las suscripciones de calendario hechas con la aplicación Calendario de Nextcloud, pero para sincronizarlas necesitas instalar la aplicación [ICSx⁵ (antes conocida como ICSDroid)](https://icsx5.bitfire.at/) en tu dispositivo Android, [desde Google Play Store](https://play.google.com/store/apps/details?id=at.bitfire.icsdroid) o [desde F-Droid](https://f-droid.org/packages/at.bitfire.icsdroid/).
:::
````
