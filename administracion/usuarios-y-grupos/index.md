---
tipo: explicacion
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio, IntraVox]
resumen: "Cuentas y grupos de la plataforma base y el modelo de APS Conecta Gestión: el grupo como única llave, cargos, carpetas de equipo y la planilla de personal."
---
# Usuarios y grupos

## Resumen

Esta sección reúne, para quienes administran el servidor, las páginas de la plataforma base sobre cuentas y acceso: la gestión de usuarios, las contraseñas, la autenticación de dos factores, LDAP, OpenID Connect, los perfiles y la API de aprovisionamiento. La sección «En APS Conecta Gestión», al final, describe el modelo de acceso que provisiona la suite y el ciclo de vida de sus cuentas.

## En APS Conecta Gestión

La autorización de la suite es solo por grupos. Toda concesión toma un id de grupo y nada más —el acceso a una carpeta, a una aplicación o la pertenencia de una persona—, así que lo que alcanza una cuenta se responde entero con los grupos a los que pertenece. De ahí la regla de la suite: conceder en el grupo más amplio que siga siendo correcto, para que un cargo nuevo herede las concesiones existentes sin editar ninguna.

### El registro de grupos

El paso «Grupos y equipos» del Provisionador crea los grupos con identificadores estables y nombres mostrados en español, y las concesiones nombran siempre el id. La lista de cargos compartidos, con la categoría de cada uno, vive solo en `aps/provisionador/teams.py` de gestion-aio.

| Grupo | Id | Quién lo integra | Quién lo declara |
|---|---|---|---|
| Todo el personal | `all-staff` | Cada cuenta de cargo y la cuenta de cada persona de la planilla del personal, salvo la de una persona retirada con «Retirar» | El paso «Grupos y equipos» |
| Personal fuera del equipo directivo | `staff-recovery` | Toda cuenta del personal fuera del equipo directivo (`role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`); las jefaturas restablecen sus contraseñas | El paso «Grupos y equipos» |
| Categorías | `cat-jefaturas`, `cat-clinicos`, `cat-tecnicos`, `cat-administrativos` | Quien ocupa un cargo, según la categoría del cargo | El paso «Grupos y equipos» |
| Cargos compartidos | Grupos `role-*` | Quien ocupa el cargo | El paso «Grupos y equipos» |
| Administración | `admin` | El usuario `admin`, administrador de la suite, y la persona marcada con «sí» en la columna «Primer administrador» de la planilla del personal | AIO, cuya primera instalación de la plataforma crea el grupo con el administrador de la suite |

- **Los grupos no se anidan.** Un cargo no concede nada por «pertenecer» a una categoría: la cuenta que ocupa el cargo entra también a su categoría, y `teams.py` declara cuál.
- **Las categorías son fijas.** `teams.py` declara las cuatro, y un centro no las define.

### Carpetas de equipo y permisos

Los documentos del centro viven en carpetas de equipo (Group Folders). Estas carpetas no se anidan, así que los nombres de montaje con barra —`Unidades/…`, `Sectores/…`, `Programas/…`— dan el aspecto de árbol: cada unidad, sector y programa es su propia carpeta.

El paso «Carpetas de equipo y permisos» del Provisionador crea las carpetas con los permisos que `teams.py` declara para cada grupo. Cada grupo con permisos en una carpeta la gestiona: lee, escribe, elimina y comparte (máscara 31).

| Carpeta | Grupos con permisos | Paso que la crea |
|---|---|---|
| `Unidades/<nombre>`, una por cada unidad que «Equipos» declara (una instalación nueva parte con SOME, Farmacia, Dental, OIRS y Estadística-REM) | `all-staff` | «Carpetas de equipo y permisos» |
| `Protocolos y normativa` | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Dirección`, `Unidades/Subdirección` | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion` | «Carpetas de equipo y permisos» |
| `Sectores/Sector <nombre>`, una por sector de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Programas/<nombre>`, una por programa de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Recursos Humanos`, solo con la aplicación «Recursos Humanos» marcada en «Revisar» | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`, `role-recursos-humanos` | «Carpetas de equipo y permisos» |
| `Intranet`, la carpeta de las páginas de IntraVox | `all-staff`, `admin` | «Página de bienvenida» |

La gestión incluye eliminar: con solo leer y escribir, una carpeta admite agregar pero no quitar, y una subida equivocada queda para siempre; además, mover un archivo exige eliminarlo en el origen. Las carpetas de equipo guardan su propia papelera, así que lo eliminado se recupera. Los pasos retiran los permisos de cualquier otro grupo; una actualización conserva los que la administración agregó después de «Listo». La carpeta `Unidades/Recursos Humanos` recibe sus permisos solo al crearse: desde entonces, la aplicación administra sus grupos.

### Cuentas

Las cuentas son locales de la plataforma: los pasos «Cuentas de cargo» y «Cuentas del personal» del Provisionador las crean con `occ user:add`. Las páginas de LDAP y de OpenID Connect de esta sección describen integraciones que la instalación no configura.

- **Cuentas de cargo.** El paso «Cuentas de cargo» crea una cuenta por puesto: `director`, `subdirector`, una jefatura por cada unidad que «Equipos» declara (`jefe.some`, `jefe.farmacia` y `jefe.<unidad>`, como `jefe.dental`, para el resto), una por sector (`jefe.<sector>`, como `jefe.norte`) y una por programa (`jefe.<programa>`). Cada una entra a su cargo, a `cat-jefaturas` y a `all-staff`, y la que queda fuera del equipo directivo también a `staff-recovery`.
- **Personas.** La planilla del personal tiene seis columnas: «Usuario», «Nombre», «Apellidos», «Correo», «Cargo» y «Primer administrador». No lleva contraseñas. «Cargo» queda vacío o nombra uno de los cargos compartidos; el paso «Cuentas del personal» pone la cuenta en `all-staff`, fuera del equipo directivo también en `staff-recovery`, y en el cargo y su categoría. Exactamente una persona lleva «sí» en «Primer administrador», y esa persona entra al grupo `admin`. Los sectores y los programas no van en la planilla: un equipo es una carpeta compartida sin lista de miembros.
- **Credenciales.** La instalación genera la primera contraseña de cada cuenta que crea y el archivo de contraseñas la guarda en `/var/lib/aps-conecta/provisionador/contrasenas.txt`, que solo `root` lee; el asistente lo entrega en «Listo». Una cuenta conserva su primera contraseña: una nueva ejecución o un nombre nuevo no la cambian. Una persona cuya cuenta ya existía conserva su contraseña y no aparece en el archivo.

La hoja «Instrucciones» de la planilla explica cada columna, con un ejemplo, y cómo completarla, guardarla y subirla.

### Preparar la planilla

En «Equipos», el botón «Descargar la planilla» del Provisionador entrega un libro de Excel hecho para el establecimiento, con las hojas «Instrucciones» y «Personal»; en «Personal», cada celda de «Cargo» ofrece la lista de los cargos, y cada una de «Primer administrador», «sí» o «no».

Escribir una persona por fila en la hoja «Personal», desde la fila 2, sin cambiar la primera. El usuario tiene hasta 64 letras minúsculas sin tildes, números, puntos y guiones, comienza con una letra o un número y no se repite; el correo es opcional. Con «Cargo» vacío, la persona tiene igual su cuenta, en «Todo el personal». Marcar «sí» en «Primer administrador» para una sola persona; las demás llevan «no» o quedan vacías. Las contraseñas se generan durante la instalación.

Guardar el libro como Excel (.xlsx), o la hoja «Personal» como CSV delimitado por «;», y subirlo con «Subir la planilla completa». Si tiene errores, la página los nombra por línea y la planilla no carga a ninguna persona: corregirlos y subirla de nuevo.

Un usuario reservado, `admin` o el de una cuenta de cargo, es un error de su línea, que nombra la cuenta que lo reserva. Cambiar el usuario de esa persona y subir la planilla de nuevo.

### Bajas

La instalación nunca elimina una cuenta. Una persona retirada con «Retirar», en «Equipos», conserva su cuenta, sus archivos y lo que compartió, desactivada y fuera de los grupos que administra la instalación (los de `teams.py` y `admin`); lo mismo ocurre con una persona que una planilla corregida deja fuera, hasta que otra planilla la vuelva a incluir. Una planilla corregida también saca a una persona de los grupos administrados que ya no le da. Los demás grupos, y las cuentas que la instalación no creó, quedan como los tiene Nextcloud. Después de «Listo», la página de usuarios de Nextcloud administra las cuentas: una actualización no vuelve a aplicar la planilla.

### Compromisos y límites

- **Segundo factor y contraseñas.** Ningún proveedor de autenticación de dos factores está activado ni se exige, y queda diferido. De la política de contraseñas, la suite fija solo la comprobación de contraseñas filtradas, y la apaga: ningún prefijo de hash sale del servidor, a costa de que una contraseña filtrada ya no se rechace. El cambio de la contraseña inicial se pide a cada persona; el sistema no lo exige.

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
