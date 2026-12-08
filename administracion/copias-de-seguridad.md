---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Cambiar el destino de la copia diaria después de «Listo» —montar un disco nuevo o preparar otro computador— y restaurar una copia en un servidor nuevo."
---
# Copias de seguridad y restauración

## Objetivo

Administrar, después de «Listo», las copias de seguridad que crea cada noche AIO: cambiar su destino, montar un disco nuevo para recibirlas, preparar el otro computador cuando van por SSH y restaurar una copia en un servidor nuevo.

La instalación elige el destino de las copias en [«Almacenamiento»](#instalar-gestion-aio-almacenamiento) y lo entrega a AIO; desde «Listo», el destino pertenece a la página de AIO y se cambia allí, como explica esta guía. La copia diaria sigue siendo la de AIO, basada en BorgBackup: corre a las 06:00 UTC (las 02:00 o las 03:00 en Chile continental), es incremental, comprimida y cifrada, y durante ella los contenedores se detienen y se reinician al terminar. Un cambio de destino no borra las copias que ya están en el destino anterior: quedan allí, y pueden volver a usarse restaurándolas.

La restauración descrita aquí es la de AIO, que devuelve toda la instancia —la base de datos, los archivos del personal y la configuración de AIO— tal como quedó al crearse la copia elegida.

## Requisitos

- Una instalación de APS Conecta Gestión que llegó a «Listo», con el archivo de contraseñas guardado: la página de AIO se abre con su frase de contraseña, y la restauración pide la contraseña de cifrado de las copias.
- Acceso de administrador (`sudo`) en el servidor, para montar un disco nuevo.
- Para las copias en otro computador: acceso de administrador a ese computador, con Borg instalado y una carpeta para el repositorio, como indica [Preparar el otro computador](#copias-ssh).
- Para restaurar en un servidor nuevo: una copia de seguridad que ese servidor pueda leer, y el archivo de contraseñas del servidor anterior.

## Pasos

(copias-cambiar)=
### Cambiar el destino de las copias

El destino de la copia diaria se cambia en la página de AIO, `https://<centro>.gestion.apsconecta.cl:8080`, con la frase de contraseña del archivo de contraseñas.

1. Iniciar sesión en la suite con la cuenta `admin` o la del primer administrador, abrir las Configuraciones de administración y, en la sección «Nextcloud All-in-One», presionar «Open Nextcloud AIO Interface ↗»: el enlace desbloquea la página de AIO. El navegador advertirá que la conexión no es privada: esa página usa un certificado interno de AIO.
2. En «Inicio de sesión en APS Conecta Gestión AIO», escribir la frase de contraseña del archivo de contraseñas en «Frase de contraseña» y presionar «Iniciar sesión». Si el computador no abre la suite para usar el enlace, la propia página de AIO explica la alternativa: desbloquear el inicio de sesión directo ejecutando en el servidor `sudo docker stop nextcloud-aio-apache`.
3. En la sección «Copias de seguridad y restauración», abrir «Haga clic aquí para mostrar todas las opciones de copia de seguridad (incluida una opción de actualizaciones automáticas)».
4. En «Restablecer la ubicación de la copia de seguridad», presionar «Restablecer la ubicación de la copia de seguridad» y confirmar. La página indica dónde guarda AIO las copias hoy; el restablecimiento no las borra.
5. Escribir la ruta del nuevo destino y presionar «Enviar la ubicación de la copia de seguridad»:
   - «Ubicación local de la copia de seguridad», una carpeta del servidor — un disco montado como indica [Montar un disco nuevo](#copias-disco), con su carpeta `aps-conecta/copias`;
   - «Repositorio borg remoto», la dirección `ssh://usuario@computador:puerto/carpeta` del otro computador, preparado como indica [Preparar el otro computador](#copias-ssh). La página muestra entonces la clave pública de AIO, que el otro computador debe aceptar.
6. Presionar «Crear copia de seguridad» y confirmar. La primera copia en el destino nuevo se crea de inmediato, con los contenedores detenidos; si tiene éxito, la página muestra «¡La última copia de seguridad fue exitosa el … UTC!» y la copia de cada noche irá allí desde entonces. Si no la tiene, la página muestra el motivo, permite enviar otra ruta y repetir la prueba.

La copia se guarda en la subcarpeta `borg` de la carpeta indicada: la página dice «Las copias de seguridad se crearán en el siguiente directorio del servidor: <carpeta>/borg». La contraseña de cifrado no cambia con el destino: la página la muestra en «Mostrar su contraseña de cifrado de las copias de seguridad», y es la que pide una restauración.

(copias-disco)=
### Montar un disco nuevo para las copias

La instalación monta cada disco elegido en «Almacenamiento» por su UUID, bajo `/mnt/aps-conecta/`, con una entrada de `/etc/fstab` que nunca detiene el arranque si falta el disco. Un disco que se agrega después de «Listo» se monta igual, a mano, antes de usarlo como destino:

1. Conectar el disco y leer su UUID, su formato y su dispositivo:

   ```console
   lsblk -f
   ```

2. Crear el punto de montaje vacío y hacerlo inmutable, para que, si el disco falta, nada cree carpetas en su lugar:

   ```console
   sudo mkdir /mnt/aps-conecta/<uuid>
   sudo chattr +i /mnt/aps-conecta/<uuid>
   ```

3. Agregar la entrada de `/etc/fstab`, con el UUID, el punto de montaje y el formato leídos en el paso 1:

   ```console
   echo 'UUID=<uuid> /mnt/aps-conecta/<uuid> ext4 defaults,nofail,x-systemd.device-timeout=10s,x-systemd.before=docker.service 0 2' | sudo tee -a /etc/fstab
   ```

   Las opciones hacen que el disco falte sin detener el arranque (`nofail`, con diez segundos de espera) y que se monte antes de Docker, para que los contenedores lo encuentren montado.

4. Aplicar la entrada y montar el disco:

   ```console
   sudo systemctl daemon-reload
   sudo mount /mnt/aps-conecta/<uuid>
   ```

5. Crear la carpeta de las copias en el disco:

   ```console
   sudo mkdir /mnt/aps-conecta/<uuid>/aps-conecta/copias
   ```

6. Usar la carpeta `/mnt/aps-conecta/<uuid>/aps-conecta/copias` como «Ubicación local de la copia de seguridad», como indica [Cambiar el destino](#copias-cambiar).

Un disco ya montado en otro punto al arranque, por ejemplo `/srv`, se queda en su punto: el destino es su carpeta `aps-conecta/copias` en ese punto. La protección del punto vacío inmutable cubre solo los discos montados bajo `/mnt/aps-conecta/`: en un disco montado en otro punto, mientras falte, Docker puede crear carpetas en su punto de montaje vacío.

(copias-ssh)=
### Preparar el otro computador (SSH)

Las copias por SSH van a un repositorio de Borg en el otro computador, escrito con la clave de AIO. El computador necesita, para el usuario de las copias:

1. Borg instalado. La instalación lo comprueba al probar la conexión: si falta, el asistente responde «El otro computador responde, pero no tiene Borg instalado para el usuario …».
2. Un usuario propio para las copias, con su carpeta para el repositorio: la carpeta debe poder escribirse y no guardar otros archivos, porque Borg crea el repositorio en ella.
3. La clave pública de AIO autorizada: el asistente la muestra bajo «Agregue esta clave pública de AIO a ~/.ssh/authorized_keys del usuario en el otro computador; un servicio de copias con Borg la pide al crear el repositorio:». Agregar esa línea al archivo `~/.ssh/authorized_keys` del usuario de las copias.

Un servicio de hospedaje de repositorios Borg pide solo la clave: se crea el repositorio en el servicio, se copia la clave pública de AIO y el destino es la dirección que el servicio entrega, de la forma `ssh://usuario@computador:puerto/carpeta`.

Después de «Listo», la clave pública de AIO la muestra la página de AIO: al enviar un «Repositorio borg remoto» cuyo computador no acepta la clave, la página responde «Puede que aún deba autorizar esta clave pública en su repositorio borg remoto: …» con la clave, y «Crear copia de seguridad» la prueba de nuevo.

### Restaurar una copia en un servidor nuevo

La restauración se hace con la página de AIO del servidor nuevo, mientras el asistente aún no le ha entregado la dirección: la página ofrece «Instancia nueva de AIO» o restaurar, y la restauración pide la contraseña de cifrado, que solo se ingresa allí. Se necesita el archivo de contraseñas del servidor anterior, con su «Contraseña de cifrado».

1. En el servidor nuevo, ejecutar el comando de instalación, con la misma versión que tenía el servidor anterior. El comando deja el contenedor maestro corriendo e imprime el enlace del asistente: no abrirlo todavía.
2. Abrir la página de AIO, `https://<dirección del servidor>:8080`. El navegador advertirá que la conexión no es privada: esa página usa un certificado interno de AIO. La página «Configuración de APS Conecta Gestión AIO» muestra la frase de contraseña con «⚠️ Anote la frase de contraseña para acceder a la interfaz de AIO y no la pierda.»: anotarla, abrir el inicio de sesión y entrar con ella. Esta frase queda como la de la instancia restaurada.
3. En «Restaurar una instancia anterior de AIO desde una copia de seguridad», llenar los campos y presionar «Enviar la ubicación y la contraseña de cifrado»:
   - «Ubicación local de la copia de seguridad», la carpeta del destino — la copia está en su subcarpeta `borg`. Un disco de copias se monta en el servidor nuevo como indica [Montar un disco nuevo](#copias-disco); la carpeta de copias del servidor anterior, `/var/backups/aps-conecta`, se copia al servidor nuevo con su subcarpeta `borg`;
   - «Repositorio borg remoto», `ssh://usuario@computador:puerto/carpeta`, si las copias van por SSH;
   - «Contraseña de cifrado», la del archivo de contraseñas del servidor anterior.
4. Presionar «Probar la ruta y la contraseña de cifrado» y esperar «¡La última prueba fue exitosa!». Comprobar la integridad de la copia es opcional: la página lo explica en «Si lo desea, compruebe a continuación la integridad del archivo de la copia de seguridad antes de iniciar la restauración…».
5. Elegir la copia en la lista y presionar «Restaurar la copia de seguridad seleccionada». La opción «Excluir las vistas previas de la restauración…» acelera la restauración y provoca un escaneo de la carpeta de vistas previas al iniciar la suite. Esperar a que termine: la restauración devuelve la base de datos, los archivos del personal y la configuración de AIO.
6. Presionar «Iniciar contenedores» y esperar a que la suite responda en su dirección.
7. Completar la instalación con el asistente: abrir el enlace que imprimió el comando — ejecutarlo de nuevo si el enlace ya se usó — y seguir {doc}`/administracion/instalar-gestion-aio`. Si «Dirección» avisa que la dirección ya está en uso por otra instalación, pedir que se libere el nombre como indica [Pedir que se libere el nombre](#instalar-gestion-aio-liberar), porque la instalación anterior del mismo establecimiento es quien lo tiene.

En «Almacenamiento» del servidor nuevo, elegir primero el disco del sistema para los archivos del personal si en el servidor anterior estaban en otro disco: la restauración devuelve los archivos al volumen propio de AIO, en el disco del sistema, y el disco que «Almacenamiento» elija no los lleva a él. Elegir otro disco deja los archivos restaurados fuera de la carpeta que la suite usa, y una vez iniciada la suite los archivos ya no cambian de disco. El disco de copias, en cambio, sí puede elegirse: montado en su UUID, su carpeta `aps-conecta/copias` es la misma que tenía el servidor anterior, y las copias siguen llegando a ella.

## Verificación

- Después de cambiar el destino: la página de AIO muestra «¡La última copia de seguridad fue exitosa el … UTC!» y «Las copias de seguridad se crearán en el siguiente directorio del servidor: <carpeta>/borg» con la carpeta nueva; la copia de la noche siguiente aparece en ella.
- Después de montar un disco: `findmnt /mnt/aps-conecta/<uuid>` muestra el disco montado, y sigue montado después de reiniciar el servidor.
- Después de restaurar: la suite responde en su dirección, el personal inicia sesión con las contraseñas que tenía el servidor anterior y la página de AIO muestra «Las copias de seguridad se crearán en el siguiente directorio del servidor: …» con el destino de la copia restaurada.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| «¡Falló la última copia de seguridad!», con «Puede que aún deba autorizar esta clave pública en su repositorio borg remoto: …» | El otro computador no acepta la clave de AIO. Agregarla a `~/.ssh/authorized_keys` del usuario de las copias, como indica [Preparar el otro computador](#copias-ssh), y presionar «Crear copia de seguridad» de nuevo. |
| «Como la copia de seguridad inicial no fue exitosa, puede cambiar de nuevo la ruta de la copia.» | El destino no tomó la primera copia: leer el motivo en los «Registros» de la página, corregirlo — el disco montado, la carpeta, la clave autorizada — y enviar la ruta de nuevo. |
| «¡La restauración falló inesperadamente! Ajuste la ruta y la contraseña de cifrado, pruébelas e intente restaurar de nuevo.» | La ruta o la contraseña de cifrado no abren la copia. Comprobar que la carpeta indicada contiene la subcarpeta `borg` y que la contraseña es la del archivo de contraseñas del servidor anterior, y probar de nuevo. |
| La restauración no ofrece «Restaurar una instancia anterior de AIO desde una copia de seguridad» | El asistente ya entregó la dirección a AIO, y la página solo ofrece esa opción mientras no la tenga. Restaurar en un servidor nuevo, antes de avanzar el asistente más allá de «Centro». |
| El disco montado no aparece en la lista de «Almacenamiento» | «Almacenamiento» lista los discos que puede leer: un disco cifrado sin desbloquear, y un volumen LVM o un RAID por software inactivo, no aparecen. Desbloquearlos o activarlos antes de abrir el asistente. |
