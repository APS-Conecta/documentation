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
- **Un grupo de equipo no abre carpetas.** Dice quién trabaja en el sector o la unidad y a quién puede dar su jefatura una contraseña temporal ({ref}`cuentas-del-personal-jefatura`). Un programa no tiene grupo: trabaja en él personal de cualquier sector o unidad.
- **Sin «Pasos de la suite», lo demás espera.** Cuando ese paso falla, las cuentas, las carpetas de equipo, la página «Inicio», la delegación de Estadística e «IA» esperan hasta que «Reintentar» lo completa.
- **El nombre de un grupo se puede cambiar.** Una actualización conserva el nombre que puso la administración, y el id sigue siendo el mismo.
- **Un grupo de la suite que se elimina vuelve.** La próxima actualización lo crea de nuevo, vacío y con el nombre que le da la suite: agrega otra vez sus cuentas.

### Carpetas de equipo y permisos

Los documentos del centro viven en carpetas de equipo (Group Folders). Estas carpetas no se anidan, así que los nombres de montaje con barra —`Unidades/…`, `Sectores/…`, `Programas/…`— dan el aspecto de árbol: cada unidad, sector y programa es su propia carpeta.

Las carpetas de los sectores, los programas y las unidades que «Equipos» declara son abiertas: todo el personal trabaja en todas, cualquiera sea su sector o unidad. El paso «Carpetas de equipo y permisos» del Provisionador crea las carpetas con los permisos que `teams.py` declara para cada grupo. Salvo en `REM` y en parte de `Intranet`, cada grupo con permisos en una carpeta la gestiona: lee, escribe, elimina y comparte (máscara 31).

| Carpeta | Grupos con permisos | Paso que la crea |
|---|---|---|
| `Unidades/<nombre>`, una por cada unidad que «Equipos» declara (una instalación nueva parte con SOME, Farmacia, Dental, OIRS y Estadística-REM) | `all-staff` | «Carpetas de equipo y permisos» |
| `Protocolos y normativa` | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Dirección`, `Unidades/Subdirección` | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion` | «Carpetas de equipo y permisos» |
| `Sectores/Sector <nombre>`, una por sector de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Programas/<nombre>`, una por programa de «Equipos» | `all-staff` | «Carpetas de equipo y permisos» |
| `Unidades/Recursos Humanos`, solo con la aplicación «Recursos Humanos» marcada en «Revisar» | `role-director-cesfam`, `role-subdirector-jefe-tecnico`, `role-secretario-direccion`, `role-recursos-humanos` | «Carpetas de equipo y permisos» |
| `REM`, la de las planillas REM, solo con la aplicación «Estadística» marcada en «Revisar» | `all-staff`, que lee; `cat-jefaturas`, `role-estadistica-rem` y `admin`, que leen, escriben y eliminan, sin compartir | «Carpetas de equipo y permisos» |
| `Intranet`, la carpeta de las páginas de IntraVox | `all-staff`, `admin`; solo `cat-jefaturas` y `admin` cambian «Inicio», el menú y los avisos del establecimiento ({ref}`qué conserva una actualización <aprovisionamiento-inicio>`) | `0019-welcome`, de la aplicación «Administración de la suite» |

La gestión incluye eliminar: con solo leer y escribir, una carpeta admite agregar pero no quitar, y una subida equivocada queda para siempre; además, mover un archivo exige eliminarlo en el origen. Las carpetas de equipo guardan su propia papelera, así que lo eliminado se recupera. Los pasos retiran los permisos de cualquier otro grupo; una actualización conserva los que la administración agregó después de «Listo». La carpeta `Unidades/Recursos Humanos` recibe sus permisos solo al crearse: desde entonces, la aplicación administra sus grupos y deja leer en ella a los que tienen la vista general. La carpeta `REM` también los recibe al crearse; en una suite instalada antes, el paso `0022-estadistica` los agrega una vez.

### Cuentas

Las cuentas son locales de la plataforma: los pasos «Cuentas de cargo» y «Cuentas del personal» del Provisionador las crean con `occ user:add`. Las páginas de LDAP y de OpenID Connect de esta sección describen integraciones que la instalación no configura.

- **Cuentas de cargo.** El paso «Cuentas de cargo» crea una cuenta por puesto: `director`, `subdirector`, una jefatura por cada unidad que «Equipos» declara (`jefe.some`, `jefe.farmacia` y `jefe.<unidad>`, como `jefe.dental`, para el resto), una por sector (`jefe.<sector>`, como `jefe.norte`) y una por programa (`jefe.<programa>`). Cada una entra a su cargo, a `cat-jefaturas` y a `all-staff`, y la jefatura de un sector o de una unidad también a su grupo de equipo. `director` y `subdirector` administran `all-staff`; la jefatura de un sector o de una unidad, solo su grupo de equipo; la de un programa, ningún grupo.
- **Personas.** El paso «Cuentas del personal» crea la cuenta de cada persona de {ref}`la planilla <usuarios-y-grupos-planilla>` y la pone en `all-staff`, en su cargo y la categoría de este, y en su grupo de equipo. El equipo directivo va {ref}`sin sector ni unidad <usuarios-y-grupos-equipo-directivo>`. La que lleva «sí» en «Primer administrador» entra además al grupo `admin`.
- **Credenciales.** La instalación genera la primera contraseña de cada cuenta que crea y el archivo de contraseñas la guarda en `/var/lib/aps-conecta/provisionador/contrasenas.txt`, que solo `root` lee; el asistente lo entrega en «Listo». Una cuenta conserva su primera contraseña: una nueva ejecución o un nombre nuevo no la cambian. Una persona cuya cuenta ya existía conserva su contraseña y no aparece en el archivo.

(usuarios-y-grupos-planilla)=
### La planilla del personal

En «Equipos», el asistente entrega un libro de Excel hecho para el establecimiento. Su hoja «Instrucciones» explica cada columna con un ejemplo, y «Personal» recibe una persona por fila, debajo de las filas grises.

:::{note}
La planilla de la versión 1.4.0 no tiene filas grises ni la columna «Sector o unidad».
:::

| Columna | Qué escribir |
|---|---|
| «Usuario» | Hasta 64 caracteres: minúsculas sin tildes, números, puntos y guiones. Comienza con una letra o un número y no se repite. |
| «Nombre» y «Apellidos» | Juntos, hasta 64 caracteres. |
| «Correo» | Opcional. |
| «Cargo» | Uno de la lista, o vacío. |
| «Sector o unidad» | Uno de la lista: donde trabaja la persona. Vacío si no trabaja en ninguno o es del equipo directivo. Los programas no aparecen. |
| «Primer administrador» | «sí» en una sola persona. |

**Las filas grises.** La hoja comienza con una fila gris por cada cuenta de cargo, con su usuario y su cargo. No se cambian. Cada puesto tiene un solo titular, su cuenta, así que ninguna persona puede llevar esos cargos: «Director/a de» más el tipo de establecimiento, como «Director/a de CESFAM», Subdirector/a Médico o Jefe Técnico, Jefe/a de Sector (Gestión MAIS), Jefe/a de SOME, Jefe/a de Farmacia (Director/a Técnico/a), Jefe/a de Unidad y Jefe/a de Programa. Quien ocupa el puesto va en su propia fila, con el cargo de su profesión.

La lista de «Cargo» ofrece los demás:

| Categoría | Cargos |
|---|---|
| Jefaturas | Médico/a Gestor/a, Jefe/a de Apoyo Clínico, Jefe/a de Servicios Generales |
| Clínicos | Médico General / de Familia, Cirujano Dentista, Químico/a Farmacéutico/a, Enfermera/o, Matrona/Matrón, Kinesiólogo/a, Psicólogo/a, Trabajador/a Social, Nutricionista, Terapeuta Ocupacional, Fonoaudiólogo/a, Tecnólogo/a Médico/a, Educador/a de Párvulos, Profesor/a de Educación Física, Gestor/a Comunitario/a, Médico/a Oftalmólogo/a |
| Técnicos | TENS – Procedimientos / Vacunatorio, TENS – Farmacia / PNAC, TONS (Técnico en Odontología), Podólogo/a, Técnico/a en Rehabilitación, Facilitador/a Intercultural, Técnico/a de Salud |
| Administrativos | Administrativo SOME, Encargado/a OIRS, Encargado/a de Estadística (REM), Conductor (Ambulancia / Traslado), Auxiliar de Servicio, Informático/a (Soporte TI), Recursos Humanos, Abastecimiento y Finanzas, Secretario/a de Dirección, Guardia de Seguridad |

(usuarios-y-grupos-equipo-directivo)=
**El equipo directivo va sin sector ni unidad.** Son quienes ocupan la dirección y la subdirección, y Secretario/a de Dirección. La jefatura de un sector o unidad administra las cuentas de su grupo, así que podría cambiar la contraseña de estas personas.

- La planilla rechaza a Secretario/a de Dirección con un sector o unidad. A quienes ocupan la dirección y la subdirección no los reconoce, porque van con el cargo de su profesión: deja tú la columna vacía.
- Quien ya estaba en un sector o unidad sigue ahí. Al instalar la suite sobre una copia restaurada, quienes administran la suite reciben la notificación «Hay personas del equipo directivo en un sector o unidad», con las que tienen un cargo directivo en la suite. Tampoco reconoce a las que van con el cargo de su profesión. Una actualización no la envía.
- En «Cuentas», la administración todavía puede agregar a una de estas personas al grupo de un sector o unidad, y nada lo impide. Desde entonces, su jefatura puede cambiarle la contraseña. {ref}`Quítale ese grupo <usuarios-y-grupos-cambio-de-cargo>` para evitarlo.

**Subirla.** Guarda el libro como Excel (.xlsx), o la hoja «Personal» como CSV delimitado por «;». Si tiene errores, el asistente los nombra por línea y no carga a nadie. Los usuarios `admin` y los de las cuentas de cargo están reservados.

**Corregirla.** Hasta «Listo», puedes subir otra planilla y presionar «Reintentar» en «Revisar». Quien ya tenía cuenta y no está en la planilla nueva queda retirado.

**Retirar a una persona.** En «Equipos», márcala, presiona «Retirar» y después «Confirmar el retiro». El primer administrador no se retira: marca antes a otra persona en la planilla.

Después de «Listo», las personas se administran en «Cuentas», como explica {doc}`cuentas-del-personal`.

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
