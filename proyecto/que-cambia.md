---
tipo: referencia
audiencia: proyecto
apps: [gestion-aio, IntraVox, eurooffice, side_menu, files-fulltextsearch, files-upload-guard, ia]
resumen: "Lo que la suite cambia respecto de Nextcloud, por tema: entrar, inicio y menú, documentos, archivos, antivirus, búsqueda, aplicaciones, servidor y aspecto."
---
# Qué cambia en APS Conecta

## Resumen

Si ya usaste {vendor}`Nextcloud`, o sigues una guía o un video sobre él, aquí está lo que en la suite es distinto. Lo que no aparece funciona igual.

Lo que puede ver y editar cada cargo está en {doc}`/administracion/permisos`.

## Tabla

(que-cambia-entrar)=
### Entrar a tu cuenta

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| La página de entrada ofrece «Recordarme». | No lo ofrece. La sesión termina al cerrar el navegador, porque los computadores se comparten. |
| «¿Contraseña olvidada?» envía un correo. | Abre una página que explica cómo pedir una contraseña temporal en persona. La instalación no configura el correo. |
| Quien administra da las contraseñas nuevas. | También Director/a y Subdirector/a, a todo el personal, y la jefatura de cada sector o unidad, a su equipo. |
| Quien administra crea las cuentas una por una. | La instalación crea una por cada cargo de dirección y jefatura, y las de la planilla del personal. |
| Los códigos de una aplicación en el teléfono, como segundo paso al entrar, vienen apagados. | Vienen disponibles, y cada persona decide si los usa. |

(que-cambia-inicio)=
### Inicio y menú

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Al entrar se abre el Dashboard. | Se abre «Inicio», la intranet del centro. El Dashboard no está. |
| Las aplicaciones están en la barra superior. | Están en un menú morado, a la izquierda, que se abre con el primer botón de la barra. |
| El menú de tu cuenta tiene «Ayuda y privacidad». | No lo tiene. La ayuda es este sitio. |
| Aparecen una presentación al entrar por primera vez, anuncios, encuestas e invitaciones a crear una cuenta gratis. | No aparecen. |

(que-cambia-documentos)=
### Documentos

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Quien administra elige e instala el editor, por ejemplo Collabora. | El editor es Euro-Office y ya viene instalado. |
| El documento abierto en Euro-Office tapa la barra superior. | La barra superior sigue a la vista, salvo en el teléfono. |
| Euro-Office no edita archivos `.odt`, `.ods` ni `.odp` hasta que se activan. | Los edita, aunque pueden perder parte de su formato al guardarse. |

(que-cambia-archivos)=
### Archivos y carpetas compartidas

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Una cuenta nueva trae archivos de ejemplo. | Empieza vacía y ya ve las carpetas del centro. |
| Alguien tiene que crear y compartir cada carpeta. | La instalación crea las de los sectores, programas y unidades. {ref}`Tu cargo <permisos-carpetas>` decide cuáles ves y editas. |
| Quien administra crea los grupos. | Ya existen uno por cargo, uno por sector y unidad, y «Todo el personal». Sirven para compartir con todos a la vez. |
| Los PDF y los archivos de Word, Excel y PowerPoint no muestran miniatura. | La muestran. |
| Si se rechaza la carga que reemplaza un archivo, el anterior se puede perder. | El anterior queda como estaba. |

(que-cambia-antivirus)=
### Antivirus

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Es opcional y se instala aparte. | Revisa cada archivo que subes y rechaza el infectado. |
| La revisión periódica solo anota los archivos infectados. | Los elimina. |

(que-cambia-busqueda)=
### Búsqueda

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Encuentra los archivos por su nombre. | También por las palabras que contienen. Un archivo nuevo aparece unos minutos después de subirlo. |

(que-cambia-aplicaciones)=
### Aplicaciones

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Quien administra elige e instala cada aplicación. | Varias ya vienen, como Calendario, Contactos, Epidemiología y Territorio. Farmacia, Estadística, Tótem, Recursos Humanos e «IA» se eligen al instalar. |
| Son comunes Correo, Deck, Notas, Tareas, Cuadernos y el Asistente. | No se instalan. {doc}`«IA» </usuario/ia>` revisa documentos en el servidor del centro, pero no es un chat. |
| Las aplicaciones externas (ExApps) se pueden sumar. | No están disponibles. |
| Talk se instala aparte, y grabar llamadas exige otro servidor. | Talk ya viene con lo que necesitan las llamadas. Se pueden grabar si el servidor tiene al menos 4 núcleos y 8 GB de memoria. |
| Solo quien administra configura las aplicaciones. | Algunos cargos también configuran {ref}`Estadística <permisos-estadistica>` e {ref}`«IA» <permisos-ia>`. |

(que-cambia-servidor)=
### Servidor, actualizaciones y copias

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Se instala a mano y se configura en `config.php`. | Un asistente en español pide los datos del centro y el disco de los archivos, y entrega las primeras contraseñas en un archivo que solo lee `root`. |
| El centro consigue su dominio y su certificado. | La suite trae los dos. Su dirección termina en `gestion.apsconecta.cl` y no hace falta abrir puertos en el router. |
| Quien administra actualiza desde «Vista general» o con comandos. | La suite se actualiza sola de noche, si la copia de esa noche resultó bien. «Vista general» no ofrece actualizar. |
| Quien administra programa las copias. | Hay una cada noche, a las 2 o las 3 de la mañana en Chile continental. La suite se detiene mientras dura. |
| Si está detenido, el navegador muestra un error. | Una página dice si está en mantenimiento y a qué hora vuelve. |
| Quien administra decide cómo y cuándo corren las tareas en segundo plano. | Ya está fijado. Las más pesadas corren de noche, antes de la copia. |
| El registro de auditoría es opcional. | Está encendido y guarda las acciones de administración. |

(que-cambia-aspecto)=
### Idioma y aspecto

| En {vendor}`Nextcloud` | En la suite |
|---|---|
| Cada persona elige su idioma. | Siempre está en español. Las fechas y los números parten con el formato de Chile, y cada persona puede cambiarlo en «Información personal». Un teléfono chileno se puede escribir sin el código de país. |
| La hora del servidor es la UTC. | Es la del centro. |
| Cada persona elige su tema, su fondo y su color. | El tema es claro y morado para todos. |
| Las pantallas dicen {vendor}`Nextcloud`, {vendor}`Nextcloud Talk` y {vendor}`Nextcloud Office`. | Dicen «APS Conecta Gestión», «Talk» y «Office». El nombre de tu centro va junto al logotipo; en el teléfono queda solo el logotipo. |

## Notas

- La versión 1.4.0 de la suite todavía trae Deck, Notas y Tareas, y no tiene un grupo por sector y unidad. En ella, cada jefatura da contraseñas temporales a todo el personal, salvo a la dirección, y solo quien administra configura Estadística e «IA».
- La versión 1.4.0 se actualiza cuando quien la administra ejecuta otra vez el comando de instalación, y no muestra la página de mantenimiento.
- La búsqueda no encuentra las palabras que contienen los documentos de las carpetas compartidas del centro, solo su nombre. Es una [falla conocida](https://github.com/APS-Conecta/gestion-aio/issues/282).
