---
tipo: referencia
audiencia: administracion
apps: [gestion-aio]
resumen: "Los pasos de instalación del Provisionador en su orden: qué escribe cada uno en la suite, por qué, la comprobación final y la actualización."
---
# Aprovisionamiento

## Resumen

El Provisionador de [APS-Conecta/gestion-aio](https://github.com/APS-Conecta/gestion-aio) aprovisiona la suite con los pasos de instalación de `aps/provisionador/steps/`, un módulo por paso.
Cada paso declara su nombre (`NAME`), con el que el avance de la instalación lo muestra, y los pasos que deben estar completos antes de que se ejecute (`NEEDS`).
Al presionar «Instalar» en «Revisar», el Provisionador ejecuta, uno tras otro, cada paso cuyos pasos necesarios están completos.
Un paso que falla muestra su motivo en español; los pasos que lo necesitan esperan y dicen a cuál esperan, y un paso que no lo necesita se ejecuta igual.
«Reintentar» repite los pasos fallidos y los que esperan, nunca uno completado, y el trabajo de cada paso es idempotente.

Cuando todos los pasos están completos, la comprobación final de la instalación compara, paso por paso, lo que cada paso declaró con lo que tiene la suite en marcha y, para el personal, también con lo que «Equipos» declara en ese momento: un paso con diferencias vuelve a fallar.
Con la comprobación limpia, el cierre de cada paso que lo tiene hace el trabajo que no puede correr durante una instalación.
«Listo» exige todos los pasos completos, la comprobación limpia y cada cierre hecho.
Un paso que seguía en curso cuando el Provisionador arranca quedó cortado por un reinicio, y la instalación continúa sola.

## Tabla

Los pasos aparecen en el orden en que se ejecutan; la primera columna da el nombre del paso y su módulo en `aps/provisionador/steps/`.

| Paso | Qué escribe | Por qué |
|---|---|---|
| «Dirección de la suite» (`address.py`) | Hace que el nombre de la suite apunte a la dirección interna del servidor; la suite responde en ese nombre cuando la imagen de Caddy de la suite obtiene su certificado mediante el desafío DNS del servicio de nombres. Su parte de la comprobación final espera hasta diez minutos a que la suite responda en `https://<nombre>` con su certificado. | Con «Listo», el personal puede abrir la suite, y el Provisionador puede indicar si el computador del operador la alcanza. |
| «Componentes» (`components.py`) | Con los interruptores propios de AIO, enciende «Talk», «Euro-Office», «Imaginary», «ClamAV (antivirus)» y «Búsqueda de texto completo», y apaga los demás contenedores opcionales de AIO, HaRP entre ellos. En un servidor con al menos 4 CPU y 8 GiB de memoria enciende también el «Grabador de Talk», sin elección del operador. | Ninguna aplicación que agrega la suite es una ExApp, y HaRP alcanza el socket de Docker. El umbral del grabador suma a los mínimos del arranque una grabación, que ocupa cerca de 200 % de CPU y un navegador de 2 GiB. |
| «Almacenamiento» (`storage.py`) | Antes de que AIO cree por primera vez el contenedor del servidor (`nextcloud-aio-nextcloud`), monta de forma permanente cada disco elegido en «Almacenamiento» bajo `/mnt/aps-conecta/<uuid>` (un disco ya montado al arrancar conserva su punto de montaje), y AIO guarda los archivos del personal en la carpeta `aps-conecta/archivos` del disco de archivos, su `NEXTCLOUD_DATADIR`. Los archivos en el disco del sistema, o sin disco de archivos, quedan en el volumen propio de AIO. El disco de copias se monta cuando la copia va a él. | El arranque del contenedor maestro pasa ese `NEXTCLOUD_DATADIR` desde entonces. El paso no formatea, no particiona ni borra nada. |
| «Copias de seguridad» (`backups.py`) | La copia nocturna propia de AIO, hacia el destino elegido en «Almacenamiento»: la carpeta de copias de seguridad de este servidor (`/var/backups/aps-conecta`), la carpeta `aps-conecta/copias` del disco de copias o un repositorio en otro computador por SSH. Antes prueba el destino: escribe un archivo en la carpeta y lo borra de inmediato, o alcanza el otro computador con la clave de AIO y solo con Borg. Su cierre, al llegar a «Listo», fija la hora de la copia en las 06:00 UTC (las 02:00 o las 03:00 en Chile continental) y enciende las actualizaciones automáticas de AIO. | «Listo» nunca llega con una copia que no puede hacerse. La hora se fija solo al llegar a «Listo» porque la copia nocturna detiene la suite: a las 06:00 UTC, durante una instalación, cortaría para siempre la primera instalación del servidor o lo detendría bajo los pasos en curso. Después de «Listo», el destino es de la página de AIO. |
| «Inicio de la suite» (`start.py`) | Hace que AIO descargue, cree e inicie cada contenedor, Apache al final, y espera a que cada contenedor responda; escribe en «Registro de la instalación» el estado de cada contenedor al leerlo por primera vez y cada vez que cambia. | Los pasos siguientes configuran la suite en marcha. Una vez que Apache corre, AIO ya inició la suite, y el paso no vuelve a pedir el inicio; después de un reinicio del Provisionador, espera el inicio que AIO ya recibió en lugar de enviar otro. |
| «Aplicaciones» (`apps.py`) | Cada aplicación por defecto de la lista de aplicaciones de la suite (`aps/pins.json`) y las aplicaciones opcionales marcadas en «Revisar». Una aplicación propia o un fork viene en la imagen de la suite, en la versión que fija esa lista, y el paso la activa. Su publicación se comprueba al construir la imagen, antes de desempaquetarla: la clave de aplicaciones firmó su `SHA256SUMS`, que trae la suma del paquete, y el paquete contiene solo la carpeta de la aplicación, en la versión que nombra su etiqueta. Al actualizar la suite, el inicio de Nextcloud pasa las instaladas a la versión de la imagen nueva. Una aplicación de tienda viene de la tienda de aplicaciones abierta de {vendor}`Nextcloud`. | Las aplicaciones de los componentes (Talk, Euro-Office, el antivirus y la búsqueda de texto completo) las instala AIO con el interruptor de cada componente, salvo el proveedor de archivos de la búsqueda y el conector de Euro-Office, cuyos forks reemplazan las copias de tienda de AIO. Una aplicación que falla aparece con su motivo mientras las demás se instalan, y «Reintentar» instala las que fallaron. |
| «Archivo de contraseñas» (`passwords.py`) | `contrasenas.txt`, en la carpeta del Provisionador (`/var/lib/aps-conecta/provisionador`) y legible solo por root: la primera contraseña del administrador de la suite (`admin`), la frase de contraseña de AIO, la contraseña de cifrado de las copias y la primera contraseña de cada cuenta que crea la instalación, que se guarda junto a él en `first-passwords.json`. | El archivo se entrega en «Listo», y una restauración en otro servidor pide la contraseña de cifrado. La primera contraseña de una cuenta se crea una vez y se conserva: repetir el paso o cambiar el nombre de la cuenta nunca la cambia. Sin la contraseña de cifrado de las copias no se escribe ningún archivo. |
| «Pasos de la suite» (`suite_steps.py`) | Instala el proveedor de archivos de la búsqueda, `files_fulltextsearch`, si falta; entrega las respuestas del asistente, el color del menú y el nombre, la dirección, el lema y los colores de la suite a la aplicación «Administración de la suite» (`aps_suite`), y ejecuta los pasos pendientes de esa aplicación con `occ aps_suite:steps`. Esa aplicación crea los grupos de la suite; lo que escribe cada paso está en [Los pasos de la aplicación de la suite](#aprovisionamiento-suite). Su parte de la comprobación final revisa solo que las tres aplicaciones de la búsqueda estén habilitadas. | Los ajustes de Nextcloud viajan con la versión de la suite: un servidor ejecuta los que todavía no ejecutó y conserva lo que cambió quien lo administra, con {ref}`algunas excepciones <aprovisionamiento-cambios>`. |
| «Cuentas de cargo» (`cargo_accounts.py`) | Una cuenta por cargo: `director` y `subdirector` son las únicas cuentas fijas; siguen una jefatura por cada unidad que «Equipos» declara (`jefe.some`, «Jefe/a de SOME», para SOME; `jefe.farmacia`, «Jefe/a de Farmacia (Director/a Técnico/a)», para Farmacia; y `jefe.<unidad>` con Cargo «Jefe/a de Unidad», que se muestra como «Jefe/a de \<Unidad>», para cada otra unidad, como `jefe.dental`), una por sector, `jefe.<sector>` (`jefe.norte`), y una por programa, `jefe.<programa>` (`jefe.cardiovascular`), o `jefe.programa-<programa>` cuando un sector o una unidad ya tiene ese nombre de usuario (si también está tomado, la instalación rechaza el programa). Cada una queda en su rol, en `cat-jefaturas`, en `all-staff` y, si es la jefatura de un sector o de una unidad, en su grupo de equipo, con su primera contraseña en el archivo de contraseñas. `director` y `subdirector` administran el grupo `all-staff`; la jefatura de un sector o de una unidad, solo su grupo de equipo; la de un programa, ninguno. | `director` y `subdirector` pueden fijar una contraseña temporal a cualquier persona del personal; la jefatura de un sector o de una unidad, solo a las personas de su grupo de equipo; ninguna, a una cuenta de administración. Ninguna otra cuenta administra un grupo, salvo lo que una actualización conserva de lo que los administradores agregaron después de «Listo». Una cuenta que ya existe conserva su contraseña. |
| «Estadística para SOME» (`estadistica.py`) | Si se marcó Estadística en «Revisar», instala la aplicación si falta y delega su administración en `role-jefe-some`, sin quitar otras delegaciones. | La jefatura de SOME configura Estadística sin administrar la suite. |
| «Carpetas de equipo y permisos» (`folders.py`) | Asegura Groupfolders y crea una carpeta de grupo por cada unidad que «Equipos» declara (`Unidades/<nombre>`; una instalación nueva parte con SOME, Farmacia, Dental, OIRS y Estadística-REM, y el operador quita o agrega unidades), por cada sector (`Sectores/Sector <nombre>`) y por cada programa (`Programas/<nombre>`), y `Protocolos y normativa`, donde `all-staff` lee, escribe, borra y comparte; `Unidades/Dirección` y `Unidades/Subdirección`, donde solo lo hacen `role-director-cesfam`, `role-subdirector-jefe-tecnico` y `role-secretario-direccion`. Ningún otro grupo recibe permisos. Si se marcó Recursos Humanos en «Revisar», crea `Unidades/Recursos Humanos` para esos tres roles y `role-recursos-humanos`. Si se marcó Estadística, crea `REM`, donde `all-staff` lee y `role-jefe-some` lee, escribe y borra, sin compartir. | Las carpetas `Dirección` y `Subdirección` solo las ve el equipo directivo. `Unidades/Recursos Humanos` y `REM` reciben sus permisos solo al crearse: desde entonces el paso solo comprueba que existen, y Recursos Humanos administra los grupos de la suya. Una actualización conserva los permisos que los administradores agregaron después de «Listo». |
| «IA» (`local_ai.py`) | Paso opcional, apagado por defecto, que el operador enciende o apaga en «Revisar». Encendido: el contenedor comunitario «ollama» corre junto al servidor con la GPU que encuentra (NVIDIA, AMD o Intel) o con la CPU, una solicitud a la vez, con el contexto de 8192 tokens del modelo y un tope de memoria; el modelo elegido en «Revisar», de la lista de `aps/provisionador/model.json`, se descarga por su etiqueta y se conserva solo en su digest; el conector compatible con OpenAI (`integration_openai`) apunta a Ollama con ese modelo, un tiempo límite de 900 s por solicitud, `max_tokens` en 1000 y el razonamiento apagado; «IA» se instala después del conector y recibe en su configuración la lista de grupos de cargo del establecimiento, los equipos que ofrece como destinos de «Escriba Virtual» (`escriba_teams`) y los grupos de cargo de la dirección y la subdirección, que administran todos esos destinos (`escriba_managers`). Al instalar, el paso delega la página de «IA» al grupo «Jefaturas» (`cat-jefaturas`). Con al menos 14 GiB de memoria, el modelo de voz corre también, en el contenedor comunitario «speech», y el conector recibe su dirección (`stt_url`). Apagado: el conector e «IA» se deshabilitan y los contenedores se detienen; quedan los datos de «IA» y el volumen de Ollama, con el modelo. | La suite obtiene un proveedor de generación de texto. `max_tokens` hace predecible el tamaño de los fragmentos de «IA», y el razonamiento apagado evita que el modelo gaste sus tokens antes de responder. Con menos de 12 GiB de memoria, fuera de x86_64 o sin AVX2, el paso se niega y nombra el mínimo; con menos de 14 GiB omite el modelo de voz y lo dice en el resumen. Solo una versión de la suite mueve la imagen de Ollama y la versión de cada modelo de la lista. |
| «Cuentas del personal» (`people.py`) | Una cuenta por persona de la planilla del personal cargada en «Equipos», con su nombre mostrado, su correo electrónico y sus grupos: `all-staff`, el de su cargo y el de su categoría, el grupo de equipo de su «Sector o unidad» y, para el primer administrador, `admin`. Una persona retirada con «Retirar», o que una planilla corregida deja fuera después de que la instalación creó su cuenta, conserva su cuenta, sus archivos y lo que compartió, deshabilitada y fuera de los grupos que administra la instalación. La primera contraseña de cada cuenta nueva se crea una vez y va al archivo de contraseñas. | El paso aplica el personal como lo declaraba «Equipos» al presionar «Instalar» o «Reintentar»; su parte de la comprobación final lo compara con lo que «Equipos» declara en ese momento, y un cambio posterior espera a «Reintentar». Cualquier otro grupo, y cualquier cuenta que la instalación no creó, queda como la tiene el servidor. |
| «Cuentas de servicio y de cargo» (`account_groups.py`) | Deja en el grupo `cargo-accounts` («Cargos») exactamente las cuentas de cargo, y en `service-accounts` («Cuentas de servicio») las cuentas propias de «IA» que tiene el servidor, `ia-lectura` e `ia-grabaciones`. | Va después de «IA», que crea sus cuentas. |
| «Página de bienvenida» (`suite_steps_again.py`) | Ejecuta otra vez los pasos pendientes de la aplicación de la suite, ya con «IA», si se marcó, y con el enlace público del calendario «Efemérides Salud». Entre ellos, `0019-welcome` prepara «Inicio» ([Los pasos de la aplicación de la suite](#aprovisionamiento-suite)). | «Inicio» muestra las aplicaciones habilitadas y los días de ese calendario, así que se prepara al final. |

(aprovisionamiento-suite)=
### Los pasos de la aplicación de la suite

:::{note}
La versión 1.4.0 no tiene la aplicación de la suite. En ella, los pasos del asistente vuelven a escribir todos sus ajustes cada vez que ejecutas el comando de instalación, también los que hayas cambiado, y el registro no lo dice.
:::

El asistente los muestra como uno solo, «Pasos de la suite».
Cada uno es un archivo de `aps/suite/lib/Steps/`, y se ejecutan en el orden de su número:

| Paso | Qué escribe | Por qué |
|---|---|---|
| `0001-timezone` | `default_timezone` y `logtimezone` con la zona horaria del centro: `Pacific/Easter` en Isla de Pascua, `America/Punta_Arenas` en la región de Magallanes y de la Antártica Chilena y `America/Santiago` en el resto del país. | Sin ellas, los relojes del servidor y su registro usan UTC. |
| `0002-jobs` | `backgroundjobs_mode` de `core` en `cron` y `maintenance_window_start` en `1`. | Las {doc}`tareas en segundo plano </administracion/servidor/background-jobs-configuration>` corren desde el cron de AIO. La ventana de las tareas diarias pesadas abre a la 01:00 UTC por cuatro horas, las 21:00 o las 22:00 en Chile continental, y cierra una hora antes de la copia nocturna de AIO, que detiene la suite. |
| `0003-menu` | `background-color` y `background-color-to` de Custom Menu (`side_menu`) con el violeta oscuro (`--aps-violet-dark`) de la ficha de tokens de marca, que el Provisionador entrega. | El tema muestra el logotipo de la cabecera en el panel del menú. |
| `0004-office` | Habilita la entrada Office propia del servidor (`office`); en el conector `eurooffice`, `defFormats` y `editFormats` con los formatos ODF (`odt`, `ods` y `odp`), `sameTab` en `true` y `enableSharing` en `false`, `DocumentServerInternalUrl` en `http://nextcloud-aio-eurooffice/` y `StorageUrl` en `http://nextcloud-aio-apache.nextcloud-aio:23973/`. | La entrada Office, habilitada para todo el personal, crea y lista los documentos, y Euro-Office los abre por defecto. ODF se abre y se edita en Euro-Office, con pérdida de formato; OOXML conserva el valor por defecto del conector. En un navegador de escritorio, el documento se abre en la misma pestaña, bajo la barra superior de la suite; en un teléfono o una tableta, a pantalla completa en una pestaña nueva. Los navegadores alcanzan Euro-Office en el nombre de la suite; el servidor y Euro-Office se alcanzan dentro de la red de la suite, sin depender de su certificado. |
| `0005-antivirus` | `av_infected_action` de `files_antivirus` en `delete`, en lugar del `only_log` de AIO. El contenedor de ClamAV y la aplicación los instala AIO con su interruptor. | La aplicación analiza cada subida y borra la infectada; con `delete`, el análisis de fondo también borra lo que encuentre infectado después. |
| `0006-locale` | `default_language` y `force_language` en `es`, `default_locale` en `es_CL` y `default_phone_region` en `CL`. | Español para todas las personas, con la única traducción al español del núcleo (`es`), cualquiera sea el {doc}`idioma </administracion/servidor/language-configuration>` que pida el navegador; `es_CL` da el formato chileno de fechas, números y teléfonos. |
| `0007-certificates` | El servidor confía en las autoridades de la carpeta propia de AIO que AIO entrega a Talk: las raíces de prueba de Let's Encrypt de una compilación de prueba. Una versión publicada no tiene ninguna. | Las solicitudes propias del servidor al nombre de la suite, entre ellas la señalización de Talk, verifican así el certificado de una compilación de prueba. |
| `0008-security` | `remember_login_cookie_lifetime` en `0`; habilita `admin_audit`. | Las estaciones clínicas son compartidas: con `0`, «Recordarme» no aparece y se rechaza. `admin_audit` registra las acciones administrativas. |
| `0009-establishment` | En la configuración de Estadística, `deis_code`, `establishment_type` y `comuna_cut`: el código DEIS, el tipo del registro y el código CUT de la comuna; en la de Recursos Humanos, `establishment`, el nombre corto del establecimiento, que imprime en cada comprobante. Las escribe esté o no habilitada la aplicación. | Las aplicaciones leen el establecimiento de su configuración y nunca la escriben; una aplicación habilitada después de la instalación las encuentra. Estadística lee un código que no tiene seis dígitos como ningún establecimiento, sin avisar: ante un código así, el paso falla y no escribe la configuración de ninguna aplicación. |
| `0010-search` | El primer índice, con `occ fulltextsearch:index`, cuando AIO ya habilitó `fulltextsearch`. En un servidor que se actualiza y ya tiene su índice, no lo construye de nuevo. | El índice se construye con el comando propio de la búsqueda, como en el primer inicio de AIO, y la tarea de índice, que corre el cron de AIO, lo mantiene al día. El fork de `files_fulltextsearch` reemplaza la versión de la tienda, que no encuentra archivos de un nombre de usuario con punto (`aps/keep-list.txt`). |
| `0011-groups` | Los grupos que faltan: `all-staff` («Todo el personal»), `service-accounts` («Cuentas de servicio»), `cargo-accounts` («Cargos»), un grupo de equipo `team-*` por cada sector y cada unidad de «Equipos» (`team-norte`, «Sector Norte»), las cuatro categorías `cat-*` y los 43 roles compartidos `role-*`, con nombres en español; los fijos, con su identificador y su nombre, están en `aps/suite/lib/groups.json`; un nombre que nombra el tipo de establecimiento usa el tipo DEIS del centro («Director/a de SAPU»). | Los grupos no se anidan: una cuenta está en `all-staff`, en la categoría de su rol, en su rol y en su grupo de equipo, y cada carpeta da permisos a grupos. Un grupo de equipo reúne a las personas del sector o de la unidad y a su jefatura, y no abre carpetas. Un programa tiene carpeta y jefatura, pero no grupo. |
| `0012-theme` | En `theming`, el nombre «APS Conecta Gestión», `productName`, la URL `https://apsconecta.cl`, el lema, el violeta y el violeta oscuro de los tokens, los logotipos, el favicon, el color de fondo y `disable-user-theming`. `theme` en `apsconecta`, `enforce_theme` en `light`, `lost_password_link` hacia la página de ayuda, `skeletondirectory` y `customclient_ios_appid` vacíos, y `knowledgebaseenabled`, `simpleSignUpLink.shown` y `updatechecker` en `false`. En la carpeta del tema, `/var/www/html/themes/apsconecta`, el nombre corto del establecimiento, en `core/css/site.css` y en la página de ayuda de contraseña (`contrasena.html`). Deshabilita `nextcloud_announcements`, `firstrunwizard`, `survey_client` y `support`. | La {doc}`marca </administracion/servidor/theming>` es la misma en cada servidor. El resto de la carpeta del tema viene en la imagen de la suite, y el contenedor de Nextcloud la copia cada vez que se inicia: la ficha de tokens de marca, sus fuentes y el favicon, las imágenes, las traducciones, que nombran la suite «APS Conecta Gestión», y `defaults.php`, que leen las pantallas de mantenimiento, actualización y error, porque omiten `theming`. La voz propia del servidor calla: anuncios, diapositivas del primer inicio, encuesta de uso, soporte, enlaces de ayuda, enlace de cuenta gratuita, avisos de actualización y aviso de la app de iOS. La carpeta personal de una cuenta nueva empieza vacía. «¿Contraseña olvidada?» abre la página de ayuda en lugar del restablecimiento por correo: la suite no envía correo, y una persona recibe una contraseña temporal en persona. |
| `0013-sessions` | Borra `session_lifetime` y `session_keepalive` si todavía tienen el valor que les dio la instalación de una versión anterior. | La suite no cierra ninguna sesión por tiempo: rigen los valores propios de {vendor}`Nextcloud`, y una página abierta mantiene la sesión. Por eso un computador compartido necesita «Cerrar sesión», como explica {doc}`Seguridad </administracion/seguridad>`. |
| `0019-welcome` | `defaultapp` en `intravox`, `groupfolder_name` de IntraVox en `Intranet` y Dashboard deshabilitado. IntraVox escribe «Inicio», las páginas de los equipos y de los avisos, «Protocolos y normativa», «Directorio», «Ayuda» y el menú. En la carpeta de grupo `Intranet`, `all-staff` y `admin` leen, escriben, borran y comparten, salvo en «Inicio», el menú y los avisos del establecimiento, que solo cambian `cat-jefaturas` y `admin`; los grupos propios de IntraVox no tienen permisos. | Todo el personal llega a IntraVox («Inicio»), el único inicio: Dashboard, un segundo inicio con los widgets propios del servidor, queda apagado, y sin IntraVox el servidor abre Archivos. IntraVox sigue los permisos de la carpeta. |

Un paso ya ejecutado no se repite en ese servidor, salvo algunos, que se ejecutan en cada actualización. Entre ellos, `0011-groups` crea los grupos que falten, también los que agrega una versión nueva de la suite; `0005-antivirus`, `0008-security` y `0012-theme` vuelven a poner {ref}`los ajustes de seguridad y la marca <aprovisionamiento-vuelven>`, y `0019-welcome` vuelve a preparar {ref}`«Inicio» <aprovisionamiento-inicio>`.
Un paso al que le falta algo queda pendiente y los siguientes continúan: `0003-menu` espera el color del menú, `0009-establishment` y `0011-groups`, el centro, `0010-search`, que `fulltextsearch` esté habilitada, `0012-theme`, la marca que entrega el Provisionador, y `0019-welcome`, el enlace del calendario «Efemérides Salud».
Un paso que falla también queda pendiente y los siguientes continúan; en cambio, un paso del Provisionador que falla deja en espera a los que lo necesitan.

**Si uno de estos pasos falla**, la comprobación «Pasos de la suite» de «Configuraciones de administración → Vista general» muestra un error con el nombre del paso y su motivo.
El paso se ejecuta de nuevo al presionar «Reintentar» en el asistente o, si la instalación ya terminó, en la próxima actualización de la suite, y el error desaparece cuando se ejecuta sin fallar.
Si sigue después de esa actualización, contacta a APS Conecta.

**Si «Pasos de la suite» queda en rojo en el asistente**, presiona «Reintentar»: ejecuta solo los pasos pendientes.
Si el motivo dice que AIO desactivó la búsqueda de texto completo, o si el paso vuelve a fallar, contacta a APS Conecta.

(aprovisionamiento-cambios)=
**Si cambias uno de estos ajustes** o el nombre de un grupo, la suite conserva tu cambio, también al actualizarse, con estas excepciones:

- Los ajustes de seguridad y la marca {ref}`vuelven en cada actualización <aprovisionamiento-vuelven>`.
- «Inicio» y los permisos de su carpeta tienen {ref}`sus propias reglas <aprovisionamiento-inicio>`.
- `maintenance_window_start` y `av_infected_action` vuelven al valor de la tabla cada vez que se inicia el contenedor de Nextcloud.
- `0013-sessions` se ejecuta una sola vez: la duración de sesión que definas después se conserva.
- Un grupo de `0011-groups` que eliminas vuelve en la próxima actualización, vacío y con el nombre que le da la suite: agrega otra vez sus cuentas.

(aprovisionamiento-vuelven)=
**Cada actualización vuelve a poner los ajustes de seguridad y la marca**, aunque alguien los haya cambiado:

| Ajuste | Cómo queda |
|---|---|
| «Recordarme», en el inicio de sesión | No aparece, y el servidor lo rechaza. |
| La aplicación «Auditoría / Registro» (`admin_audit`) | Habilitada. |
| «Cuando se encuentren archivos infectados durante la búsqueda en segundo plano», en los ajustes del antivirus | «Borrar archivo». |
| La marca: el nombre de la suite, los logotipos, los colores y lo demás de la fila `0012-theme` | La de APS Conecta Gestión. Solo se conserva tu cambio en `skeletondirectory` y en el nombre del establecimiento. |

«Configuraciones de administración → Registros» nombra el ajuste que una actualización volvió a poner, por ejemplo «La suite volvió a poner «remember_login_cookie_lifetime» en el valor que fija en cada actualización.».
El del antivirus no aparece ahí: ya volvió antes, al iniciarse el contenedor de Nextcloud.

La copia nocturna no está entre estos ajustes. Si alguien la desactiva en la página de AIO, la suite tampoco se actualiza sola de noche, y el comando de instalación se niega a actualizarla. Para activarla otra vez, envía su hora en «Copia de seguridad diaria y actualizaciones automáticas», en la misma página.

(aprovisionamiento-inicio)=
**Cada actualización vuelve a preparar «Inicio»**, poco después de que la suite arranca, y conserva lo que cambiaron las personas:

| Qué | Qué hace la actualización |
|---|---|
| «Inicio», si nadie lo editó | Lo reemplaza por el de la versión nueva, con las aplicaciones habilitadas en ese momento. |
| «Inicio», si alguien lo editó | Lo deja como está. Si hay uno nuevo, quienes administran la suite reciben la notificación «Hay un nuevo Inicio disponible». Para usarlo, entra a «Configuraciones de administración → Inicio» y presiona «Adoptar el nuevo Inicio»: el anterior queda en las versiones de la página. |
| Las demás páginas y el menú | Los conserva. Una página que creó la suite y que borraste vuelve con su contenido inicial. En el menú, un equipo que quitaste vuelve, y uno al que le cambiaste el nombre recupera el suyo. |
| La aplicación que se abre al entrar (`defaultapp`) y Dashboard | Conserva tu cambio: si habilitas Dashboard, sigue habilitado. |
| Los permisos de la carpeta `Intranet` | Vuelve a poner los de la fila `0019-welcome`. Conserva los que diste a otros grupos. También sigue cerrada una página que el personal no puede leer, salvo «Inicio» y los avisos del establecimiento. |

**Si cambia el nombre del establecimiento**, cámbialo en el ajuste `establishment_name` de la aplicación de la suite, no en la carpeta del tema: el paso `0012-theme` escribe de nuevo esos archivos.
Con los dos comandos siguientes, en el servidor, el nombre nuevo queda en el inicio de sesión, en la barra superior y en la página de ayuda de contraseña:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud php occ config:app:set aps_suite establishment_name --value="CESFAM Los Castaños"
sudo docker exec --user www-data nextcloud-aio-nextcloud php occ aps_suite:steps
```

El primer comando también cambia el nombre que muestran el tótem, su ticket y la pantalla de la sala de espera: recarga esas páginas para verlo.

Un navegador que ya abrió la suite puede mostrar el nombre anterior hasta la próxima versión de la suite.

## Notas

### Orden de los pasos

Los pasos sin `NEEDS` van primero; después, en cada vuelta, los pasos cuyos pasos necesarios ya están ordenados, y los de una misma vuelta por su identificador, el nombre de su módulo.

- «Copias de seguridad» necesita «Almacenamiento».
- «Inicio de la suite» necesita «Componentes», «Almacenamiento» y «Copias de seguridad».
- «Aplicaciones», «Archivo de contraseñas» y «Pasos de la suite» necesitan «Inicio de la suite».
- «Cuentas de cargo», «Estadística para SOME», «Carpetas de equipo y permisos» y «Cuentas del personal» necesitan «Pasos de la suite», que crea los grupos; «IA» necesita «Pasos de la suite» e «Inicio de la suite».
- «Cuentas de servicio y de cargo» necesita «Cuentas de cargo» e «IA».
- «Página de bienvenida» necesita «Pasos de la suite», «IA» y «Efemérides Salud», que crea el calendario.

Un paso que configura una aplicación la obtiene con `steps.apps.ensure`, que la instala si falta, en lugar de necesitar «Aplicaciones»: la falla de otra aplicación no lo detiene.

### Lo que declara el asistente

Los pasos leen lo que el operador declaró en el {doc}`asistente </administracion/instalar-gestion-aio>`, tal como estaba al presionar «Instalar» o «Reintentar»: el establecimiento buscado en el registro DEIS en «Centro», con su nombre, su nombre corto, su código, su tipo, su comuna y su zona horaria; los sectores, programas y unidades de «Equipos» y el personal de su planilla; el disco de archivos y el destino de las copias de «Almacenamiento», y las aplicaciones opcionales e «IA» de «Revisar».
Un equipo es un sector, un programa o una unidad de «Equipos»: «Norte», «Sector Norte» y «sector norte» son un mismo equipo, Sector Norte, con el identificador `sector-norte` y la carpeta `Sectores/Sector Norte`; «Cardiovascular» y «Programa Cardiovascular» son `prog-cardiovascular`, en `Programas/Cardiovascular`; «Dental» es `unidad-dental`, en `Unidades/Dental`.

### Cierre y actualización

Dos pasos tienen cierre (`finish`): «Copias de seguridad» e «IA», que recibe en su configuración la hora de la copia nocturna.
Después de «Listo», una actualización no vuelve a ejecutar los pasos del Provisionador, tampoco si la inicias con el comando de instalación.
El inicio del contenedor de Nextcloud ejecuta con `occ upgrade` los pasos pendientes de la aplicación de la suite.

### Registro de la instalación

«Registro de la instalación» guarda las últimas 200 líneas, con fecha y hora, y el registro del sistema del Provisionador (`journalctl -u aps-provisionador`) también las recibe: cada «Instalar», «Reintentar» e instalación reanudada, cada estado de un paso con su motivo, la comprobación final y lo que encuentra, y «Listo».
Solo contiene textos propios de la suite: nunca un secreto ni lo que imprimieron `occ` o AIO.
