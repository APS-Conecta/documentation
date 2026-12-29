---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Las copias de seguridad de la suite: preparar otro computador para guardarlas, cambiar su destino y restaurar una en un servidor nuevo."
perfil: Equipo de informática municipal
---
# Copias de seguridad

La suite se copia cada noche a las 06:00 UTC, las 02:00 o las 03:00 en Chile continental. Mientras dura la copia, la suite se detiene.
Las copias están cifradas. Su clave está en la hoja de recuperación y en el archivo de contraseñas de la {doc}`instalación </administracion/instalar-gestion-aio>`: sin ella, ninguna copia se abre.

## Requisitos

- Acceso con `sudo` al servidor.
- La frase de contraseña de la página de AIO, que está en el archivo de contraseñas.
- Para restaurar, la clave de las copias del servidor **anterior**.

## Pasos

(copias-otro-computador)=
### Prepara otro computador para las copias

El otro computador recibe las copias por SSH y necesita Borg, un usuario y una carpeta. Un servicio de copias con Borg ya los trae: solo pide la clave pública de AIO.

1. En el otro computador, con Debian o Ubuntu, ejecuta:

   ```console
   sudo apt install borgbackup openssh-server
   sudo useradd --create-home --shell /bin/bash --password '*' copias
   sudo -u copias install -d -m 700 /home/copias/.ssh
   ```

2. En {guilabel}`Almacenamiento`, elige {guilabel}`Otro computador (SSH)` y completa {guilabel}`Nombre o dirección`, {guilabel}`Puerto`, {guilabel}`Usuario` y {guilabel}`Carpeta`. La carpeta debe estar vacía o no existir, como `/home/copias/aps-conecta`.
3. Presiona {guilabel}`Probar la conexión`. La primera vez falla, y el asistente muestra la clave pública de AIO.
4. Autoriza esa clave en el otro computador, con la línea completa en lugar de `<clave pública de AIO>`:

   ```console
   echo '<clave pública de AIO>' | sudo -u copias tee -a /home/copias/.ssh/authorized_keys
   ```

5. Presiona {guilabel}`Probar de nuevo` y espera «El otro computador responde: la copia de seguridad de cada noche irá allí.».

### Guarda las copias en otro disco

Con la suite instalada, un comando prepara el disco y cambia el destino.

1. Conecta el disco y ejecuta en el servidor:

   ```console
   sudo aps-conecta disco
   ```

2. Escribe el nombre del disco que quieres usar.
3. Lee lo que contiene. Si tiene un formato compatible, se usa sin borrar nada. Si no, el comando te pide escribir otra vez su nombre para **borrarlo entero**.
4. Responde «s» a «¿Guardar las copias de seguridad en este disco desde la próxima noche?».

Las copias anteriores quedan donde estaban. Anota el lugar nuevo en tu hoja de recuperación. La clave es la misma.

(copias-abrir-aio)=
### Abre la página de AIO

1. En la suite, entra con la cuenta `admin` y abre {guilabel}`Configuraciones de administración → Vista general`.
2. En «APS Conecta Gestión AIO», presiona {guilabel}`Abrir APS Conecta Gestión AIO ↗`.
3. Si la página pide la frase de contraseña, escribe la del archivo de contraseñas.

Si dice «El inicio de sesión directo está bloqueado porque APS Conecta Gestión está en ejecución.», o si la suite no abre:

1. En el servidor, ejecuta:

   ```console
   sudo aps-conecta abrir
   ```

2. Abre uno de los enlaces que muestra. Si el navegador advierte que la conexión no es privada, continúa solo si la huella del certificado es la que mostró el comando.
3. Escribe la frase de contraseña.

La página se cierra sola a los 30 minutos. Para cerrarla antes, ejecuta `sudo aps-conecta cerrar`.

### Envía las copias a otro computador

1. Prepara el otro computador con los comandos de {ref}`copias-otro-computador`.
2. {ref}`Abre la página de AIO <copias-abrir-aio>`.
3. En «Copias de seguridad y restauración», abre «… para mostrar todas las opciones de copia de seguridad (incluida una opción de actualizaciones automáticas)».
4. Presiona {guilabel}`Restablecer la ubicación de la copia de seguridad` y confirma.
5. En {guilabel}`Repositorio borg remoto`, escribe `ssh://usuario@computador:puerto/carpeta` y presiona {guilabel}`Enviar la ubicación de la copia de seguridad`.
6. Presiona {guilabel}`Crear copia de seguridad` y confirma. La suite se detiene mientras dura.
7. Si aparece «Puede que aún debas autorizar esta clave pública en tu repositorio borg remoto:», autoriza esa clave en el otro computador y crea la copia de nuevo.
8. Al terminar, presiona {guilabel}`Iniciar contenedores`. Si la página se cerró mientras tanto, ábrela de nuevo con `sudo aps-conecta abrir`.

Anota el lugar nuevo en tu hoja de recuperación. La clave es la misma.

(copias-restaurar)=
### Restaura una copia en un servidor nuevo

La restauración devuelve las personas, los archivos y las aplicaciones a la noche de la copia. Los archivos quedan en el disco del sistema del servidor nuevo, que necesita espacio para ellos.

Una copia de la versión 1.4.0 o de una anterior no se puede restaurar en la versión vigente.

Hazla antes de que el asistente llegue a {guilabel}`Dirección`: después, la página de AIO ya no la ofrece.

1. En el servidor nuevo, ejecuta el {doc}`comando de instalación </administracion/instalar-gestion-aio>`. No abras todavía el asistente.
2. Deja las copias a su alcance:
   - si están en un disco, conéctalo y móntalo. `sudo lsblk -o NAME,FSTYPE,UUID,MOUNTPOINTS` muestra su nombre:

     ```console
     sudo mkdir -p /mnt/copias
     sudo mount /dev/<nombre> /mnt/copias
     ```

   - si estaban en `/var/backups/aps-conecta`, copia esa carpeta completa al servidor nuevo;
   - si están en otro computador, sigue al paso 3.
3. Abre `https://<dirección del servidor>:8080`. Si otro programa ya usaba el 8080, cambia ese número por el de la línea `aio` de `sudo cat /var/lib/aps-conecta/ports`. El navegador advierte que la conexión no es privada, porque la página usa un certificado propio.
4. Anota la frase de contraseña que aparece: será la de este servidor. Presiona {guilabel}`Abrir el inicio de sesión de APS Conecta Gestión AIO ↗` y entra con ella.
5. En «Restaurar una instancia anterior de AIO desde una copia de seguridad», completa uno de los dos destinos:
   - {guilabel}`Ubicación local de la copia de seguridad`: la carpeta que contiene a `borg`, como `/mnt/copias/aps-conecta/copias`;
   - {guilabel}`Repositorio borg remoto`: el mismo `ssh://usuario@computador:puerto/carpeta` del servidor anterior.
6. En {guilabel}`Contraseña de cifrado`, escribe la clave de las copias del servidor anterior. Presiona {guilabel}`Enviar la ubicación y la contraseña de cifrado`.
7. Presiona {guilabel}`Probar la ruta y la contraseña de cifrado` y espera «¡La última prueba fue exitosa!». Si las copias están en otro computador, la primera prueba falla: autoriza en él la clave que muestra la página y repite desde el paso 5.
8. Elige la noche, presiona {guilabel}`Restaurar la copia de seguridad seleccionada` y confirma.
9. Al terminar, restaura la misma copia una segunda vez, como pide la página.
10. No inicies los contenedores desde esta página, aunque lo pida: los inicia el asistente.
11. Abre el enlace del asistente y elige el mismo centro. {guilabel}`Dirección` trae el nombre al servidor nuevo, y el anterior lo pierde.
12. Completa el asistente hasta {guilabel}`Listo`.

Las cuentas conservan la contraseña que tenían la noche de la copia.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «No hay un disco libre para las copias. Conecta uno y vuelve a ejecutar: sudo aps-conecta disco» | Conecta un disco que el servidor no esté usando. El comando no ofrece el del sistema ni el de los archivos. |
| «El asistente de instalación no ha terminado: ábrelo con el enlace del instalador.» | Llega a «Listo» en el {doc}`asistente </administracion/instalar-gestion-aio>`. Hasta entonces, el destino se cambia en «Almacenamiento». |
| «En este servidor se restauró la instalación de … desde una copia de seguridad. …» | Vuelve a «Centro» y elige el centro de la copia. |
| «Esa copia es de una versión anterior de APS Conecta Gestión, que este asistente no puede restaurar. Sigue con una instalación nueva, y si necesitas algo de la copia, contacta a APS Conecta.» | La copia es de la versión 1.4.0 o de una anterior. Vuelve a la primera pantalla del asistente y elige {guilabel}`Instalación nueva`. |
| «los archivos restaurados están en el volumen propio de AIO», en «Almacenamiento» | Es normal en un servidor restaurado: los archivos del personal siguen en el disco del sistema. |
