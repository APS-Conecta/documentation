---
tipo: explicacion
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio, IntraVox]
resumen: "Cuentas y grupos de la plataforma base y el modelo de APS Conecta Gestión: el grupo como única llave, cargos, carpetas de equipo y la planilla de personal."
---
# Usuarios y grupos

## Resumen

Esta sección reúne, para quienes administran el servidor, las páginas de la plataforma base sobre cuentas y acceso: la gestión de usuarios, las contraseñas, la autenticación de dos factores, LDAP, OpenID Connect, los perfiles y la API de aprovisionamiento. La sección «En APS Conecta Gestión» describe el modelo de acceso que provisiona la suite y el ciclo de vida de sus cuentas.

## En APS Conecta Gestión

{ref}`Qué cambia en APS Conecta <que-cambia-entrar>` compara este tema con {vendor}`Nextcloud`.

La autorización de la suite es solo por grupos. Toda concesión toma un id de grupo y nada más —el acceso a una carpeta, a una aplicación o la pertenencia de una persona—, así que lo que alcanza una cuenta se responde entero con los grupos a los que pertenece. De ahí la regla de la suite: conceder en el grupo más amplio que siga siendo correcto, para que un cargo nuevo herede las concesiones existentes sin editar ninguna.

### El registro de grupos

La aplicación «Administración de la suite» (`aps_suite`) crea los grupos con identificadores estables y nombres mostrados en español, y las concesiones nombran siempre el id. Lo hace en la instalación, con el paso «Pasos de la suite» del Provisionador, y en cada actualización. La lista de cargos compartidos, con la categoría de cada uno, vive solo en `aps/suite/lib/groups.json` de gestion-aio.

| Grupo | Id | Quién lo integra | Quién lo declara |
|---|---|---|---|
| Todo el personal | `all-staff` | Cada cuenta de cargo y la cuenta de cada persona de la planilla del personal, salvo la de una persona retirada con «Retirar» | La aplicación «Administración de la suite» |
| Grupos de equipo, uno por cada sector y cada unidad de «Equipos» | `team-<nombre>`, como `team-norte` para «Sector Norte» y `team-farmacia` para «Farmacia» | Las personas que la columna «Sector o unidad» de la planilla pone en él y la cuenta de cargo de su jefatura, que lo administra | La aplicación «Administración de la suite» |
| Categorías | `cat-jefaturas`, `cat-clinicos`, `cat-tecnicos`, `cat-administrativos` | Quien ocupa un cargo, según la categoría del cargo | La aplicación «Administración de la suite» |
| Cargos compartidos | Grupos `role-*` | Quien ocupa el cargo | La aplicación «Administración de la suite» |
| Administración | `admin` | El usuario `admin`, administrador de la suite, y la persona marcada con «sí» en la columna «Primer administrador» de la planilla del personal | AIO, cuya primera instalación de la plataforma crea el grupo con el administrador de la suite |

- **Los grupos no se anidan.** Un cargo no concede nada por «pertenecer» a una categoría: la cuenta que ocupa el cargo entra también a su categoría, y `groups.json` declara cuál.
- **Las categorías son fijas.** `groups.json` declara las cuatro, y un centro no las define.
- **Un grupo de equipo no abre carpetas.** Dice quién trabaja en el sector o la unidad y a quién puede dar su jefatura una contraseña temporal ({ref}`La jefatura <instalar-gestion-aio-jefatura>`). Un programa no tiene grupo: trabaja en él personal de cualquier sector o unidad.
- **Sin «Pasos de la suite», lo demás espera.** Cuando ese paso falla, las cuentas, las carpetas de equipo, la página «Inicio», la delegación de Estadística e «IA» esperan hasta que «Reintentar» lo completa.
- **El nombre de un grupo se puede cambiar.** Una actualización conserva el nombre que puso la administración, y el id sigue siendo el mismo.
- **Un grupo de la suite que se elimina vuelve.** La próxima actualización lo crea de nuevo, vacío y con el nombre que le da la suite. Al ejecutar de nuevo el comando de instalación, el Provisionador vuelve a agregar las cuentas de cargo y de servicio que le corresponden; a las personas hay que agregarlas otra vez.

### Carpetas de equipo y permisos

Los documentos del centro viven en carpetas de equipo (Group Folders). Estas carpetas no se anidan, así que los nombres de montaje con barra —`Unidades/…`, `Sectores/…`, `Programas/…`— dan el aspecto de árbol: cada unidad, sector y programa es su propia carpeta.

Las carpetas de los sectores, los programas y las unidades que «Equipos» declara son abiertas: todo el personal trabaja en todas, cualquiera sea su sector o unidad. El paso «Carpetas de equipo y permisos» del Provisionador crea las carpetas con los permisos que `teams.py` declara para cada grupo. Salvo en `REM`, cada grupo con permisos en una carpeta la gestiona: lee, escribe, elimina y comparte (máscara 31).

| Carpeta | Grupos con permisos | Paso que la crea |
|---|---|---|
| `Unidades/<nombre>`, una por cada unidad que «Equipos» declara (una instalación nueva parte con SOME, Farmacia, Dental, OIRS y Estadística-REM) | `all-staff` | «Carpetas de equipo y permisos» |
| `Protocolos y normativa` | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Dirección`, `Unidades/Subdirección` | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion` | «Carpetas de equipo y permisos» |
| `Sectores/Sector <nombre>`, una por sector de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Programas/<nombre>`, una por programa de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Recursos Humanos`, solo con la aplicación «Recursos Humanos» marcada en «Revisar» | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`, `role-recursos-humanos` | «Carpetas de equipo y permisos» |
| `REM`, la de las planillas REM, solo con la aplicación «Estadística» marcada en «Revisar» | `all-staff`, que lee; `role-jefe-some`, que lee, escribe y elimina, sin compartir | «Carpetas de equipo y permisos» |
| `Intranet`, la carpeta de las páginas de IntraVox | `all-staff`, `admin` | «Página de bienvenida» |

La gestión incluye eliminar: con solo leer y escribir, una carpeta admite agregar pero no quitar, y una subida equivocada queda para siempre; además, mover un archivo exige eliminarlo en el origen. Las carpetas de equipo guardan su propia papelera, así que lo eliminado se recupera. Los pasos retiran los permisos de cualquier otro grupo; una actualización conserva los que la administración agregó después de «Listo». La carpeta `Unidades/Recursos Humanos` recibe sus permisos solo al crearse: desde entonces, la aplicación administra sus grupos. La carpeta `REM` también los recibe solo al crearse.

### Cuentas

Las cuentas son locales de la plataforma: los pasos «Cuentas de cargo» y «Cuentas del personal» del Provisionador las crean con `occ user:add`. Las páginas de LDAP y de OpenID Connect de esta sección describen integraciones que la instalación no configura.

- **Cuentas de cargo.** El paso «Cuentas de cargo» crea una cuenta por puesto: `director`, `subdirector`, una jefatura por cada unidad que «Equipos» declara (`jefe.some`, `jefe.farmacia` y `jefe.<unidad>`, como `jefe.dental`, para el resto), una por sector (`jefe.<sector>`, como `jefe.norte`) y una por programa (`jefe.<programa>`). Cada una entra a su cargo, a `cat-jefaturas` y a `all-staff`, y la jefatura de un sector o de una unidad también a su grupo de equipo. `director` y `subdirector` administran `all-staff`; la jefatura de un sector o de una unidad, solo su grupo de equipo; la de un programa, ningún grupo.
- **Personas.** La planilla del personal tiene siete columnas: «Usuario», «Nombre», «Apellidos», «Correo», «Cargo», «Sector o unidad» y «Primer administrador». No lleva contraseñas. «Cargo» queda vacío o nombra uno de los cargos compartidos, y «Sector o unidad» queda vacío o nombra un sector o una unidad de «Equipos»; el paso «Cuentas del personal» pone la cuenta en `all-staff`, en el cargo y su categoría, y en el grupo de equipo. Exactamente una persona lleva «sí» en «Primer administrador», y esa persona entra al grupo `admin`. Los programas no van en la planilla.
- **Credenciales.** La instalación genera la primera contraseña de cada cuenta que crea y el archivo de contraseñas la guarda en `/var/lib/aps-conecta/provisionador/contrasenas.txt`, que solo `root` lee; el asistente lo entrega en «Listo». Una cuenta conserva su primera contraseña: una nueva ejecución o un nombre nuevo no la cambian. Una persona cuya cuenta ya existía conserva su contraseña y no aparece en el archivo.

La hoja «Instrucciones» de la planilla explica cada columna, con un ejemplo, y cómo completarla, guardarla y subirla.

### Preparar la planilla

En «Equipos», el botón «Descargar la planilla» del Provisionador entrega un libro de Excel hecho para el establecimiento, con las hojas «Instrucciones» y «Personal»; en «Personal», cada celda de «Cargo» ofrece la lista de los cargos; cada una de «Sector o unidad», los sectores y las unidades escritos en «Equipos» al descargarla; y cada una de «Primer administrador», «sí» o «no».

Escribir una persona por fila en la hoja «Personal», desde la fila 2, sin cambiar la primera. El usuario tiene hasta 64 letras minúsculas sin tildes, números, puntos y guiones, comienza con una letra o un número y no se repite; el correo es opcional. Con «Cargo» y «Sector o unidad» vacíos, la persona tiene igual su cuenta, en «Todo el personal». Marcar «sí» en «Primer administrador» para una sola persona; las demás llevan «no» o quedan vacías. Las contraseñas se generan durante la instalación.

Guardar el libro como Excel (.xlsx), o la hoja «Personal» como CSV delimitado por «;», y subirlo con «Subir la planilla completa». Si tiene errores, la página los nombra por línea y la planilla no carga a ninguna persona: corregirlos y subirla de nuevo.

Un usuario reservado, `admin` o el de una cuenta de cargo, es un error de su línea, que nombra la cuenta que lo reserva. Cambiar el usuario de esa persona y subir la planilla de nuevo.

(usuarios-y-grupos-cambio-de-cargo)=
### Cambio de cargo

Después de «Listo», la administración de la suite cambia a mano los grupos de quien cambió de cargo. El cargo anterior son dos grupos, el del cargo y el de su categoría, y hay que quitar los dos: la categoría tiene derechos propios. «Jefaturas», por ejemplo, abre el calendario «Ausencias del personal» de Recursos Humanos y la página de administración de «IA», donde el establecimiento usa esas aplicaciones.

1. Inicia sesión con el usuario `admin` o como primer administrador, y abre «Cuentas» en el menú de la cuenta.
2. En la fila de la persona, presiona «Editar».
3. En «Miembro de los siguientes grupos», quita el grupo del cargo anterior, como «Jefe/a de Unidad», y el de su categoría, como «Jefaturas».
4. Agrega el grupo del cargo nuevo y el de su categoría. {ref}`La planilla del personal <instalar-gestion-aio-planilla>` lista los cargos de cada una.
5. Si la persona cambió de sector o unidad, quita el grupo del equipo anterior y agrega el del nuevo.
6. Presiona «Guardar» y, cuando la suite lo pida, escribe tu contraseña.

«Todo el personal» no cambia: abre las carpetas compartidas.

### Bajas

La instalación nunca elimina una cuenta. Una persona retirada con «Retirar», en «Equipos», conserva su cuenta, sus archivos y lo que compartió, desactivada y fuera de los grupos que administra la instalación (los de `teams.py` y `admin`); lo mismo ocurre con una persona que una planilla corregida deja fuera, hasta que otra planilla la vuelva a incluir. Una planilla corregida también saca a una persona de los grupos administrados que ya no le da. Los demás grupos, y las cuentas que la instalación no creó, quedan como los tiene Nextcloud. Después de «Listo», la página de usuarios de Nextcloud administra las cuentas: una actualización no vuelve a aplicar la planilla.

### Compromisos y límites

- **Segundo factor y contraseñas.** La autenticación de dos factores con una aplicación de códigos (TOTP) está activada y no se exige. La suite no cambia la política de contraseñas de la plataforma: el servidor rechaza una contraseña filtrada, y para comprobarlo envía a haveibeenpwned.com los primeros 5 caracteres de su hash. El cambio de la contraseña inicial se pide a cada persona; el sistema no lo exige.

## Manual de la plataforma base

````{upstream} admin_manual/configuration_user/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e

- {nc-doc}`admin_manual/configuration_user/user_configuration`
- {nc-doc}`admin_manual/configuration_user/reset_admin_password`
- {nc-doc}`admin_manual/configuration_user/reset_user_password`
- {nc-doc}`admin_manual/configuration_user/user_password_policy`
- {nc-doc}`admin_manual/configuration_user/authentication`
- {nc-doc}`admin_manual/configuration_user/two_factor-auth`
- {nc-doc}`admin_manual/configuration_user/user_auth_ldap`
- {nc-doc}`admin_manual/configuration_user/user_auth_ldap_cleanup`
- {nc-doc}`admin_manual/configuration_user/user_auth_ldap_api`
- {nc-doc}`admin_manual/configuration_user/user_provisioning_api`
- {nc-doc}`admin_manual/configuration_user/profile_configuration`
- {nc-doc}`admin_manual/configuration_user/user_auth_oidc`
````

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
