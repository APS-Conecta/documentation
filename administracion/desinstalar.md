---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Quitar la suite de un servidor: qué hacer antes, el comando, los cinco pasos, qué se conserva y cómo volver a instalarla con sus datos."
perfil: Equipo de informática municipal
---
# Desinstalar la suite

Quita APS Conecta Gestión de un servidor: ejecutas un comando y respondes unas preguntas en el navegador.
Si no pides otra cosa, los archivos del personal y las copias de seguridad se conservan.

| Se quita | Se conserva, salvo que pidas eliminarlo | No se toca |
|---|---|---|
| La suite, sus aplicaciones y las cuentas del personal | Los archivos del personal, con las grabaciones de «IA» | Los otros programas del servidor y sus datos |
| La dirección del centro, que queda libre | Una copia de la base de datos: cuentas, calendarios, contactos y registros | Los discos: ninguno se formatea |
| Los modelos de «IA», y Docker si lo instaló la suite y nadie más lo usa | Las copias de seguridad y la clave que las abre | Docker, si ya estaba o si otro programa lo usa |

No quites la suite con órdenes de Docker: pueden borrar datos de otros programas, y la dirección del centro seguiría ocupada.

## Requisitos

- Tienes acceso con `sudo` al servidor.
- El servidor tiene la versión 1.5.0 de la suite, o una posterior. La desinstalación no se ha probado con las anteriores: si tienes una, {doc}`contacta a APS Conecta </proyecto/resolver-un-problema>` antes de empezar.

(desinstalar-antes)=
### Haz esto primero

1. Avisa al personal con tiempo. Todos pierden el acceso apenas empieza la desinstalación.
2. Pregunta a la dirección del centro y a la asesoría jurídica de tu municipio o servicio de salud qué debe guardar el centro por ley, y por cuánto tiempo. Revisen juntos los archivos del personal, los registros de cada aplicación, las grabaciones de «IA» y las copias de seguridad.
3. Descarga los registros que el centro deba guardar y que solo se leen dentro de la suite, como los de {doc}`Recursos Humanos </usuario/recursos-humanos>` y {doc}`Estadística </usuario/estadistica>`. En la carpeta que se conserva quedan dentro de la base de datos, y sin la suite solo los lee un técnico.
4. Detén los {doc}`tótems y las pantallas de sala </administracion/totem>`: dejarán de funcionar.
5. Ten a mano la hoja de recuperación si piensas volver a instalar la suite con sus datos.

## Pasos

(desinstalar-comando)=
### Ejecuta el comando

1. En un terminal del servidor, ejecuta:

   ```console
   sudo aps-conecta desinstalar
   ```

2. Espera la línea «Todavía no se elimina nada: las preguntas se responden en el navegador.». Debajo están el enlace, su código QR y la huella SHA-256 de su certificado.
3. Abre el enlace, o lee el código QR. Si tu computador está en otra red, sigue las instrucciones del túnel SSH que aparecen ahí.
4. El navegador advierte que la conexión no es privada. Compara la huella del certificado con la que mostró el comando y continúa solo si son iguales.

Este comando funciona sin internet, que solo hace falta para liberar la dirección. También aparece en la suite, en «Administración de la suite»: el botón {guilabel}`Desinstalar la suite` muestra los pasos y no elimina nada.

Si el comando no funciona, usa el de instalación, que necesita internet:

1. Ejecuta:

   ```console
   curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
   ```

2. En el menú, escribe `2` y presiona {kbd}`Enter`. Si presionas {kbd}`Enter` sin escribir nada, eliges «Actualizar».

   ```text
     1  Actualizar
     2  Desinstalar
     3  Salir

   Elige una opción [1]:
   ```

El enlace sirve una sola vez. Si lo pierdes o cierras el navegador, ejecuta otra vez el mismo comando y abre el enlace nuevo.

### Paso 1: Antes de empezar

La página muestra cómo está el servidor: si la suite funciona, cuándo se hizo la última copia de seguridad, si hay una tarea en curso y si responde el servicio que libera la dirección.

1. Revisa que {guilabel}`Tareas en curso` diga «Ninguna». Si dice «Hay una», espera a que termine.
2. Lee la lista «Haz esto primero».
3. Presiona {guilabel}`Continuar`.

Nada cambia hasta que presionas {guilabel}`Desinstalar` en el paso 3. {guilabel}`Salir sin desinstalar` cierra la página.

(desinstalar-suite-danada)=
#### Si la suite no funciona

También puedes desinstalarla, pero sin hacer una última copia.

:::{figure} ../capturas/desinstalar-suite-danada.png
:alt: «Antes de empezar» con una suite que no responde: el motivo en rojo, la fecha de la última copia y qué puedes hacer.

{guilabel}`Antes de empezar`, en un servidor cuya base de datos no funciona.
:::

1. Ejecuta `sudo aps-conecta` en el servidor para repararla.
2. Vuelve a la página y presiona {guilabel}`Revisar de nuevo`.
3. Si sigue sin funcionar, presiona {guilabel}`Seguir sin última copia`. Los archivos se conservan igual, salvo que pidas eliminarlos.

(desinstalar-que-conservar)=
### Paso 2: Qué conservar

:::{figure} ../capturas/desinstalar-que-conservar.png
:alt: «Qué conservar», con los archivos y las copias marcados para conservar y la última copia marcada.

{guilabel}`Qué conservar`, como aparece al abrirlo.
:::

1. En «Archivos del personal», deja {guilabel}`Conservar los archivos` o elige {guilabel}`Eliminar los archivos`.
2. En «Copias de seguridad», deja {guilabel}`Conservar las copias` o elige {guilabel}`Eliminar las copias`.
3. Deja marcada {guilabel}`Hacer una última copia antes de desinstalar`. Guarda lo que el personal hizo hoy y puede tardar horas. Solo aparece si la suite funciona y conservas las copias.
4. Presiona {guilabel}`Continuar`.

| Si eliges | Se elimina |
|---|---|
| {guilabel}`Eliminar los archivos` | Los archivos del personal, la base de datos y las grabaciones de «IA». Si conservas las copias, lo que hay en ellas sigue ahí. |
| {guilabel}`Eliminar las copias` | Las copias de este servidor, las que quedaron en discos que la suite usó antes y las que guarda en otro computador. Si ese computador no responde, siguen ahí y el informe lo dice. |

Las grabaciones de «IA» no están en las copias. Si eliminas los archivos, se pierden.

:::{warning}
Es una eliminación normal, no un borrado seguro: alguien con conocimientos podría recuperar los datos. Si el disco va a salir del centro, haz que lo destruyan o lo limpien por completo.

Si conservas las copias, su clave queda al lado. Quien se lleve el disco podrá abrirlas.
:::

### Paso 3: Revisar

:::{figure} ../capturas/desinstalar-revisar.png
:alt: «Revisar», con lo que pasará con la dirección, los archivos, las copias y los discos, la palabra «desinstalar» escrita y el botón «Desinstalar».

{guilabel}`Revisar`, cuando se conserva todo.
:::

1. Lee qué pasará. Aquí están las carpetas donde quedará lo que conservas.
2. Si pediste eliminar algo, escribe «Eliminar» en su casilla. Hay una para los archivos y otra para las copias.
3. En la última casilla, escribe «Desinstalar». Da lo mismo si usas mayúsculas o minúsculas.
4. Presiona {guilabel}`Desinstalar`.

Desde ese momento el personal ve «Esta suite se cerró». Cuando la dirección queda libre, su navegador ya no la encuentra.

(desinstalar-progreso)=
### Paso 4: Desinstalar

:::{figure} ../capturas/desinstalar-progreso.png
:alt: «Desinstalando», con el estado de cada parte, el botón «Detener la copia» y el registro de la desinstalación.

La desinstalación, mientras hace la última copia.
:::

No apagues el servidor. Puedes cerrar la página: la desinstalación sigue sola.

La puerta de entrada de la suite se quita entre lo último. Si alguien está descargando algo de otro programa de ese servidor, la desinstalación espera a que termine, una hora como máximo. Ese programa sigue funcionando.

(desinstalar-pausa)=
#### Si te pregunta qué hacer

La desinstalación se detiene si no puede hacer la última copia o liberar la dirección. En esos dos casos todavía no ha eliminado nada, y la suite está cerrada mientras decides. Si se cortó y la retomaste, también puede detenerse por otra causa, como un disco que no está conectado, y puede haber eliminado ya una parte: corrige la causa y presiona {guilabel}`Reintentar`.

:::{figure} ../capturas/desinstalar-pausa.png
:alt: «Desinstalación en pausa», con el motivo de la falla en rojo y los botones «Reintentar», «Seguir sin la última copia» y «Cancelar y volver a abrir la suite».

Una última copia que no se pudo hacer.
:::

Lee el motivo en rojo y elige:

- {guilabel}`Reintentar`, cuando hayas corregido la causa.
- {guilabel}`Seguir sin la última copia`. Lo que el personal hizo después de la copia anterior queda solo en los archivos y en la copia de la base de datos. Si pediste eliminar los archivos, se pierde.
- {guilabel}`Seguir sin liberarla`. La dirección queda ocupada y ninguna instalación podrá usarla, tampoco una nueva de tu centro, hasta que {doc}`APS Conecta la libere </proyecto/resolver-un-problema>`.
- {guilabel}`Cancelar y volver a abrir la suite`. Todo vuelve a quedar como estaba. Este botón no aparece si la dirección ya quedó libre, o si no se sabe si quedó libre.

### Paso 5: Listo

:::{figure} ../capturas/desinstalar-listo.png
:alt: «Listo», con las carpetas de lo que se conservó, lo que se quitó y lo que sigue en el servidor.

{guilabel}`Listo`, con el informe.
:::

1. Comprueba que {guilabel}`Lo que no se pudo quitar` diga «Nada».
2. Anota las carpetas de «Lo que conservaste».
3. Presiona {guilabel}`Descargar el informe` y guárdalo fuera del servidor.
4. Si las copias estaban en otro computador, quita de él la clave SSH de este servidor, como dice el informe.

La página se cierra sola en 30 minutos.

(desinstalar-carpeta)=
### La carpeta con lo que conservaste

Se llama `conservado-<fecha>-<centro>` y está dentro de `aps-conecta`, en el mismo disco donde estaban los datos. En el disco del sistema es `/srv/aps-conecta/conservado-<fecha>-<centro>`. Si los archivos y las copias estaban en discos distintos, hay una en cada disco, y ese disco sigue conectado.

| Nombre | Qué es |
|---|---|
| `archivos` | Los archivos del personal, en carpetas normales: una por cuenta. Los de los equipos están en `__groupfolders` y las grabaciones de «IA», en `ia-grabaciones`. |
| `base-de-datos.sql` | La copia de la base de datos. Si no se pudo hacer, están la última que hizo la suite, con su fecha en el nombre, y la carpeta `base-de-datos`, que un técnico puede leer. |
| `copias` | Las copias de seguridad. |
| `clave-de-las-copias.txt` | La clave que abre las copias. Quien la tenga junto con ellas puede leerlo todo. |
| `LEEME.txt` | Qué es cada cosa y cómo volver a usar la suite. |
| `informe.txt` | El informe de la desinstalación. |

Para ver los archivos, entra al servidor como administrador. Pueden incluir datos de pacientes: guarda ese disco en un lugar seguro.

Las copias que estaban en otro computador siguen ahí, y su clave queda en esta carpeta. Si no se conservó ningún dato en el servidor, la carpeta del informe, y de esa clave, está en `/root/aps-conecta`.

(desinstalar-volver)=
### Vuelve a instalar y restaura tus datos

1. Si llevaste el disco a otro servidor, conéctalo y móntalo antes.
2. Ejecuta el {ref}`comando de instalación <instalar-gestion-aio-comando>` y abre el asistente.
3. En la primera pantalla, presiona {guilabel}`Restaurar una copia`. Para empezar de cero, presiona {guilabel}`Instalación nueva`.
4. En «Dónde están las copias», elige la que dice «Conservadas al desinstalar: …». No necesitas escribir la clave.
5. Presiona {guilabel}`Buscar las copias` y elige una fecha.
6. En «Disco para los archivos del personal», elige dónde quedarán.
7. Marca la casilla «Entiendo que se pierde todo lo guardado después del …» y presiona {guilabel}`Restaurar esta copia`. Puede tardar horas.
8. Completa el asistente hasta {guilabel}`Listo`.

Si las copias están en otro computador, elige {guilabel}`Otro computador (SSH)`, completa sus datos y escribe la clave que está en `clave-de-las-copias.txt`. En el paso 7, marca también la casilla «El servidor anterior está apagado y no se volverá a encender: dos servidores no pueden guardar en las mismas copias.», aunque instales en el mismo servidor: la suite anterior ya no está.

Las grabaciones de «IA» no vuelven con la copia: siguen en la carpeta que conservaste. La instalación nueva no cambia esa carpeta. Guárdala mientras quieras poder volver a esas fechas, y todo el tiempo que la ley pida al centro.

(desinstalar-problemas)=
## Problemas frecuentes

Donde esta tabla dice «…», la suite pone un dato de tu servidor.

| Lo que ves | Qué hacer |
|---|---|
| «La suite no funciona, pero se puede desinstalar igual.» | {ref}`Repárala primero, o sigue sin una última copia <desinstalar-suite-danada>`. |
| «No se desinstaló nada», con «… Vuelve a intentarlo cuando termine.» | Hay una copia, una actualización u otra tarea en curso. Espera a que termine y presiona {guilabel}`Volver a «Revisar»`. |
| «No se pudo escribir en …, donde se guardan las copias. Revisa su disco y sus permisos.», «No hay espacio suficiente para la copia. Libera espacio donde se guardan las copias.», «La copia no llegó a empezar. Revisa el registro con: journalctl -u aps-uninstall» o «La copia terminó con un error. Revisa su registro en el servidor con: sudo docker logs nextcloud-aio-borgbackup» | Corrige la causa y presiona {guilabel}`Reintentar`. Si no puedes, {ref}`decide si sigues sin la última copia <desinstalar-pausa>`. |
| La última copia no avanza | Puede tardar horas. Si crees que se detuvo, presiona {guilabel}`Detener la copia` y {ref}`decide si sigues sin ella <desinstalar-pausa>`. |
| «El servicio de nombres de APS Conecta no responde. Revisa la conexión a internet del servidor.» | Comprueba que el servidor tenga internet y presiona {guilabel}`Reintentar`. Si no puedes esperar, {ref}`sigue sin liberar la dirección <desinstalar-pausa>`. |
| «El servicio de nombres de APS Conecta no confirmó si la dirección quedó libre.» | Presiona {guilabel}`Reintentar`. La suite ya no se puede volver a abrir. |
| Se cortó la luz o se reinició el servidor, o el comando dice «La desinstalación se cortó. Sigue desde donde iba cuando abras el enlace, sin volver a preguntar.» | Ejecuta el mismo comando y abre el enlace. Hasta entonces la desinstalación no sigue, y la suite queda cerrada. |
| «La desinstalación está en pausa y espera tu respuesta en el navegador. No apagues el servidor.» | Abre el enlace y {ref}`elige qué hacer <desinstalar-pausa>`. |
| «La página no responde» | Ejecuta el mismo comando y abre el enlace nuevo. Si la desinstalación ya empezó, sigue sola o espera tu respuesta. |
| {guilabel}`Quitar la puerta de entrada` sigue «En curso» mucho rato | Espera, una hora como máximo: alguien descarga algo de otro programa de ese servidor. |
| «No se encuentra …, donde están …. Revisa que su disco esté conectado.» | Conecta el disco. Si la página muestra {guilabel}`Reintentar`, presiónalo. Si no, vuelve al paso 1, presiona {guilabel}`Salir sin desinstalar` y repite el comando. |
| «No se encontró la clave de las copias de seguridad, y sin ella no se podrían abrir.» | Contacta a APS Conecta. Si no necesitas las copias, vuelve a {guilabel}`Qué conservar` y elige {guilabel}`Eliminar las copias`. |
| «APS Conecta Gestión ya no funciona en este servidor, pero una parte no se pudo quitar.» | Descarga el informe y envíalo a APS Conecta. Si tiene una parte «Lo que falta», haz lo que dice. |
| «no hay nada que desinstalar: este servidor no tiene APS Conecta Gestión. No se modificó nada.» | Comprueba que estás en el servidor correcto. |
| «este servidor tiene otra instalación de Nextcloud All-in-One (imagen …), que este comando no toca. No se modificó nada.» | Esa instalación no es de APS Conecta. Pregunta a quien la mantiene. |
| «la desinstalación se pide en un terminal del servidor. No se modificó nada.» | Entra al servidor y ejecuta el comando ahí, no desde una tarea programada. |
| «Docker no responde. Reinícialo con: sudo systemctl restart docker» o «La imagen del contenedor maestro no está en este servidor. Vuelve a ejecutar el instalador.» | Si Docker no responde, reinícialo como dice el mensaje y repite el comando. Si no se resuelve, usa el {ref}`comando de instalación y su menú <desinstalar-comando>`. |
| «la página se está abriendo o cerrando. Espera un momento y vuelve a ejecutar el comando.» | Espera un minuto y repite el comando. |
