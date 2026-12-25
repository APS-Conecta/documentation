---
tipo: guia
audiencia: administracion
apps: [ia]
resumen: "Encender «Escriba Virtual» y elegir sus grupos, leer su parte de «Estado», vigilar el disco de las grabaciones y atender las reuniones interrumpidas."
---
# «Escriba Virtual»

## Objetivo

«Escriba Virtual» es la sección de «IA» con la que una persona actúa como Secretario de actas: graba una reunión y recibe su acta. Lo que ve el personal está en {doc}`/usuario/escriba-virtual`.

Esta guía es para quien administra el servidor: encender la sección o apagarla, elegir los grupos que la usan, leer su parte de «Estado» y vigilar el disco de las grabaciones, atender las reuniones interrumpidas sin escuchar ni leer nada de lo grabado, y conocer las reglas de privacidad fijas: la grabación y la transcripción se borran al finalizar el acta o un día después de escrita, solo se transcribe español y las grabaciones quedan fuera de las copias de seguridad.

La sección se administra en la página de «IA», que se puede delegar a un grupo que no sea de administración, como dice {doc}`ia`.

## Requisitos

- Nextcloud 34 con PHP 8.2 a 8.5, como pide «IA» en su `appinfo/info.xml`. «IA» es una aplicación opcional de la suite: el asistente de instalación de APS Conecta Gestión la ofrece desactivada por omisión.
- El modelo de voz: la transcripción la hace Parakeet Ultra, el Parakeet TDT 0.6B v3 de NVIDIA que Moondream siguió entrenando, en el archivo de 8 bits que publica handy-computer. El modelo de NVIDIA y el de Moondream tienen licencia CC-BY 4.0, que pide acreditarlos. La suite lo sirve en un contenedor propio y lo instala con el paso «IA», solo en servidores con 14 GiB de memoria o más; en los más chicos lo salta, con la razón en el resumen de la instalación o de la actualización, y «IA» sigue funcionando sin él. Cada pieza de grabación se le pide como tarea `core:audio2text` a través del conector estándar y su dirección de voz; «IA» nunca llama al contenedor directamente.
- El modelo de texto: el acta la redacta el modelo con que «IA» revisa documentos (`core:text2text`), como dice {doc}`ia`.
- Un disco con espacio para las grabaciones: no se puede comenzar una reunión con menos de 1 GB libres, y los administradores reciben un aviso cuando quedan menos de 5 GB.

## Pasos

### Encender «Escriba Virtual» y elegir los grupos

1. Abrir **Configuraciones de administración** y elegir la sección **IA**.
2. En **Escriba Virtual**, activar o desactivar **«Escriba Virtual» encendido**.
3. En **Grupos que lo usan**, buscar y agregar los grupos que pueden grabar reuniones. Sin grupos, «Lo usa todo el personal.»; con ellos, «Lo usan solo los miembros de estos grupos.»

Cada cambio se guarda solo, con el aviso «Guardado». Encendida y sin grupos, la sección la ve todo el personal, mientras el servidor tenga un proveedor de voz que responda; apagada, no la ve nadie.

:::{figure} ../../capturas/ia-escriba-ajustes.png
:alt: La sección «Escriba Virtual» de la configuración: el interruptor ««Escriba Virtual» encendido», «Grupos que lo usan» vacío con «Lo usa todo el personal.», el membrete con el nombre del establecimiento, el botón «Cambiar en Diseño» y las reglas fijas.

La sección «Escriba Virtual» de las configuraciones de administración.
:::

### Cambiar el membrete

Las actas llevan arriba el membrete: el nombre y el logo del establecimiento, tomados del diseño de la plataforma.

1. En **Escriba Virtual**, ver la vista previa del membrete, que solo se lee.
2. Presionar **Cambiar en Diseño** y ajustar el nombre y el logo allí.

### Las reglas fijas

La página de administración muestra tres hechos que nadie puede cambiar desde ella, para que las reglas de privacidad no se muevan por error:

- «La grabación y la transcripción se borran al finalizar el acta, o un día después de escrita.»
- «Idioma: español.»
- Las grabaciones no entran en las copias de seguridad.

### Leer «Estado»

«Estado», al comienzo de la página de «IA», muestra cómo va «Escriba Virtual» además del resto de «IA», como dice {doc}`ia`. Lo propio de esta sección:

| Parte | Contenido |
|---|---|
| **Modelo de voz** | Junto al **Modelo**: «Responde», «No responde» o «Sin comprobar todavía», con la hora de la última respuesta o desde cuándo no responde. Nunca nombra al motor detrás. |
| **Piezas de grabación por transcribir** | En **Trabajo pendiente**: las piezas que esperan al modelo de voz, junto a las actas de reuniones que esperan al modelo |
| **Grabaciones** | «Usado por las grabaciones» y «Libre» en el disco que las guarda, con la nota «Las grabaciones no entran en las copias de seguridad.» |
| **Reuniones interrumpidas** | Cada reunión cuya grabación se cortó y que nadie ha continuado ni terminado, con su Secretario, el tiempo grabado, cuándo se cortó y cuándo se terminará sola; nada de lo grabado |

:::{figure} ../../capturas/ia-escriba-estado.png
:alt: «Estado»: el «Modelo de voz» con «Responde», las «Piezas de grabación por transcribir» y las «Actas de reuniones» en «Trabajo pendiente», «Grabaciones» con «Usado por las grabaciones», «Libre» y la nota de las copias de seguridad, y una «Reunión interrumpida» con quién la grabó y cuándo se termina sola.

«Estado» con las partes de «Escriba Virtual».
:::

- Si ningún proveedor responde `core:audio2text`, «Estado» lo dice en un aviso: «Escriba Virtual» no puede transcribir reuniones hasta que se revise el conector y su dirección de voz, y la sección no aparece en «IA».
- Si el modelo de voz no responde 30 minutos seguidos, cada administrador recibe la notificación «El modelo de voz de «IA» no responde desde hace 30 minutos», y «Estado» muestra desde cuándo no responde. Las piezas que lleguen mientras tanto fallan. El tiempo en que el servidor estuvo detenido no cuenta.
- Si quedan menos de 5 GB libres en el disco de las grabaciones, llega una sola vez la notificación «Quedan menos de 5 GB libres para las grabaciones de «Escriba Virtual»».

### Terminar o borrar una reunión interrumpida

Una reunión interrumpida que nadie retoma escribe su acta a los 7 días, pero se puede atender antes, sin escuchar ni leer nada de lo grabado:

1. En **Reuniones interrumpidas** de «Estado», ver la reunión; si lleva más de un día interrumpida, está marcada.
2. Presionar **Terminar y escribir el acta**: se escribe el acta con lo que alcanzó a grabarse y se guarda en la carpeta de actas de su Secretario.
3. O **Borrar grabación**: se borran para siempre la grabación y la transcripción, y no se escribe el acta. No se puede deshacer.

Ambos piden confirmación. El Secretario de actas recibe la notificación «Tu reunión quedó interrumpida:» la mañana siguiente al corte, y su lista también muestra la reunión con su fecha límite.

### Vigilar el espacio de las grabaciones

Las grabaciones y sus transcripciones se guardan como archivos en la carpeta personal de la cuenta de grabaciones que «IA» crea, sin inicio de sesión, y el respaldo nocturno de la suite salta esa carpeta. Partes de la transcripción pasan, en cambio, por la base de datos, que el respaldo nocturno sí copia: el texto de cada pieza, mientras espera en su tarea a que se guarde, y las partes de la transcripción que se le envían al modelo y las notas que este saca de ellas, mientras se escribe el acta. Si el trabajo de un acta falla tras su último intento, queda en «Fallas» y conserva esas notas en la base de datos hasta que, con **Reintentar**, el acta se escribe.

- «Grabaciones» de «Estado» muestra «Usado por las grabaciones» y «Libre» de ese disco.
- Con menos de 1 GB libres, comenzar una reunión se rechaza con «No hay espacio para grabar: quedan menos de 1 GB libres en el disco de las grabaciones. Pide a quien administra «IA» que libere espacio.»
- Para liberar espacio, borrar las grabaciones de reuniones interrumpidas viejas, o esperar: las reuniones cuyo acta lleva un día lista se finalizan solas una vez al día, en la ventana de mantenimiento, borrando su grabación y su transcripción.

### La comprobación de «Escriba Virtual»

En **Vista general** de **Configuraciones de administración**, la comprobación ««Escriba Virtual» de «IA»» dice qué pasa:

- «Un proveedor responde core:audio2text: «Escriba Virtual» puede grabar reuniones.»
- Si la sección está encendida y ningún proveedor responde `core:audio2text`, una advertencia lo dice y señala el conector.
- Si la sección está apagada, lo dice como información, sin más.

En un servidor con menos de 14 GiB de memoria, donde el paso «IA» no instaló el modelo de voz, la advertencia es lo esperado mientras «IA» sigue funcionando con lo demás.

## Verificación

- En **Escriba Virtual**, cada cambio se guarda solo y muestra «Guardado».
- En «Estado», **Modelo de voz** dice «Responde», con la hora de la última respuesta.
- «Grabaciones» muestra «Usado por las grabaciones» y «Libre», y la nota de las copias de seguridad.
- Una persona de un grupo elegido ve **Escriba Virtual** en la navegación de «IA»; fuera de los grupos, no la ve.

## Problemas frecuentes

| Lo que se ve | Qué significa | Qué hacer |
|---|---|---|
| «Ningún proveedor responde core:audio2text, así que «Escriba Virtual» no puede transcribir reuniones. Revisa la dirección de voz del conector.» | La plataforma no tiene un proveedor de voz que responda | Revisar la dirección de voz del conector en la sección **Inteligencia artificial** de **Configuraciones de administración**; en la suite, comprobar que el paso «IA» instaló el modelo de voz |
| «El modelo de voz no responde desde …» | El modelo de voz está caído o lento | Revisar el contenedor del modelo de voz; las piezas que fallen mientras tanto quedan sin texto, y su Secretario de actas las escucha en la transcripción |
| La notificación «Quedan menos de 5 GB libres para las grabaciones de «Escriba Virtual»» | El disco de las grabaciones se está llenando | Liberar espacio: borrar grabaciones de reuniones interrumpidas viejas o dejar que las finalizadas se borren solas |
| «Escriba Virtual» no aparece en «IA» para nadie | La sección está apagada, la persona no está en sus grupos, o no hay proveedor de voz | Revisar el interruptor y los grupos, y la comprobación de **Vista general** |
| Una reunión interrumpida «Lleva más de un día interrumpida» | Su Secretario no la ha retomado | Recordárselo, o terminarla o borrarla desde «Estado» |
| El servidor tiene menos de 14 GiB de memoria | El paso «IA» no instala el modelo de voz, y «Escriba Virtual» queda sin transcripción | Instalar más memoria para que la suite lo instale, o mantener la sección apagada |
