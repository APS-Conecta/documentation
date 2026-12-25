---
tipo: guia
audiencia: administracion
apps: [epidemiologia, gestion-aio]
resumen: "Comprobar que Epidemiología lee sus fuentes, elegir quién recibe el aviso cuando una falla y saber qué guarda la aplicación."
perfil: Administradores de la suite en el establecimiento
version: Epidemiología 0.13.1
---
# Administrar Epidemiología

Epidemiología viene activa en la suite, funciona sin configurarla y se actualiza sola.
Depende de sitios del MINSAL, del ISP y de la OPS/OMS: esta guía explica cómo saber si alguno dejó de responder y quién recibe el aviso.
El uso diario está en {doc}`/usuario/epidemiologia`.

## Requisitos

- Una cuenta de administración de la suite.
- Para cambiar quién recibe los avisos, acceso con `sudo` al servidor.
- Salida HTTPS del servidor a los sitios que lee: `degreyd.minsal.cl`, `epi.minsal.cl`, `www.ispch.gob.cl` y `www.paho.org`.
- Salida HTTP (puerto 80) del servidor a `secure.globalsign.com`, el emisor actual del certificado del ISP, para que la aplicación pueda renovarlo.
- Salida HTTPS de cada computador a `app.powerbi.com`, para el Tablero ETI e IRAG.

## Pasos

### Comprobar que está activa

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Si no aparece {guilabel}`Epidemiología`, selecciona {guilabel}`Aplicaciones` en el menú de tu cuenta.
3. Selecciona {guilabel}`Apps deshabilitadas`.
4. Junto a {guilabel}`Epidemiología`, presiona {guilabel}`Activar`.
5. Si la suite pide tu contraseña, escríbela y presiona {guilabel}`Confirmar`.

(epidemiologia-fuentes)=
### Comprobar las fuentes

:::{figure} ../capturas/epidemiologia-administracion.png
:alt: «Vista general» de la administración, con la advertencia «Epidemiología: conexión con las fuentes», que nombra las alertas del Departamento de Epidemiología del MINSAL y la fecha desde la que no se leen.

{guilabel}`Vista general`, con una fuente que no responde.
:::

1. En el menú de tu cuenta, selecciona {guilabel}`Configuraciones de administración`. Se abre {guilabel}`Vista general`.
2. Busca «Epidemiología: conexión con las fuentes». Si no está entre las advertencias, las fuentes se leyeron bien.
3. Si está, lee qué fuente falla y desde qué fecha.
4. Selecciona {guilabel}`Registros` para ver el error. Los de la aplicación llevan `epidemiologia` en {guilabel}`Aplicación`.

La aplicación prueba las fuentes una vez al día: después de corregir una falla, la advertencia sigue hasta la prueba siguiente.
Mientras tanto, el personal ve la última copia buena y el aviso «Problemas técnicos.».

### Entender el aviso de una fuente caída

Cuando una fuente lleva 2 días sin poder leerse, los administradores reciben la notificación «Epidemiología: no se pudo leer …», con el nombre de la fuente.
La notificación se repite a los 7 y a los 30 días, y desaparece cuando la fuente responde.
Si fallan varias fuentes del mismo sitio, llega una sola notificación que las nombra.

### Elegir quién recibe el aviso

De forma predeterminada lo recibe el grupo de administradores, `admin`.

1. En el servidor, mira los identificadores de los grupos.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ group:list
   ```

2. Escribe la lista completa de grupos que recibirán el aviso. Mantén `admin`.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ config:app:set epidemiologia notify_groups --value='["admin","<grupo>"]' --type=array
   ```

3. Comprueba el cambio.

   ```console
   sudo docker exec --user www-data nextcloud-aio-nextcloud php occ config:app:get epidemiologia notify_groups
   ```

### Entender el certificado del ISP

El sitio del ISP no entrega completo su certificado de seguridad.
La aplicación trae la parte que falta y, si el ISP la cambia, la renueva sola: no instales ningún certificado en el servidor.
Si no puede renovarla, la advertencia de {guilabel}`Vista general` lo dice.

### Conocer los permisos

Todas las cuentas de la suite ven lo mismo y nadie edita: las alertas y los informes vienen de los sitios oficiales.
Los administradores ven además la advertencia de {guilabel}`Vista general`.

## Qué datos guarda

Epidemiología guarda solo información pública. No guarda datos de pacientes ni del personal.

| Dónde | Qué contiene | Datos de una persona |
|---|---|---|
| Tabla `oc_epidemiologia_alert` | Las alertas: institución, título, enlace, fecha y tipo. | No |
| Tabla `oc_epidemiologia_report` | Los informes de virus respiratorios: año, semana epidemiológica, título, enlace y fecha. | No |
| Carpeta `informes` de los datos de la aplicación | Una copia del PDF de cada informe semanal del ISP. | No |

La configuración de la aplicación guarda además el resultado de la última prueba de cada fuente y el certificado del ISP que renovó.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «No se pudo leer … desde el …» en {guilabel}`Vista general` | Abre el sitio oficial desde un computador. Si tampoco abre, espera: la aplicación sigue probando sola. Si abre, comprueba la salida HTTPS del servidor a ese sitio. |
| La falla es de «las alertas del Departamento de Epidemiología del MINSAL» | El sitio `epi.minsal.cl` rechaza algunos servidores. No hay un ajuste que lo corrija: las demás alertas se leen igual y el personal abre esa lista con {guilabel}`Ver en el sitio oficial`. |
| «No se pudo verificar el certificado del ISP ni renovarlo automáticamente.» | Comprueba la salida HTTP (puerto 80) del servidor a `secure.globalsign.com`. Si funciona y el mensaje sigue al día siguiente, contacta a APS Conecta con el error de {guilabel}`Registros`. Si el servidor sale a internet por un proxy, la aplicación no puede renovarlo: contacta también a APS Conecta. |
| «El sondeo diario aún no ha corrido. Se ejecuta una vez al día.» | Espera un día. Si el mensaje sigue, comprueba en {guilabel}`Ajustes básicos` que las tareas en segundo plano se ejecutan. |
| La fuente falla siempre y el sitio abre bien | El sitio pudo cambiar su formato. Actualiza la suite; si sigue igual, contacta a APS Conecta. |
| El personal ve «Tablero no disponible» | Comprueba que los computadores del centro llegan a `app.powerbi.com`. |
