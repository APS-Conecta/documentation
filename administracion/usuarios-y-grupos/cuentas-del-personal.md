---
tipo: guia
audiencia: administracion
apps: [gestion-aio]
resumen: "Agregar personas, cambiar su cargo o su equipo, darles una contraseña temporal y desactivar su cuenta, después de instalar la suite."
perfil: Administradores de la suite en el establecimiento
---
# Cuentas del personal

Después de la instalación, el personal se administra en {guilabel}`Cuentas`, dentro de la suite. La planilla ya no se aplica, y una actualización no toca las cuentas de las personas.

## Requisitos

- Para agregar personas y cambiar cargos: la cuenta `admin` o la de quien quedó como primer administrador.
- Para dar una contraseña temporal: basta una cuenta de cargo de jefatura, con el alcance que explica {ref}`cuentas-del-personal-jefatura`.
- Para recuperar una cuenta de administración: acceso con `sudo` al servidor.

## Pasos

### Agrega a una persona

:::{figure} ../../capturas/cuentas.png
:alt: «Cuentas», con el botón «Cuenta nueva», los grupos a la izquierda y las cuatro personas del grupo «Clínicos», cada una con el lápiz de «Editar» y su menú de acciones.

{guilabel}`Cuentas`, con el grupo «Clínicos» abierto.
:::

1. En el menú de tu cuenta, selecciona {guilabel}`Cuentas`.
2. Presiona {guilabel}`Cuenta nueva`.
3. Escribe su usuario, su nombre y una contraseña temporal.
4. Agrégala a los grupos que le corresponden:

   | Grupo | Qué le da |
   |---|---|
   | «Todo el personal» | Las carpetas compartidas. Va siempre. |
   | El de su cargo y el de la categoría del cargo, como «Enfermera/o» y «Clínicos» | Lo que esos grupos abren. {ref}`La planilla del personal <usuarios-y-grupos-planilla>` dice la categoría de cada cargo. |
   | El de su sector o unidad, como «Sector Norte» | Su jefatura puede darle una contraseña temporal. {ref}`El equipo directivo <usuarios-y-grupos-equipo-directivo>` va sin este grupo. |

5. Entrégale en persona su usuario y su contraseña.

Los cargos de la dirección, la subdirección y las jefaturas de equipo ya tienen titular: su cuenta de cargo. A quien ocupa uno de esos puestos, dale el cargo de su profesión.

(usuarios-y-grupos-cambio-de-cargo)=
### Cambia el cargo o el equipo

El cargo son dos grupos, el del cargo y el de su categoría. Quita los dos: la categoría da permisos propios. «Jefaturas», por ejemplo, abre el calendario «Ausencias del personal» y la página de administración de «IA», si el establecimiento usa esas aplicaciones.

1. En {guilabel}`Cuentas`, busca a la persona y presiona {guilabel}`Editar`.
2. En {guilabel}`Miembro de los siguientes grupos`, quita el grupo del cargo anterior, como «Jefe/a de Apoyo Clínico», y el de su categoría, como «Jefaturas».
3. Agrega el grupo del cargo nuevo y el de su categoría.
4. Si cambió de sector o unidad, quita el grupo del equipo anterior y agrega el del nuevo. Si pasa al {ref}`equipo directivo <usuarios-y-grupos-equipo-directivo>`, quita el grupo de su equipo y no agregues otro.
5. Presiona {guilabel}`Guardar` y, cuando la suite lo pida, escribe tu contraseña.

«Todo el personal» no cambia.

### Da una contraseña temporal

La suite no envía correos para recuperar una contraseña. {guilabel}`¿Contraseña olvidada?`, en el inicio de sesión, le dice a la persona que la pida en su establecimiento.

1. Comprueba en persona quién la pide.
2. En {guilabel}`Cuentas`, busca a la persona y presiona {guilabel}`Editar`.
3. Escribe una contraseña temporal en {guilabel}`Nueva contraseña` y presiona {guilabel}`Guardar`.
4. Cuando la suite lo pida, escribe la contraseña de tu propia cuenta.
5. Entrega la contraseña temporal y pide que la cambie de inmediato en {guilabel}`Ajustes → Seguridad`. La suite no la obliga a hacerlo.

(cuentas-del-personal-jefatura)=
### Qué puede hacer cada jefatura

Cada cuenta de cargo ve en {guilabel}`Cuentas` solo a las personas del grupo que administra:

| Cuenta de cargo | A quién administra |
|---|---|
| `director` y `subdirector` | A «Todo el personal» |
| La de un sector o una unidad, como `jefe.norte` o `jefe.farmacia` | A su grupo, como «Sector Norte» o «Farmacia» |
| La de un programa, como `jefe.cardiovascular` | A nadie: {guilabel}`Cuentas` no se abre |

- Dentro de su grupo, la jefatura da contraseñas temporales, crea cuentas, cambia nombres y correos, y deshabilita o elimina cuentas.
- Ninguna jefatura puede cambiar las cuentas de administración.
- Si una persona no está en ningún sector ni unidad, solo la dirección, la subdirección y la administración pueden ayudarla.
- Una cuenta que crea la jefatura de un sector o una unidad no ve las carpetas compartidas hasta que la administración la agrega a «Todo el personal».

En un servidor que viene de una versión sin grupos de equipo, esos grupos parten solo con su jefatura. Agrega a cada persona al suyo, salvo al {ref}`equipo directivo <usuarios-y-grupos-equipo-directivo>`.

### Desactiva o elimina una cuenta

- {guilabel}`Deshabilitar cuenta` impide que la persona entre y conserva sus archivos. {guilabel}`Habilitar cuenta` la reactiva.
- {guilabel}`Eliminar cuenta` borra la cuenta con sus archivos. Úsalo solo si ya no se necesitan.

A quien se retiró durante la instalación, además de habilitarle la cuenta, devuélvele sus grupos.

### Recupera una cuenta de administración

Si `admin` o el primer administrador pierde su contraseña, fija una nueva desde el servidor.

1. Ejecuta, con el usuario de la cuenta en lugar de `admin`:

   ```console
   sudo docker exec --interactive --tty --user www-data nextcloud-aio-nextcloud php occ user:resetpassword admin
   ```

2. Escribe la contraseña nueva en «Enter a new password:» y repítela en «Confirm the new password:». No se ve mientras la escribes.
3. Espera «Successfully reset password for admin».

### Revisa quién cambió una contraseña

El registro de auditoría anota cada cambio, con la cuenta que lo hizo en el campo `user`. Léelo en el servidor:

```console
sudo docker exec --user www-data nextcloud-aio-nextcloud grep 'Password of user' /var/www/html/data/audit.log
```

## Qué datos guarda

| Dato | Dónde queda | Hasta cuándo |
|---|---|---|
| La cuenta: usuario, nombre, correo y grupos | En la base de datos de la suite. | Hasta que alguien elimina la cuenta. Deshabilitarla conserva todo. |
| Cada cambio de contraseña: de quién, quién lo hizo y cuándo, nunca la contraseña | En el registro de auditoría, `/var/www/html/data/audit.log`. | Cuando el archivo llega a 10 MiB, pasa a `audit.log.1` y reemplaza al que tenía ese nombre. |

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| Una jefatura no encuentra a una persona en «Cuentas» | La persona no está en el grupo de su sector o unidad. La administración la agrega, salvo que sea del equipo directivo. |
| Una persona nueva no ve las carpetas compartidas | Agrégala a «Todo el personal». |
| Una persona cambió de cargo y sigue viendo lo del anterior | Le quedó el grupo de la categoría anterior. Quítalo, como explica {ref}`usuarios-y-grupos-cambio-de-cargo`. |
