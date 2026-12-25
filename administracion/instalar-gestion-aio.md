---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Instalar la suite en un servidor limpio: el comando único, las seis pantallas del asistente, el personal, los discos, las contraseñas y las copias."
---
# Instalar APS Conecta Gestión (un comando)

## Objetivo

Instalar APS Conecta Gestión (un comando) para un establecimiento (un CESFAM, CECOSF o SAPU) en un servidor limpio.

Un solo comando prepara el servidor e imprime un enlace. El enlace abre el asistente de instalación, que recorre seis pantallas: «Centro», «Dirección», «Equipos», «Almacenamiento», «Revisar» y «Listo». El asistente no pide contraseñas y la instalación no abre puertos en el router.

Al terminar, el personal abre la suite en `https://<centro>.gestion.apsconecta.cl`, sin advertencia de certificado, y el archivo de contraseñas reúne la primera contraseña de cada cuenta.

## Requisitos

- Un servidor con:
  - procesador x86_64;
  - al menos 2 núcleos de CPU y 6 GiB de memoria;
  - al menos 21 GB libres en `/var/lib/docker` (o en `/var/lib`, si esa carpeta no existe), en el disco del sistema, para la suite. Si ese disco guarda además los archivos del personal y la copia de seguridad de cada noche, necesita unos 28 GB libres antes del comando, 27 GB al llegar a [«Almacenamiento»](#instalar-gestion-aio-almacenamiento);
  - Ubuntu, Debian o un sistema basado en ellos (Linux Mint, LMDE…), si Docker no está instalado: el comando instala Docker Engine solo en esos sistemas; con Docker ya instalado, sirve cualquier Linux;
  - acceso a internet;
  - los puertos 80, 443 (TCP y UDP), 8080, 8081 y 8443 libres.
- Acceso de administrador (`sudo`) en el servidor.
- Un computador o teléfono conectado a la red del establecimiento, para abrir el asistente.
- Los datos del personal: usuario, nombre, apellidos, correo, cargo y sector o unidad de cada persona.

Con al menos 4 núcleos y 8 GiB de memoria, la suite instala además el grabador de llamadas de Talk.

[«IA»](#instalar-gestion-aio-ia-local), opcional, necesita al menos 12 GiB de memoria, un procesador x86_64 con AVX2 y espacio en disco para su modelo, de 4,6 a 7,7 GB según cuál se elija, y para la imagen de Ollama.

(instalar-gestion-aio-tarjeta-grafica)=
### La tarjeta gráfica (opcional)

«IA» no necesita una tarjeta gráfica: sin ella funciona en el procesador y responde más lento. Si el servidor tiene una tarjeta dedicada, NVIDIA o de otra marca, Ollama la busca por sí mismo, con la misma imagen en todos los establecimientos. Los gráficos integrados en el procesador no cuentan como tarjeta.

APS Conecta no ha probado «IA» con ninguna tarjeta, de ninguna marca.

El paso «Revisar» del asistente dice qué encontró en el servidor:

| Tarjeta | Lo que dice «Revisar» | Qué instalar |
|---|---|---|
| NVIDIA lista | «El servidor tiene una GPU NVIDIA con su NVIDIA Container Toolkit: «IA» intentará usarla y, si no puede, usará el procesador.» | Nada, si su controlador es la versión 550 o posterior: «Revisar» no comprueba la versión. |
| NVIDIA sin su controlador o sin el NVIDIA Container Toolkit | «El servidor tiene una GPU NVIDIA, pero le falta su controlador o el NVIDIA Container Toolkit: sin eso, «IA» puede quedar en el procesador y responder más lento.» | Lo que falte de los dos. |
| AMD | «El servidor tiene una GPU AMD (sin probar): «IA» intentará usarla y, si no puede, usará el procesador.» | Nada: su controlador viene con Linux. |
| Intel | «El servidor tiene una GPU Intel (sin probar): «IA» intentará usarla y, si no puede, usará el procesador.» | Nada: su controlador viene con Linux. |
| Ninguna | «El servidor no tiene ninguna GPU que «IA» pueda usar: usará el procesador y responderá más lento.» | Nada. |

Una tarjeta NVIDIA necesita dos cosas en el servidor, instaladas antes de presionar «Instalar»:

- **Su controlador**, [versión 550 o posterior](https://github.com/ollama/ollama/blob/v0.40.16/docs/gpu.mdx) para la versión de Ollama que fija la suite; las tarjetas más antiguas, de capacidad de cómputo 5.0 a 6.2, necesitan la 570 o posterior. El controlador propio de Debian 12 es [la versión 535](https://wiki.debian.org/NvidiaGraphicsDrivers), anterior a la que se necesita.
- **El NVIDIA Container Toolkit**, instalado y configurado para Docker según [la guía de NVIDIA](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html).

Con una tarjeta NVIDIA lista o una AMD, «Revisar» ofrece también los modelos más grandes que caben en la memoria de la tarjeta y deja marcado el mayor. Sin tarjeta, o si no puede leer esa memoria, como ocurre con las Intel, deja marcado el más pequeño, Gemma 4 E2B.

Al terminar la instalación, el «Registro de la instalación» que muestra «Listo» dice dónde corre el modelo:

- «IA»: el modelo corre en la tarjeta gráfica.
- «IA»: el modelo corre en parte en la tarjeta gráfica y en parte en el procesador.
- «IA»: el modelo corre en el procesador.
- «IA»: no se pudo comprobar si el modelo corre en la tarjeta gráfica o en el procesador.

Si el modelo marcado necesita la tarjeta y Ollama no logra usarla, «IA» queda con uno que el procesador puede correr, y el registro lo dice.

La versión 1.4.0 de la suite muestra otras frases cuando hay una tarjeta, no ajusta el modelo a su memoria y no dice en el registro dónde corre.

## Pasos

### 1. Ejecutar el comando

1. En el servidor, ejecutar:

   ```console
   curl -fsSL https://github.com/APS-Conecta/gestion-aio/releases/latest/download/install.sh | sudo bash
   ```

   El comando descarga la última versión publicada de la suite. Revisa el servidor sin modificar nada, verifica la suma del paquete antes de desempacarlo, instala Docker Engine si falta, inicia el contenedor maestro (AIO, que crea y administra los contenedores de la suite) y el asistente, e imprime el enlace.

2. Si el servidor no cumple los requisitos, el comando se detiene con «Este servidor no cumple los requisitos de APS Conecta Gestión. No se modificó nada.» y una línea por cada requisito que falta:

   | Línea | Significado |
   |---|---|
   | «la arquitectura del procesador es …; se requiere x86_64» | El procesador no es x86_64 (por ejemplo, ARM). La suite no se instala en ese servidor. |
   | «tiene … GiB de memoria; se requieren al menos 6 GiB» | Falta memoria. |
   | «tiene … núcleo(s) de CPU; se requieren al menos 2» | Faltan núcleos de CPU. |
   | «tiene … GB libres en …; se requieren al menos 21 GB» | Falta espacio en la carpeta indicada. |
   | «Docker no está instalado y el instalador solo lo instala en Ubuntu, Debian o un sistema basado en ellos (…)» | El servidor no tiene Docker y su sistema no se basa en Ubuntu ni en Debian. Instalar Docker Engine y volver a ejecutar el comando. |
   | «Docker conserva el volumen nextcloud_aio_mastercontainer de una instalación anterior de Nextcloud All-in-One, que el instalador no toca; elimínalo, o usa otro servidor, antes de volver a ejecutar el instalador» | El servidor conserva la configuración de otra instalación de Nextcloud All-in-One. Eliminar ese volumen, o usar otro servidor, y volver a ejecutar el comando. |

Si el comando ya se ejecutó en ese servidor, lo que hace depende de la versión que el servidor tiene instalada:

- **La misma versión:** no reinstala nada. Antes de «Listo», imprime un enlace nuevo al mismo asistente, que conserva lo avanzado. Después de «Listo», imprime la dirección de la suite y la ruta del archivo de contraseñas.
- **Una versión anterior:** detiene la suite y la actualiza a la versión del comando. El asistente se reabre con el progreso hasta «Listo», y se conservan las cuentas como quedaron en «Cuentas», con los administradores de grupo y los permisos de carpetas que se agregaron después de «Listo». Si «Equipos» rechaza la planilla del personal que guardó la versión anterior, descargar la planilla nueva, completarla con el mismo personal, subirla y presionar «Reintentar» en «Revisar». Si la versión anterior no tenía grupos de equipo, la actualización los crea solo con su jefatura: después de «Listo», agregar a cada persona, en «Cuentas», al grupo de su sector o unidad; hasta entonces, su jefatura no puede restablecerle la contraseña.
- **Una versión más nueva que la del comando:** el comando se detiene sin cambiar nada.

### 2. Abrir el asistente

El comando termina con el enlace, su código QR y la huella del certificado del asistente:

```text
Abra este enlace en un computador o teléfono conectado a la red del establecimiento:

    https://<dirección del servidor>:8081/#…

El navegador advertirá que la conexión no es privada: el Provisionador usa un certificado propio
y temporal. Continúe solo si la huella SHA-256 del certificado es:

    AA:BB:…
```

El enlace sirve una sola vez: para obtener uno nuevo, vuelve a ejecutar el comando de instalación.

1. Abrir el enlace, o leer el código QR, en un computador o teléfono conectado a la red del establecimiento.
2. Comparar la huella del certificado que muestra el navegador con la que imprimió el comando. Continuar solo si coinciden. El asistente muestra la misma huella bajo sus pantallas, en «Huella SHA-256 del certificado».

El navegador que abre el enlace conserva su sesión hasta «Listo». El asistente guarda su avance en el servidor: si se cierra el navegador o se reinicia el servidor, vuelve a ejecutar el comando y abre el enlace nuevo para seguir donde quedó. Lo mismo vale si el asistente muestra «Este enlace ya se usó o fue reemplazado».

### 3. Centro

:::{figure} ../capturas/asistente-centro.png
:alt: Paso «Centro» (1 de 6) del asistente: filtros de región, comuna, tipo y nombre, la lista de establecimientos del registro DEIS, el mapa y el botón «Confirmar centro».

«Centro» al abrirse, antes de elegir el establecimiento.
:::

1. Buscar el establecimiento en el registro DEIS con «Región», «Comuna», «Tipo» y «Nombre».
2. Elegir el establecimiento en la lista. El mapa muestra su punto oficial.
3. Si el marcador no está sobre el establecimiento, hacer clic en el lugar correcto o arrastrarlo. «Volver al punto oficial» lo devuelve a su lugar.
4. Comprobar el establecimiento y presionar «Confirmar centro»: el asistente obtiene su nombre y el centro ya no puede cambiarse.

La zona horaria se deduce de la ubicación: `Pacific/Easter` en Isla de Pascua, `America/Punta_Arenas` en la región de Magallanes y `America/Santiago` en el resto del país. Si el mapa de fondo no carga, el punto oficial puede confirmarse de todos modos.

### 4. Dirección

«Dirección» obtiene por sí sola, del servicio de nombres de APS Conecta, el nombre de la suite: `<centro>.gestion.apsconecta.cl`. No pide ningún dato.

:::{figure} ../capturas/asistente-direccion.png
:alt: Paso «Dirección» (2 de 6) del asistente: el nombre de la suite, el mensaje «Dirección asignada: https://…» y el botón «Continuar».

«Dirección» con el nombre que obtuvo para la suite; en esta instalación de prueba, bajo `ci.gestion.apsconecta.cl`.
:::

- El nombre se forma con el nombre corto del establecimiento, en minúsculas, sin tildes, con «ñ» como «n» y con guiones. Si dos establecimientos comparten el nombre corto, se agrega la comuna.
- Cada código DEIS tiene un solo nombre, que no se edita.
- El nombre apunta a la dirección del servidor dentro de la red del establecimiento. El servidor publica esa dirección cada 10 minutos, así que el nombre sigue al servidor si su dirección cambia.

1. Esperar el mensaje «Dirección asignada: https://…».
2. Presionar «Continuar».

Si el servicio de nombres no responde o limita las solicitudes, el asistente lo explica y ofrece «Reintentar».

(instalar-gestion-aio-liberar)=
#### Pedir que se libere el nombre

Si el nombre ya pertenece a otra instalación, por ejemplo una instalación anterior del mismo establecimiento, el asistente muestra «La dirección … ya está en uso por otra instalación. …».

1. Pedir a APS Conecta que libere el nombre. Indicar el establecimiento y la dirección del mensaje.
2. Cuando APS Conecta confirme que lo liberó, presionar «Reintentar».

Al liberar el nombre, la instalación anterior lo pierde.

(instalar-gestion-aio-router)=
#### Si un computador no abre la dirección

Cuando la suite ya responde, «Listo» comprueba si el computador abre la dirección. Algunas redes descartan las respuestas de DNS que apuntan a direcciones internas, y entonces «Listo» muestra:

> «Este equipo no logra abrir https://…, aunque la suite ya responde en el servidor: el DNS de esta red descarta las respuestas que apuntan a direcciones internas. …»

1. En el router de la red, agregar `gestion.apsconecta.cl` como excepción a la protección contra «DNS rebinding».
2. Volver a conectar el computador a la red.
3. Esperar: la página repite la comprobación cada 15 segundos.

Si el mensaje sigue después de la excepción en el router, comprueba que el computador llega al servidor por el puerto 443. Un cortafuegos, una VLAN distinta o un proxy entre el computador y el servidor pueden impedirlo.

### 5. Equipos

1. Escribir los sectores en «Sectores», los programas en «Programas» y las unidades en «Unidades», uno por línea. «Unidades» parte con SOME, Farmacia, Dental, OIRS y Estadística-REM: quitar las que el establecimiento no tenga y agregar las que falten, por ejemplo «Vacunatorio». Cada sector, programa y unidad es un equipo, con su carpeta compartida; el asistente los muestra mientras escribe. Por ejemplo, «Norte» es el equipo «Sector Norte», con la carpeta `Sectores/Sector Norte`, y «Cardiovascular» es «Programa Cardiovascular», con la carpeta `Programas/Cardiovascular`; «Vacunatorio» es la unidad «Vacunatorio», con la carpeta `Unidades/Vacunatorio`. Una unidad no puede repetir el nombre de otra unidad, de un sector, de «Dirección», «Subdirección» o «Recursos Humanos» (se comparan sin distinguir mayúsculas ni tildes), y tiene hasta 40 caracteres; «Dirección» y «Subdirección» son unidades fijas y privadas que no se escriben aquí.
2. Con los sectores y las unidades ya escritos, presionar «Descargar la planilla» y completar su hoja «Personal» como indica su hoja «Instrucciones», una persona por fila.
3. Subir la planilla, como libro de Excel o como CSV, en «Subir la planilla completa». El asistente lista a las personas que creará, cada una con su cargo. Si la planilla tiene errores, muestra cada uno con su número de línea y no carga a nadie: corregirla y subirla de nuevo.
4. Revisar la lista. Para quitar a alguien que dejó el establecimiento, usar «Retirar».
5. Presionar «Continuar».

:::{figure} ../capturas/asistente-equipos.png
:alt: Paso «Equipos» (3 de 6) del asistente: dos sectores y un programa con sus carpetas, «Descargar la planilla», «Subir la planilla completa» y la lista del personal de la planilla subida.

«Equipos» con los sectores, los programas y el personal de la planilla.
:::

Cada sector, cada unidad y cada programa tiene además su cuenta de jefatura: `jefe.<sector>`, `jefe.<unidad>` (Cargo «Jefe/a de Unidad»; para SOME y Farmacia, `jefe.some` y `jefe.farmacia`) y `jefe.<programa>`, o `jefe.programa-<programa>` cuando un sector o una unidad ya tiene ese nombre de usuario. Cada sector y cada unidad tiene también su grupo de equipo, con el mismo nombre («Sector Norte», «Farmacia»): reúne a sus personas y a su jefatura, que lo administra. Un programa no tiene grupo. Los sectores, los programas y las unidades quedan fijos al presionar «Instalar».

(instalar-gestion-aio-planilla)=
#### La planilla del personal

«Descargar la planilla» entrega el libro de Excel `planilla-personal.xlsx`, hecho para el establecimiento. Trae los sectores y las unidades escritos en «Equipos» al descargarla: si cambian, descargarla de nuevo. Se completa con Excel, LibreOffice Calc o Google Sheets.

- La hoja «Instrucciones» explica cada columna con un ejemplo: si es obligatoria, qué acepta y cómo guardar y subir el archivo.
- La hoja «Personal» recibe una persona por fila desde la fila 2; la primera, que nombra las columnas, no se cambia. Al seleccionar una celda, la hoja muestra qué acepta su columna.

| Columna | Obligatoria | Contenido |
|---|---|---|
| «Usuario» | Sí | Hasta 64 caracteres entre letras minúsculas sin tildes, números, puntos y guiones; comienza con una letra o un número. No se repite. |
| «Nombre» y «Apellidos» | Sí | Juntos suman a lo más 64 caracteres. |
| «Correo» | No | Queda guardado en la cuenta de la persona. |
| «Cargo» | No | Uno de la lista de la celda. Si el de la persona no está, la celda queda vacía y la persona tiene igual su cuenta, en «Todo el personal». |
| «Sector o unidad» | No | Uno de la lista de la celda: donde trabaja la persona, por ejemplo «Sector Norte» o «Farmacia». Vacía si no trabaja en ningún sector ni unidad. Los programas no están en la lista. |
| «Primer administrador» | En una persona | «sí» para una sola persona, la que administrará la suite; «no» o vacío para las demás. |

«Cargo», «Sector o unidad» y «Primer administrador» son listas desplegables que rechazan un valor que no está en ellas. La lista de «Cargo» trae los cargos del establecimiento en el orden de sus categorías, Jefaturas, Clínicos, Técnicos y Administrativos, y el cargo de la dirección lleva el tipo del establecimiento, por ejemplo «Director/a de CESFAM»:

| Categoría | Cargos |
|---|---|
| Jefaturas | Director/a de CESFAM (con el tipo del establecimiento), Subdirector/a Médico o Jefe Técnico, Jefe/a de Sector (Gestión MAIS), Jefe/a de SOME, Jefe/a de Farmacia (Director/a Técnico/a), Jefe/a de Unidad, Jefe/a de Programa, Médico/a Gestor/a, Jefe/a de Apoyo Clínico, Jefe/a de Servicios Generales |
| Clínicos | Médico General / de Familia, Cirujano Dentista, Químico/a Farmacéutico/a, Enfermera/o, Matrona/Matrón, Kinesiólogo/a, Psicólogo/a, Trabajador/a Social, Nutricionista, Terapeuta Ocupacional, Fonoaudiólogo/a, Tecnólogo/a Médico/a, Educador/a de Párvulos, Profesor/a de Educación Física, Gestor/a Comunitario/a, Médico/a Oftalmólogo/a |
| Técnicos | TENS – Procedimientos / Vacunatorio, TENS – Farmacia / PNAC, TONS (Técnico en Odontología), Podólogo/a, Técnico/a en Rehabilitación, Facilitador/a Intercultural, Técnico/a de Salud |
| Administrativos | Administrativo SOME, Encargado/a OIRS, Encargado/a de Estadística (REM), Conductor (Ambulancia / Traslado), Auxiliar de Servicio, Informático/a (Soporte TI), Recursos Humanos, Abastecimiento y Finanzas, Secretario/a de Dirección, Guardia de Seguridad |

Cada persona entra al grupo «Todo el personal», al de su cargo, al de la categoría de su cargo y al de su sector o unidad, así que se le puede compartir un archivo por su cargo («Enfermera/o»), por su categoría («Clínicos») o por su equipo («Sector Norte»). La persona marcada en «Primer administrador» entra además al grupo de administración de la suite. Los usuarios `admin`, `director`, `subdirector`, `jefe.farmacia`, `jefe.some` y los de las jefaturas de sector, de unidad y de programa están reservados para el administrador de la suite y las cuentas de cargo: la planilla los rechaza.

La planilla se sube en uno de dos formatos:

- **Libro de Excel (.xlsx)**, tal como lo guardan Excel y LibreOffice Calc; en Google Sheets, con «Archivo > Descargar > Microsoft Excel (.xlsx)». El asistente lee la hoja «Personal».
- **CSV delimitado por «;»**, con la hoja «Personal» guardada en UTF-8 o como la guarda Excel en CSV simple (Windows-1252). Su primera línea nombra las mismas columnas: `Usuario;Nombre;Apellidos;Correo;Cargo;Sector o unidad;Primer administrador`.

Los dos formatos cargan las mismas personas y dan los mismos errores. Los encabezados, los cargos, los sectores, las unidades y «sí» se reconocen sin importar tildes ni mayúsculas: en un CSV, «enfermera/o» es «Enfermera/o». Un cargo que no está en la lista, o un sector o una unidad que «Equipos» no declara, es un error que nombra su línea y su valor.

#### Las carpetas del establecimiento

Todo lo compartido es de todo el personal, cualquiera sea su sector o unidad. Cada persona lee, escribe, elimina y comparte en la carpeta de cada sector y de cada programa, en las de las unidades que declaró «Equipos», en `Protocolos y normativa` y en `Intranet`, que guarda las páginas de bienvenida: todo el personal las edita.

Las carpetas `Unidades/Dirección` y `Unidades/Subdirección` son solo del equipo directivo. Las ven y las usan las personas con cargo Director/a, Subdirector/a Médico o Jefe Técnico o Secretario/a de Dirección, y las cuentas de cargo `director` y `subdirector`. El resto del personal no las ve.

Si el establecimiento elige «Recursos Humanos» en «Revisar», la instalación crea además la carpeta `Unidades/Recursos Humanos` y se la da solo a las personas con cargo Recursos Humanos, Director/a, Subdirector/a Médico o Jefe Técnico o Secretario/a de Dirección, y a las cuentas de cargo `director` y `subdirector`. Desde entonces, la aplicación da la carpeta al grupo de cargo `role-recursos-humanos`, con todos los permisos, y a los grupos con vista general, solo para leer; se la quita a un grupo que un administrador saca de los grupos con vista general y deja como están las demás concesiones, entre ellas las de la dirección que esta instalación da ({doc}`/administracion/recursos-humanos`).

Si el establecimiento elige «Estadística» en «Revisar», la instalación crea además la carpeta `REM`, la de sus planillas REM: todo el personal la lee, y quien tiene el cargo Jefe/a de SOME escribe y elimina en ella, sin compartirla. Los permisos se dan al crear la carpeta; una actualización no los cambia.

#### Retirar a una persona

1. Marcar en la lista a las personas que dejaron el establecimiento.
2. Presionar «Retirar». El asistente pregunta «¿Retirar a …? …»: la cuenta se desactiva y sale de todos los grupos que asigna la instalación, y sus archivos y lo que compartió se conservan.
3. Presionar «Confirmar el retiro».

La persona marcada como primer administrador no se retira: marca a otra con «sí» en «Primer administrador» y sube la planilla de nuevo. Una persona retirada sigue retirada aunque se suba otra planilla.

#### Corregir el personal durante la instalación

Hasta «Listo», «Equipos» acepta una planilla corregida y «Retirar». Los cambios se aplican al presionar «Reintentar» en «Revisar».

Una planilla corregida actualiza el nombre, el correo, el cargo y el sector o la unidad de cada persona. Con un cargo distinto, la persona sale de los grupos de su cargo y su categoría anteriores y entra a los nuevos; con otro sector o unidad, cambia de grupo de equipo. Si la planilla deja fuera a una persona cuya cuenta la instalación ya creó, esa persona se retira: la lista la muestra como «Retirado/a: ya no está en la planilla». Una persona que aún no tenía cuenta simplemente no se crea. Las cuentas creadas fuera del asistente nunca se retiran.

(instalar-gestion-aio-almacenamiento)=
### 6. Almacenamiento

«Almacenamiento» lista los discos del servidor y lo que puede guardar cada uno: los archivos del personal y la copia de seguridad de cada noche. La instalación deja montado cada disco elegido en cada arranque del servidor, y no formatea ni borra ningún disco.

1. En «Archivos del personal», revisar el disco marcado «Se usará»: el asistente marca el disco con más espacio libre que puede guardarlos, o el disco del sistema en un servidor restaurado ([Restaurar una copia de seguridad](#instalar-gestion-aio-restaurar)). Para usar otro, elegir uno marcado «Disponible». El disco de los archivos no cambia una vez presionado «Instalar».
2. En «Copias de seguridad», elegir dónde se guarda la copia de seguridad de cada noche:
   - «Carpeta de copias de este servidor, /var/backups/aps-conecta», en el disco del sistema;
   - otro disco del servidor, también un disco USB: la copia queda en su carpeta `aps-conecta/copias`;
   - «Otro computador (SSH)»: un computador del establecimiento o un servicio de copias con Borg, como indica [Copias en otro computador](#instalar-gestion-aio-ssh).
3. Presionar «Continuar». El botón se activa cuando los archivos del personal tienen disco y la copia de seguridad tiene destino.

:::{figure} ../capturas/asistente-almacenamiento.png
:alt: Paso «Almacenamiento» (4 de 6) del asistente: en «Archivos del personal», el disco del sistema y un segundo disco marcado «Se usará»; en «Copias de seguridad», la carpeta de copias del servidor marcada «Se usará», el segundo disco y «Otro computador (SSH)»; y el botón «Continuar».

«Almacenamiento» con los archivos del personal en un segundo disco y la copia de seguridad de cada noche en la carpeta de copias del servidor.
:::

Si ningún otro disco puede guardar la copia de seguridad y el disco del sistema tiene espacio para ella, el asistente ya marca la carpeta de copias del servidor. Con los archivos del personal en el disco del sistema, AIO los guarda en su propio volumen; en otro disco, en su carpeta `aps-conecta/archivos`.

La instalación monta cada disco elegido en `/mnt/aps-conecta/<UUID>`, con el punto de montaje vacío e inmutable que explica [Montar un disco nuevo a mano](#instalar-gestion-aio-montar-disco). Un disco que el servidor ya monta en cada arranque en otro lugar, por ejemplo `/srv`, conserva ese punto de montaje, y esa protección no lo cubre: mientras ese disco falta, Docker puede crear carpetas en su punto de montaje vacío.

Cada disco muestra su tamaño y su espacio libre. Un disco distinto del disco del sistema necesita el formato ext4, xfs o btrfs. El que no puede guardar una parte aparece como «No disponible», con su motivo:

| Motivo | Significado |
|---|---|
| «sin formato» | El disco no tiene un sistema de archivos. |
| «formato de Windows» | El disco tiene formato NTFS, exFAT o FAT. |
| «formato …, no compatible» | El disco tiene otro formato. |
| «no se pudo leer su espacio libre» | El asistente no pudo leer el espacio libre del disco. |
| «disco USB: solo para copias» | Un disco USB guarda solo la copia de seguridad, para que un cable desconectado no detenga la suite. |
| «sin espacio suficiente» | Falta espacio libre para esa parte. |
| «los archivos restaurados están en el volumen propio de AIO» | En un servidor restaurado desde una copia de seguridad ([Restaurar una copia de seguridad](#instalar-gestion-aio-restaurar)), los archivos del personal quedan en el disco del sistema, donde los dejó la restauración. |

«Almacenamiento» lista solo los sistemas de archivos que puede leer: un disco cifrado que no se ha desbloqueado, y un volumen LVM o un RAID por software que no está activo, no aparecen. Desbloquearlo o activarlo y volver a abrir «Almacenamiento».

Antes de «Instalar», un disco puede guardar una parte solo con espacio libre para ella: 1 GB para los archivos que crea la instalación, 5 GB para la primera copia de seguridad, 6 GB si guarda ambas. El disco del sistema necesita además los 21 GB de la suite.

Si la copia de seguridad queda en el mismo disco que los archivos del personal, «Almacenamiento» advierte «La copia de seguridad queda en el mismo disco que los archivos del personal: si ese disco falla, se pierden ambos. Para protegerlos, conecta otro disco al servidor.». La advertencia no impide continuar.

Hasta «Listo», salvo en una actualización, el destino de la copia de seguridad puede cambiar en «Almacenamiento». Un cambio después de «Instalar» repite los pasos «Almacenamiento» y «Copias de seguridad», y luego la comparación del final de la instalación. Mientras la instalación está en curso, el asistente rechaza el cambio y pide esperar a que termine.

En una actualización, el disco de los archivos del personal es el que ya usa la suite, y «Almacenamiento» muestra «La actualización mantiene la copia de seguridad de cada noche en …, donde AIO la guarda; su destino se cambia en la página de AIO, como explica el manual.».

(instalar-gestion-aio-ssh)=
#### Copias en otro computador

El otro computador recibe la copia de seguridad por SSH, en un repositorio de Borg, con la clave de AIO. Antes de elegirlo, se prepara con Borg, un usuario para las copias y una carpeta para el repositorio. En un computador con Debian o Ubuntu, instalar Borg y el servidor SSH, y crear el usuario `copias`, sin contraseña para iniciar sesión: entra solo con la clave de AIO.

```console
sudo apt install borgbackup openssh-server
sudo useradd --create-home --shell /bin/bash --password '*' copias
sudo -u copias install -d -m 700 /home/copias/.ssh
```

La carpeta del repositorio es una que todavía no existe, o una vacía, en la que el usuario puede escribir, por ejemplo `/home/copias/aps-conecta`: la primera copia de AIO crea allí el repositorio. Una carpeta sin `/` inicial queda dentro de la carpeta personal del usuario.

Un servicio de copias con Borg ya tiene Borg y el usuario: pide solo la clave pública de AIO al crear el repositorio, y entrega el usuario, la dirección, el puerto y la carpeta del repositorio.

1. Elegir «Otro computador (SSH)» y completar «Nombre o dirección», «Puerto», «Usuario» y «Carpeta», la del repositorio en el otro computador.
2. Presionar «Probar la conexión».
3. Si la prueba falla, leer el motivo que muestra el asistente y corregirlo. Cuando el otro computador no acepta la clave de AIO, el asistente muestra la clave pública bajo la indicación de agregarla a `~/.ssh/authorized_keys` del usuario en el otro computador. En el otro computador, agregarla al usuario de las copias, reemplazando `<clave pública de AIO>` por esa línea completa:

   ```console
   echo '<clave pública de AIO>' | sudo -u copias tee -a /home/copias/.ssh/authorized_keys
   ```

4. Presionar «Probar de nuevo» y esperar «El otro computador responde: la copia de seguridad de cada noche irá allí.».

### 7. Revisar

«Revisar» resume lo que se instalará: «Centro», «Dirección», «Equipos», «Personas», «Cuentas de cargo», «Grupos de equipo», «Componentes», «Aplicaciones», «Aplicaciones opcionales», «IA», «Archivos del personal» y «Copias de seguridad». «Grupos de equipo» muestra el grupo de cada sector y de cada unidad con su número de integrantes, que incluye a su jefatura: «Sector Norte: 4 integrantes».

:::{figure} ../capturas/asistente-revisar.png
:alt: Paso «Revisar» (5 de 6) completo: centro, dirección, equipos, personas, cuentas de cargo, componentes, aplicaciones, las aplicaciones opcionales y la IA local marcadas, archivos del personal, copias de seguridad y el botón «Instalar».

«Revisar» completo, antes de presionar «Instalar».
:::

1. Revisar el resumen.
2. En «Aplicaciones opcionales», marcar las que usará el establecimiento: Farmacia, Estadística, Tótem o Recursos Humanos. La elección del primer «Instalar» queda fija.
3. En «IA», marcarla si el establecimiento la usará. Sin marcar, queda desactivada.
4. Presionar «Instalar».

Los componentes se instalan siempre: «Talk», «Euro-Office», «Imaginary» (vistas previas de imágenes), «ClamAV (antivirus)» y «Búsqueda de texto completo». Si el servidor alcanza el mínimo de grabación de Requisitos, la lista incluye además el «Grabador de Talk», sin que haya que elegirlo. Los demás componentes opcionales de AIO, HaRP entre ellos, quedan desactivados.

(instalar-gestion-aio-ia-local)=
#### «IA»

Esta opción instala en el propio servidor un modelo de lenguaje, que corre en el contenedor de Ollama, y activa la aplicación «IA». Da a las aplicaciones de la suite un proveedor de texto: con ella aparece, por ejemplo, la nota de Estadística. Ningún dato sale del servidor.

- Junto a la casilla, «Revisar» dice si el servidor tiene una tarjeta gráfica que «IA» pueda usar: ver [La tarjeta gráfica](#instalar-gestion-aio-tarjeta-grafica).
- Activada, el paso «IA» descarga el modelo marcado en «Revisar», en la versión que fija la suite; la descarga puede tardar varios minutos. Ollama atiende una solicitud a la vez y usa como máximo la memoria que el servidor tiene por sobre los 6 GiB de la suite.
- Mientras el asistente está abierto, la casilla la activa o la desactiva. Después de «Instalar», el paso «IA» vuelve a correr con la nueva elección.
- Desactivada, la suite deja de tener ese proveedor y el contenedor de Ollama se detiene. El modelo queda en el servidor: al volver a activarla, no se descarga otra vez.
- Una actualización de la suite conserva la elección y el modelo que fija la versión.

La página muestra el avance de cada paso de la instalación y de cada contenedor. Descargar e iniciar los contenedores puede tardar varios minutos. La instalación sigue en el servidor aunque se cierre la página.

:::{figure} ../capturas/asistente-progreso.png
:alt: Avance de la instalación en el paso «Revisar» (5 de 6): el estado de cada contenedor, de «En espera» a «En ejecución», y el registro de la instalación.

El avance de la instalación mientras AIO descarga e inicia los contenedores.
:::

Un paso que falla no detiene a los que no dependen de él. Sus dependientes quedan «En espera», y la página dice «Algunos pasos no se completaron; su motivo está en rojo. …».

1. Leer el motivo en rojo de cada paso y corregir lo que indique.
2. Presionar «Reintentar». Se repiten solo los pasos que no se completaron o quedaron en espera.

Con todos los pasos completados, la instalación compara la suite en marcha con lo que cada paso debía dejar. Una diferencia vuelve a poner en rojo su paso. «Listo» aparece solo cuando todo está completo y la comparación no encuentra diferencias. Si un motivo se repite, contacta a APS Conecta; el registro del asistente se lee en el servidor con `journalctl -u aps-provisionador`.

### 8. Listo

«Listo» muestra «APS Conecta Gestión quedó instalada. El personal del establecimiento la abre en esta dirección:» y la dirección. Debajo, indica dónde quedan los archivos del personal y la copia de seguridad de cada noche. Al llegar a «Listo», el asistente se cierra y su enlace deja de funcionar.

:::{figure} ../capturas/asistente-listo.png
:alt: Paso «Listo» (6 de 6): la dirección de la suite, la comprobación de que este equipo la abre, dónde quedan los archivos del personal y la copia de seguridad, el botón «Descargar el archivo de contraseñas», el aviso de que el enlace del asistente ya no funciona y el registro de la instalación.

«Listo», con la dirección de la suite y el archivo de contraseñas.
:::

1. Presionar «Descargar el archivo de contraseñas» y guardar el archivo en un lugar seguro. El botón funciona mientras la página sigue abierta.
2. Leer el mensaje bajo la dirección. Si dice que el computador no abre la dirección, seguir [Si un computador no abre la dirección](#instalar-gestion-aio-router).
3. Compartir la dirección con el personal y entregar a cada persona su usuario y su primera contraseña.

### El archivo de contraseñas

El archivo `contrasenas.txt` contiene:

- el usuario `admin`, administrador de la suite, y su contraseña;
- la frase de contraseña de la página de AIO, para las copias de seguridad y la restauración;
- la contraseña de cifrado de las copias de seguridad de AIO, necesaria para restaurar una copia en otro servidor;
- el nombre, el usuario y la primera contraseña de cada persona y de cada cuenta de cargo.

El servidor conserva una copia, legible solo por root:

```console
sudo cat /var/lib/aps-conecta/provisionador/contrasenas.txt
```

### El personal después de la instalación

Después de «Listo», la instalación no vuelve a tocar las cuentas: el personal se administra en la página «Cuentas» de APS Conecta Gestión. Entran a ella la persona marcada en «Primer administrador» y el usuario `admin`, y también las cuentas de cargo `director` y `subdirector` y las de la jefatura de cada sector y cada unidad, con el alcance que describe [La jefatura](#instalar-gestion-aio-jefatura).

- «Cuenta nueva» agrega a una persona. En «Todo el personal» recibe todas las carpetas compartidas; en los grupos de su cargo y de su categoría, lo que esos grupos abren; en el de su sector o unidad, su jefatura puede restablecerle la contraseña.
- «Editar» cambia los grupos de una persona. Quien cambia de cargo sale de dos grupos, el del cargo anterior y el de su categoría: {ref}`usuarios-y-grupos-cambio-de-cargo`.
- «Deshabilitar cuenta» impide que la persona inicie sesión y conserva sus archivos. «Habilitar cuenta» la reactiva; a quien se retiró durante la instalación hay que volver a asignarle sus grupos.
- «Eliminar cuenta» borra la cuenta.

La planilla del personal ya no se aplica después de «Listo».

### Restablecer una contraseña

APS Conecta Gestión no envía correos para restablecer una contraseña. La persona recupera el acceso en persona, con una contraseña temporal que le da su jefatura o la administración de la suite.

#### La persona

1. En la página de inicio de sesión, presionar «¿Contraseña olvidada?». Se abre la página de ayuda «¿Olvidaste tu contraseña?», con el nombre del establecimiento, desde cualquier computador o teléfono de la red del establecimiento.
2. Pedir en persona una contraseña temporal a la jefatura de su sector o unidad, a la dirección o la subdirección, o a la administración de la suite.
3. Iniciar sesión con ella y cambiarla de inmediato en «Ajustes → Seguridad». No compartir nunca la contraseña.

La suite no obliga a cambiar la contraseña temporal: la página de ayuda y la jefatura se lo piden a la persona.

(instalar-gestion-aio-jefatura)=
#### La jefatura

Cada cuenta de cargo ve en «Cuentas» solo a las personas de los grupos que administra:

| Cuenta de cargo | Grupo que administra |
|---|---|
| `director` y `subdirector` | «Todo el personal» |
| La jefatura de un sector o de una unidad, como `jefe.norte`, `jefe.farmacia` o `jefe.some` | Solo su grupo de equipo, como «Sector Norte», «Farmacia» o «SOME» |
| La jefatura de un programa, como `jefe.cardiovascular` | Ninguno: «Cuentas» no se abre para ella |

La facultad es del cargo y pasa a quien lo ocupe después. Alcanza a toda persona del grupo, también a alguien del equipo directivo: si su «Sector o unidad» queda vacío, solo `director`, `subdirector` y la administración de la suite pueden cambiarle la contraseña. Cada cuenta entra con la primera contraseña que lista el archivo de contraseñas.

1. Iniciar sesión con la cuenta de cargo y abrir «Cuentas» en el menú de la cuenta.
2. En la fila de la persona, presionar «Editar».
3. En «Editar cuenta», escribir una contraseña temporal en «Nueva contraseña» y presionar «Guardar».
4. Cuando la suite lo pida, escribir la contraseña de la propia cuenta de cargo.
5. Entregar la contraseña temporal a la persona, en persona.

En «Cuentas», la jefatura también crea una cuenta con «Cuenta nueva» (`director` y `subdirector` en «Todo el personal»; la jefatura de un sector o de una unidad en su grupo de equipo), cambia el nombre y el correo de una cuenta, y la deshabilita o la elimina. Una cuenta que crea la jefatura de un sector o de una unidad no recibe las carpetas compartidas hasta que la administración de la suite la agrega a «Todo el personal». Cada acción pide la contraseña de la cuenta de cargo. Las cuentas de administración, `admin` y la del primer administrador, quedan fuera de su alcance: ninguna jefatura las cambia, las deshabilita ni las elimina.

El registro de auditoría anota cada cambio de contraseña como `Password of user "<usuario>" has been changed`, con la cuenta que lo hizo en su campo `user`. Para leerlo en el servidor:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud grep 'Password of user' /var/www/html/data/audit.log
```

#### Un administrador sin acceso

Ninguna jefatura restablece la contraseña de una cuenta de administración. Si `admin` o el primer administrador pierde la suya, quien tiene acceso de administrador (`sudo`) al servidor fija una nueva con `occ user:resetpassword` en el contenedor `nextcloud-aio-nextcloud` de AIO.

1. En el servidor, ejecutar, con el usuario de la cuenta en lugar de `admin`:

   ```console
   sudo docker exec --interactive --tty --user www-data nextcloud-aio-nextcloud php occ user:resetpassword admin
   ```

2. Escribir la contraseña nueva cuando el comando pida «Enter a new password:» y repetirla en «Confirm the new password:». El comando termina con «Successfully reset password for admin».

La contraseña se escribe en la pregunta del comando y no se ve al escribirla: nunca aparece en la línea de comandos ni en un registro.

### Las copias de seguridad

La copia de seguridad de AIO corre cada noche a las 06:00 UTC (las 02:00 o las 03:00 en Chile continental) y se guarda en el destino elegido en [«Almacenamiento»](#instalar-gestion-aio-almacenamiento): la carpeta `/var/backups/aps-conecta` del servidor, la carpeta `aps-conecta/copias` de otro disco o un repositorio en otro computador por SSH. La instalación prueba el destino antes de «Listo». Durante la copia, los contenedores se detienen y se reinician al terminar. Las copias están cifradas: para restaurar una en otro servidor se necesita la contraseña de cifrado del archivo de contraseñas.

Después de «Listo», el destino de las copias se cambia en la página de AIO ([Cambiar el destino después de «Listo»](#instalar-gestion-aio-cambiar-destino)), y un disco que se agrega al servidor se monta a mano ([Montar un disco nuevo a mano](#instalar-gestion-aio-montar-disco)). Una copia se restaura en un servidor nuevo, desde su página de AIO ([Restaurar una copia de seguridad](#instalar-gestion-aio-restaurar)).

(instalar-gestion-aio-cambiar-destino)=
#### Cambiar el destino después de «Listo»

1. Abrir la página de AIO. Mientras la suite está en marcha, esa página bloquea el inicio de sesión directo con la frase de contraseña, y se abre de una de estas formas:
   - en la suite, con la cuenta `admin`, abrir «Configuraciones de administración → Vista general» y, en la sección «Nextcloud All-in-One» presionar «Open Nextcloud AIO Interface ↗»: la página de AIO se abre con la sesión iniciada;
   - si eso no es posible, ejecutar en el servidor `sudo docker stop nextcloud-aio-apache`, abrir `https://<centro>.gestion.apsconecta.cl:8080` e iniciar sesión con la frase de contraseña del archivo de contraseñas. Mientras tanto, el personal no abre la suite: al terminar, en la página de AIO, presionar «Detener contenedores» y luego «Iniciar contenedores» («Iniciar y actualizar contenedores», si la página ofrece una actualización).

   El navegador advierte que la conexión no es privada: esa página usa un certificado interno de AIO.
2. En la sección «Copias de seguridad y restauración», abrir «… para mostrar todas las opciones de copia de seguridad (incluida una opción de actualizaciones automáticas)», presionar «Restablecer la ubicación de la copia de seguridad» y confirmar: la página vuelve a pedir la ubicación.
3. Enviar la nueva ubicación con el botón «Enviar la ubicación de la copia de seguridad»:
   - otro disco del servidor, montado a mano ([Montar un disco nuevo a mano](#instalar-gestion-aio-montar-disco)): en «Ubicación local de la copia de seguridad», la carpeta `aps-conecta/copias` de ese disco; la copia queda en su subcarpeta `borg`;
   - un computador por SSH, preparado como indica [Copias en otro computador](#instalar-gestion-aio-ssh): en «Repositorio borg remoto», `ssh://usuario@computador:puerto/carpeta`.
4. Para probar el nuevo destino de inmediato, presionar «Crear copia de seguridad» y confirmar: la copia detiene la suite, y al terminar se presiona «Iniciar contenedores». Si el otro computador no acepta la clave de AIO, la página la muestra bajo «Puede que aún debas autorizar esta clave pública en tu repositorio borg remoto:»; agregarla como indica [Copias en otro computador](#instalar-gestion-aio-ssh) y crear la copia de nuevo.

La copia de cada noche va al nuevo destino desde la noche siguiente; las copias anteriores quedan donde están. La contraseña de cifrado no cambia: sigue siendo la del archivo de contraseñas.

(instalar-gestion-aio-montar-disco)=
#### Montar un disco nuevo a mano

«Almacenamiento» monta los discos que elige; un disco que se agrega después de «Listo» se monta a mano, con los mismos pasos que la instalación usa. En los comandos, reemplazar `<UUID>` por el UUID del disco y `ext4` por su formato (`xfs` o `btrfs`, si ese es):

```console
sudo lsblk -o NAME,FSTYPE,UUID,MOUNTPOINTS
sudo mkdir -p /mnt/aps-conecta/<UUID>
sudo chattr +i /mnt/aps-conecta/<UUID>
echo 'UUID=<UUID> /mnt/aps-conecta/<UUID> ext4 defaults,nofail,x-systemd.device-timeout=10s,x-systemd.before=docker.service 0 2' | sudo tee -a /etc/fstab
sudo systemctl daemon-reload
sudo mount /mnt/aps-conecta/<UUID>
sudo mkdir -p /mnt/aps-conecta/<UUID>/aps-conecta/copias
```

- `lsblk` muestra cada disco con su formato y su UUID; el disco nuevo aparece sin punto de montaje.
- `nofail`: un disco que falte o se desconecte nunca detiene el arranque del servidor.
- `x-systemd.before=docker.service`: el disco queda montado antes de que Docker arranque, para que los contenedores de la suite lo encuentren.
- El punto de montaje se crea vacío e inmutable (`chattr +i`): nada puede escribir en él si el disco no está montado.
- La carpeta `aps-conecta/copias` del disco es el destino de la copia; su subcarpeta `borg` guarda el repositorio. Para usarlo, apuntar la página de AIO a `/mnt/aps-conecta/<UUID>/aps-conecta/copias`, como indica [Cambiar el destino después de «Listo»](#instalar-gestion-aio-cambiar-destino).

(instalar-gestion-aio-restaurar)=
#### Restaurar una copia de seguridad

Una restauración devuelve una instalación completa a la noche de una copia: personas, archivos y aplicaciones. Se hace en un servidor nuevo, en la página de AIO, antes de que el asistente llegue a «Dirección»: solo hasta entonces la página ofrece restaurar con la contraseña de cifrado de otro servidor. Se necesita el archivo de contraseñas del **servidor anterior**: sus copias se abren con la contraseña de cifrado con la que se crearon, la de ese archivo.

1. En el servidor nuevo, ejecutar el comando, sin avanzar el asistente.
2. Dejar las copias al alcance del servidor nuevo:
   - un disco de copias: conectarlo y montarlo como indica [Montar un disco nuevo a mano](#instalar-gestion-aio-montar-disco); las copias están en su carpeta `aps-conecta/copias`;
   - la carpeta de copias del servidor anterior, `/var/backups/aps-conecta`: copiarla, con su subcarpeta `borg`, a una carpeta del servidor nuevo;
   - otro computador por SSH: nada que preparar en este paso.
3. Abrir la página de AIO en `https://<dirección del servidor>:8080`, con la advertencia del navegador que explica [Cambiar el destino después de «Listo»](#instalar-gestion-aio-cambiar-destino). La página muestra una frase de contraseña nueva con «⚠️ Anota la frase de contraseña para acceder a la interfaz de AIO y no la pierdas.»: anotarla, presionar «Abrir el inicio de sesión de APS Conecta Gestión AIO ↗» e iniciar sesión con ella. Esa frase sigue siendo la de la página de AIO después de restaurar.
4. En «Restaurar una instancia anterior de AIO desde una copia de seguridad», completar uno de los dos destinos y la contraseña, y presionar «Enviar la ubicación y la contraseña de cifrado»:
   - «Ubicación local de la copia de seguridad»: la carpeta que contiene la subcarpeta `borg`, por ejemplo `/mnt/aps-conecta/<UUID>/aps-conecta/copias`;
   - «Repositorio borg remoto»: `ssh://usuario@computador:puerto/carpeta`, el mismo del servidor anterior;
   - «Contraseña de cifrado»: la del archivo de contraseñas del servidor anterior.
5. Presionar «Probar la ruta y la contraseña de cifrado» y esperar «¡La última prueba fue exitosa!». Con un repositorio por SSH, la primera prueba falla hasta que el otro computador acepta la clave nueva de AIO: la página la muestra bajo «Puede que aún debas autorizar esta clave pública en tu repositorio borg remoto:». Agregarla como indica [Copias en otro computador](#instalar-gestion-aio-ssh), enviar la ubicación de nuevo y repetir la prueba.
6. Elegir la noche en la lista, presionar «Restaurar la copia de seguridad seleccionada» y confirmar. Al terminar, restaurar la misma copia una segunda vez, como pide la página: las copias de la suite incluyen contenedores de la comunidad, como el proxy de la suite.
7. No presionar «Iniciar y actualizar contenedores» («Iniciar contenedores», si la página no ofrece una actualización), aunque la página lo pida: el asistente inicia la suite restaurada en «Instalar». Mientras la suite está en marcha, AIO no acepta el inicio de sesión que usa el asistente.

La restauración deja los archivos del personal en el disco del sistema, en el volumen propio de AIO, aunque en el servidor anterior estuvieran en otro disco: el disco del sistema del servidor nuevo necesita espacio libre para ellos. En «Almacenamiento», «Archivos del personal» ya marca el disco del sistema con «Se usará», y los demás discos aparecen como «No disponible». Las cuentas del personal y sus contraseñas son las de la noche restaurada: en «Equipos», la planilla del personal no cambia la contraseña de una cuenta que ya existe, y el archivo de contraseñas no la incluye.

El nombre del centro sigue apuntando al servidor anterior hasta que el asistente del servidor nuevo lo obtiene en «Dirección». Abrir el enlace que imprimió el comando y continuar el asistente con el mismo centro: «Dirección» libera el nombre con la credencial que trajo la copia y lo obtiene de nuevo, sin pedir a APS Conecta que lo libere, y el servidor anterior lo pierde. Otro centro no se acepta: «Dirección» muestra «En este servidor se restauró la instalación de … desde una copia de seguridad. …»; volver a «Centro» y elegir el centro de la copia.

## Verificación

- «Listo» muestra la dirección de la suite y «Este equipo abre https://… correctamente.».
- La dirección abre la página de inicio de sesión de APS Conecta Gestión sin advertencia de certificado.
- Una persona de la planilla inicia sesión con su usuario y la primera contraseña del archivo de contraseñas.
- Una persona retirada no puede iniciar sesión.
- En la página de inicio de sesión, «¿Contraseña olvidada?» abre la página de ayuda con el nombre del establecimiento.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| «Error: el paquete descargado no coincide con su suma de verificación. …» | La descarga llegó incompleta o alterada y no se instaló nada. Volver a ejecutar el comando. |
| «Error: no se pudo iniciar el contenedor maestro. …» | Otro servicio usa uno de esos puertos. Liberarlo y volver a ejecutar el comando. |
| «Este enlace ya se usó o fue reemplazado. …» | Volver a ejecutar el comando en el servidor y abrir el enlace nuevo. |
| «No se pudo conectar con el servicio de nombres de APS Conecta. …» | Revisar la conexión a internet del servidor y presionar «Reintentar». |
| «El servicio de nombres de APS Conecta limita las direcciones que se obtienen desde una misma red cada día y cada semana. …» | Presionar «Reintentar» más tarde. |
| «La dirección … ya está en uso por otra instalación. …» | Seguir [Pedir que se libere el nombre](#instalar-gestion-aio-liberar). |
| «En este servidor se restauró la instalación de … desde una copia de seguridad. …» | Volver a «Centro» y elegir el centro de la copia ([Restaurar una copia de seguridad](#instalar-gestion-aio-restaurar)). |
| «La planilla tiene errores: …» | Corregir cada línea que indica el asistente y subir la planilla otra vez. |
| «Ningún disco del servidor tiene espacio suficiente para los archivos del personal. …» | Liberar espacio o conectar otro disco y volver a abrir [«Almacenamiento»](#instalar-gestion-aio-almacenamiento). |
| «Ningún disco del servidor tiene espacio suficiente para la copia de seguridad. …» | Liberar espacio o conectar otro disco y volver a abrir [«Almacenamiento»](#instalar-gestion-aio-almacenamiento). |
| «No se pudo confirmar el cierre del asistente. …» | Volver a ejecutar el comando: imprime un enlace nuevo para descargar el archivo de contraseñas o, si el asistente ya se cerró, la ruta del archivo en el servidor. |
| «Este equipo no logra abrir https://…» | Seguir [Si un computador no abre la dirección](#instalar-gestion-aio-router). |
| «El servidor no alcanza el mínimo de «IA», 12 GiB de memoria y un procesador x86_64 con AVX2. …» | Desactivar «IA» en «Revisar», o ampliar el servidor y presionar «Reintentar». |
| «El modelo … que publica Ollama ya no es el que fija esta versión de APS Conecta Gestión, …» | Desactivar «IA» en «Revisar» para terminar la instalación, y contactar a APS Conecta. |
