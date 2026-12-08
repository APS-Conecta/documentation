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

## En APS Conecta Gestión

La autorización de la suite es solo por grupos. Toda concesión toma un id de grupo y nada más —el acceso a una carpeta, a una aplicación o la pertenencia de una persona—, así que lo que alcanza una cuenta se responde entero con los grupos a los que pertenece. De ahí la regla de la suite: conceder en el grupo más amplio que siga siendo correcto, para que un cargo nuevo herede las concesiones existentes sin editar ninguna.

### El registro de grupos

El paso «Grupos y equipos» del Provisionador crea los grupos con identificadores estables y nombres mostrados en español, y las concesiones nombran siempre el id. La lista de cargos compartidos, con la categoría de cada uno, vive solo en `aps/provisionador/teams.py` de gestion-aio.

| Grupo | Id | Quién lo integra | Quién lo declara |
|---|---|---|---|
| Todo el personal | `all-staff` | Toda cuenta | El paso «Grupos y equipos» |
| Personal fuera del equipo directivo | `staff-recovery` | Toda cuenta del personal fuera del equipo directivo (`role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`); las jefaturas restablecen sus contraseñas | El paso «Grupos y equipos» |
| Categorías | `cat-jefaturas`, `cat-clinicos`, `cat-tecnicos`, `cat-administrativos` | Quien ocupa un cargo, según la categoría del cargo | El paso «Grupos y equipos» |
| Cargos compartidos | Grupos `role-*` | Quien ocupa el cargo | El paso «Grupos y equipos» |
| Administración | `admin` | La persona marcada con «sí» en la columna «Primer administrador» de la planilla del personal | El asistente de AIO |

- **Los grupos no se anidan.** Un cargo no concede nada por «pertenecer» a una categoría: la cuenta que ocupa el cargo entra también a su categoría, y `teams.py` declara cuál.
- **Las categorías son fijas.** `teams.py` declara las cuatro, y un centro no las define.

### Carpetas de equipo y permisos

Los documentos del centro viven en carpetas de equipo (Group Folders). Estas carpetas no se anidan, así que los nombres de montaje con barra —`Unidades/…`, `Sectores/…`, `Programas/…`— dan el aspecto de árbol: cada unidad, sector y programa es su propia carpeta.

El paso «Carpetas de equipo y permisos» del Provisionador crea las carpetas con los permisos que `teams.py` declara para cada grupo. Cada grupo con permisos en una carpeta la gestiona: lee, escribe, elimina y comparte (máscara 31).

| Carpeta | Grupos con permisos | Paso que la crea |
|---|---|---|
| `Unidades/SOME`, `Unidades/Farmacia`, `Unidades/Dental`, `Unidades/OIRS`, `Unidades/Estadística-REM` | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Dirección`, `Unidades/Subdirección` | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion` | «Carpetas de equipo y permisos» |
| `Sectores/Sector <nombre>`, una por sector de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Programas/<nombre>`, una por programa de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Recursos Humanos`, solo con la aplicación «Recursos Humanos» marcada en «Revisar» | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`, `role-recursos-humanos` | «Carpetas de equipo y permisos» |
| `Intranet`, la carpeta de las páginas de IntraVox | `all-staff`, `admin` | «Página de bienvenida» |

La gestión incluye eliminar: con solo leer y escribir, una carpeta admite agregar pero no quitar, y una subida equivocada queda para siempre; además, mover un archivo exige eliminarlo en el origen. Las carpetas de equipo guardan su propia papelera, así que lo eliminado se recupera. Los pasos retiran los permisos de cualquier otro grupo; una actualización conserva los que la administración agregó después de «Listo». La carpeta `Unidades/Recursos Humanos` recibe sus permisos solo al crearse: desde entonces, la aplicación administra sus grupos.

### Cuentas

Las cuentas son locales de la plataforma: la provisión las crea con `occ user:add`. Las páginas de LDAP y de OpenID Connect de esta sección describen integraciones que la provisión no configura.

- **Cuentas de cargo.** La provisión crea una cuenta por puesto: `director`, `subdirector`, `jefe.farmacia`, `jefe.some`, un jefe por sector (`jefe.<sector>`) y uno por cada cargo propio de la categoría `cat-jefaturas`. Cada una entra a su cargo, a `cat-jefaturas` y a `all-staff`, y la de un jefe de sector también a su equipo de sector.
- **Personas.** La planilla de personal es un archivo UTF-8 con seis columnas separadas por punto y coma: `usuario;nombre;apellidos;correo;grupos;primer_admin`. No lleva contraseñas. La columna `grupos` nombra los sectores, programas y cargos; `all-staff` y la categoría de cada cargo se agregan solos. Exactamente una fila lleva `sí` en `primer_admin`, y esa persona entra al grupo `admin`, que no se escribe en `grupos`. Los cargos no van en la planilla: sus cuentas ya existen.
- **Credenciales.** La provisión genera cada contraseña y la sella en `/opt/aps-conecta/credentials.txt`, con permiso 0600: una fila por persona y una por cuenta de cargo. El sellado es acumulativo: un usuario sellado conserva su contraseña para siempre, y uno que sale de la planilla y vuelve encuentra su fila intacta. El archivo se conserva, porque la re-provisión semanal lo lee para crear las cuentas que falten.

La guía clínica, en «La planilla de usuarios» y «Las credenciales», da el formato completo y el ritual de entrega.

### Preparar la planilla

Descargar la {download}`plantilla en blanco </recursos/plantilla-usuarios.csv>` y el {download}`ejemplo con datos ficticios </recursos/ejemplo-usuarios.csv>`.

Completar desde la segunda fila y conservar los seis encabezados. Usar un identificador único en minúsculas para cada persona; el correo es opcional. Separar los códigos de `grupos` con espacios y marcar exactamente un `sí` en `primer_admin`; las demás filas llevan `no`. Las contraseñas se generan durante la carga.

Guardar como CSV UTF-8 con separador `;` y cargar el archivo en «Cargar equipos y personas». Los grupos corresponden a «Grupos válidos» del establecimiento. El botón «Descargar plantilla» del Provisionador genera un ejemplo con los equipos guardados para ese centro. Sustituir los datos ficticios por las personas del establecimiento antes de cargar.

En la próxima versión, una coincidencia con una cuenta reservada muestra la fila y la lista completa del establecimiento. Corrija el identificador de la persona y repita la carga.

### Bajas

La instalación nunca elimina una cuenta. Una persona retirada con «Retirar», en «Equipos», conserva su cuenta, sus archivos y lo que compartió, desactivada y fuera de los grupos que administra la instalación (los de `teams.py` y `admin`); lo mismo ocurre con una persona que una planilla corregida deja fuera, hasta que otra planilla la vuelva a incluir. Una planilla corregida también saca a una persona de los grupos administrados que ya no le da. Los demás grupos, y las cuentas que la instalación no creó, quedan como los tiene Nextcloud. Después de «Listo», la página de usuarios de Nextcloud administra las cuentas: una actualización no vuelve a aplicar la planilla.

### Compromisos y límites

- **La actividad.** El flujo de actividad puede mostrar nombres de elementos que una regla de acceso oculta: los nombres sensibles no van en subcarpetas restringidas.
- **Segundo factor y contraseñas.** Ningún proveedor de autenticación de dos factores está activado ni se exige, y queda diferido. De la política de contraseñas, la suite fija solo la comprobación de contraseñas filtradas, y la apaga: ningún prefijo de hash sale del servidor, a costa de que una contraseña filtrada ya no se rechace. El cambio de la contraseña inicial se pide a cada persona; el sistema no lo exige.

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
