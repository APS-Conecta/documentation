---
tipo: guia
esqueleto: plataforma
audiencia: usuario
apps: [gestion-aio, files-upload-guard, files-fulltextsearch]
resumen: "Las áreas de carpetas de equipo del establecimiento, quién lee y quién gestiona cada una, y la regla de una sola copia viva."
---
# Archivos

## Resumen

La aplicación **Archivos** guarda los documentos del establecimiento. Esta sección reúne el manual de Archivos de la plataforma base: el acceso, la gestión, la colaboración y la seguridad. La sección «En APS Conecta Gestión» describe cómo la suite organiza los documentos de un centro de salud: las áreas de carpetas de equipo, sus permisos y las convenciones de trabajo.

## En APS Conecta Gestión

{ref}`Qué cambia en APS Conecta <que-cambia-archivos>` compara este tema con {vendor}`Nextcloud`.

### Su carpeta personal

Una cuenta nueva comienza con su carpeta personal sin documentos de ejemplo. Guarda los documentos del establecimiento en las carpetas de equipo que corresponden a tus funciones.

### Cargar archivos

Puedes cargar documentos en tu sector o unidad desde el primer acceso. Los permisos de tus grupos determinan las carpetas donde puedes guardar archivos.

El antivirus analiza cada archivo que se carga y elimina el que está infectado. El análisis en segundo plano también elimina un archivo que resulte infectado más tarde. Si el antivirus no responde, la carga se rechaza: espera y repítela; si el problema continúa, contacta a la administración.

Si se rechaza una sustitución, el archivo anterior se conserva. Ante un error de carga, revisa Archivos antes de repetirla.

### Buscar en el contenido

La búsqueda de la plataforma encuentra palabras dentro de los documentos indexados. Abre la búsqueda, escribe una palabra del contenido y selecciona el documento entre los resultados. La indexación puede tardar después de una carga. Si un documento reciente todavía no aparece, espera y repite la búsqueda. Los documentos de las carpetas de equipo aparecen solo por su nombre: es una [falla conocida](https://github.com/APS-Conecta/gestion-aio/issues/282).

### Las áreas de carpetas

Los documentos del establecimiento viven en carpetas de equipo, no en la carpeta personal de cada cuenta. La suite crea esas carpetas en cinco áreas, y en una sexta, **REM**, si el establecimiento usa Estadística:

- **Protocolos y normativa**: la carpeta de los protocolos y la normativa del establecimiento, que todo el personal puede editar.
- **Intranet**: la carpeta de las páginas de «Inicio», que todo el personal puede editar.
- **Programas**: una carpeta por programa de salud, con el nombre que le da el establecimiento.
- **Unidades**: una carpeta por unidad funcional, las que el establecimiento declaró (por ejemplo SOME, Farmacia o Dental), más Dirección, Subdirección y, si el establecimiento usa Recursos Humanos, la de esa unidad.
- **Sectores**: una carpeta por sector territorial, con el nombre propio de cada sector.
- **REM**: la carpeta de las planillas REM del establecimiento.

Para abrir un documento del área:

1. Abrir la aplicación **Archivos**.
2. Abrir la carpeta del área: **Protocolos y normativa**, **Intranet**, **Programas**, **Unidades**, **Sectores** o **REM**.
3. En **Programas**, **Unidades** o **Sectores**, abrir la carpeta del programa, de la unidad o del sector.
4. Hacer clic en el documento para editarlo en el navegador, como describe {doc}`/usuario/oficina`.

### Quién lee y quién gestiona

El acceso se concede siempre a grupos, nunca a personas: cada cuenta ve las carpetas que le abren sus grupos. Gestionar una carpeta es leer, escribir, eliminar y compartir en ella.

| Carpeta | Gestión |
|---|---|
| Protocolos y normativa | Todo el personal |
| Intranet | Todo el personal y los administradores de la plataforma |
| Programas/«programa» | Todo el personal |
| Unidades/«unidad» | Todo el personal |
| Unidades/Dirección y Unidades/Subdirección | Director/a de «tipo de establecimiento», Subdirector/a Médico o Jefe Técnico y Secretario/a de Dirección |
| Unidades/Recursos Humanos | Los tres cargos anteriores y Recursos Humanos. Los grupos con vista general de esa aplicación solo la leen |
| Sectores/«sector» | Todo el personal |
| REM | Las jefaturas, Encargado/a de Estadística (REM) y quienes administran la suite escriben y eliminan en ella, sin compartirla. Todo el personal la lee |

Las carpetas de los programas, de los sectores y de las unidades que declaró el establecimiento son abiertas: trabajas en todas, cualquiera sea tu sector o unidad.

Cada sector y cada unidad que declaró el establecimiento tiene además un grupo de equipo con su nombre, como «Sector Norte» o «Farmacia», con sus personas y su jefatura. El grupo no abre carpetas: sirve para compartir un archivo con todo el equipo a la vez. Un programa no tiene grupo.

### Una sola copia viva

Estas reglas existen para que cada documento tenga una versión confiable:

- Editar el documento en su lugar, en el navegador, en vez de descargarlo, editarlo y volver a subirlo.
- No duplicar archivos con sufijos como `_final`, `_final2` o `_ESTE_SI`.
- Conservar un hito con el {doc}`historial de versiones </usuario/archivos/version-control>` o con un sufijo `vN` explícito, y borrar los borradores.
- Guardar la copia viva en la carpeta del área que le corresponde.
- Enviar el enlace al documento, no una copia del archivo.

### Nombres de archivo

Los nombres de archivo siguen el patrón `AAAA-MM-DD_area_tema_vN.ext`:

| Parte | Regla |
|---|---|
| `AAAA-MM-DD` | La fecha ISO va primero, para que los archivos se ordenen solos. |
| `area`, `tema` | En minúsculas y sin acentos. |
| `vN` | Solo cuando hace falta marcar un hito. |

Un ejemplo es `2026-07-19_protocolos_triage-urgencias_v2.docx`. El nombre no lleva espacios raros ni caracteres especiales: el título en español va en el contenido del documento.

### Archivos eliminados

Cada carpeta de equipo conserva su propia papelera, así que un archivo eliminado en ella se puede recuperar. El procedimiento está en {doc}`/usuario/archivos/deleted-file-management`.

### Límites

- Las convenciones se cumplen a mano: ningún proceso clasifica, mueve ni renombra archivos de forma automática.
- La matriz de acceso es un primer corte. La matriz validada se acuerda después con cada establecimiento.
- La plataforma es una intranet operativa, no una ficha clínica. Los registros de pacientes se llevan en la ficha clínica del establecimiento, no en estas carpetas.

## Manual de la plataforma base

````{upstream} user_manual/files/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e

- {nc-doc}`user_manual/files/accessing`
- {nc-doc}`user_manual/files/managing`
- {nc-doc}`user_manual/files/collaboration`
- {nc-doc}`user_manual/files/security`
````

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
