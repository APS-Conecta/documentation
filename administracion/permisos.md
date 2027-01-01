---
tipo: referencia
audiencia: administracion
apps: [territorio, epidemiologia, totem, farmacia, recursos-humanos, estadistica, ia, IntraVox, gestion-aio]
resumen: "Qué ve, qué edita y qué aprueba cada cargo en las aplicaciones del centro y en las carpetas compartidas."
perfil: Administradores de la suite en el establecimiento
---
# Quién puede hacer qué

## Resumen

Tu cargo decide qué ves, qué editas y qué apruebas en cada aplicación y en las carpetas compartidas.

- Cada tabla parte con lo que puede todo el personal. Si tu cargo no aparece en ella, eso es lo que puedes.
- Si estás en varias filas, tus permisos se suman.
- El cargo lo cambia la administración de la suite, como explica {ref}`usuarios-y-grupos-cambio-de-cargo`.

## Tabla

### Los cargos que pueden más

| Cargo | Dónde puede más que el resto del personal |
|---|---|
| Director/a | {ref}`Estadística <permisos-estadistica>`, {ref}`Carpetas <permisos-carpetas>`, {ref}`Recursos Humanos <permisos-recursos-humanos>` e {ref}`«IA» <permisos-ia>` |
| Subdirector/a Médico o Jefe Técnico | {ref}`Estadística <permisos-estadistica>`, {ref}`Carpetas <permisos-carpetas>`, {ref}`Recursos Humanos <permisos-recursos-humanos>` e {ref}`«IA» <permisos-ia>` |
| Secretario/a de Dirección | {ref}`Carpetas <permisos-carpetas>` e {ref}`«IA» <permisos-ia>` |
| Jefe/a de Farmacia | {ref}`Farmacia <permisos-farmacia>`, {ref}`Estadística <permisos-estadistica>`, {ref}`Carpetas <permisos-carpetas>`, {ref}`Recursos Humanos <permisos-recursos-humanos>` e {ref}`«IA» <permisos-ia>` |
| Las demás jefaturas: Jefe/a de SOME, de Sector, de Unidad, de Programa, de Apoyo Clínico y de Servicios Generales, y Médico/a Gestor/a | {ref}`Estadística <permisos-estadistica>`, {ref}`Carpetas <permisos-carpetas>`, {ref}`Recursos Humanos <permisos-recursos-humanos>` e {ref}`«IA» <permisos-ia>` |
| Encargado/a de Estadística (REM) | {ref}`Estadística <permisos-estadistica>` y {ref}`Carpetas <permisos-carpetas>` |
| Químico/a Farmacéutico/a | {ref}`Farmacia <permisos-farmacia>` |
| Recursos Humanos | {ref}`Recursos Humanos <permisos-recursos-humanos>` y {ref}`Carpetas <permisos-carpetas>` |
| Los demás cargos clínicos, técnicos y administrativos, y quien no tiene cargo | Lo mismo que todo el personal |

En las tablas que siguen, «Jefaturas» son Director/a, Subdirector/a, Médico/a Gestor/a y cada cargo que empieza con «Jefe/a».

(permisos-carpetas)=
### Carpetas compartidas

| Carpeta | Quién la ve | Quién la edita |
|---|---|---|
| Sectores, Programas, Unidades, Protocolos y normativa, e Intranet | Todo el personal | Todo el personal |
| Dirección y Subdirección, dentro de Unidades | Director/a, Subdirector/a y Secretario/a de Dirección | Los mismos |
| Recursos Humanos, dentro de Unidades | Director/a, Subdirector/a, Secretario/a de Dirección, Recursos Humanos y los grupos con vista general | Los mismos, salvo los grupos con vista general |
| REM | Todo el personal | Jefaturas, Encargado/a de Estadística (REM), quien administra la suite y los grupos elegidos en Estadística |

Editar una carpeta es crear, cambiar, eliminar y compartir lo que contiene; en REM, todo menos compartir.
La carpeta Recursos Humanos guarda una copia de los saldos y las solicitudes de todo el personal.
{doc}`/administracion/usuarios-y-grupos/index` detalla los permisos de cada carpeta.

(permisos-farmacia)=
### Farmacia

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | La lista y la ficha de cada medicamento | Nada |
| Jefe/a de Farmacia, Químico/a Farmacéutico/a y quien administra la suite | También los retirados y lo que se importó | Todo: agrega, edita, retira, importa, exporta y cambia los ajustes |

Los TENS de Farmacia están en la primera fila.

(permisos-territorio)=
### Territorio

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Todo el mapa, con los datos de contacto y el historial | Agrega, edita y retira registros, cambia las categorías, importa y exporta |
| Quien administra la suite | También quién exportó datos de contacto | También la comuna |

(permisos-epidemiologia)=
### Epidemiología

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Las alertas y los informes | Nada: vienen de los sitios oficiales |
| Quien administra la suite | También el aviso de una fuente que no responde | Nada más |

(permisos-totem)=
### Tótem

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Los turnos y las estadísticas | Llama turnos y cambia las unidades, las ventanillas, los tótems y las pantallas |
| Quien usa un tótem o mira una pantalla, sin cuenta | Los llamados | Saca un turno |

(permisos-estadistica)=
### Estadística

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Las metas y las planillas REM | Nada |
| Jefaturas, Encargado/a de Estadística (REM) y quien administra la suite | También los ajustes de la aplicación | Las planillas REM, los ajustes, las cifras que se cargan a mano y quién más llena las planillas |
| Los grupos elegidos en {ref}`Planillas y permisos <estadistica-planillas-y-permisos>` | Lo mismo que todo el personal | Las planillas REM |

(permisos-recursos-humanos)=
### Recursos Humanos

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Su ficha y sus solicitudes | Envía y retira sus solicitudes |
| Jefatura directa | Las fichas y solicitudes de su equipo | Pide en nombre de su equipo |
| Subrogante de una jefatura | Las fichas y solicitudes de ese equipo, mientras subroga | Nada más |
| Director/a y Subdirector/a | Las solicitudes que deciden | Nada más |
| Recursos Humanos | Todas las fichas y solicitudes | Las fichas, el registro, las licencias médicas y los ajustes; pide en nombre de cualquiera |
| Grupos con vista general | Todas las fichas y solicitudes | Nada más |
| Quien administra la suite | Lo que falta para poner en marcha la aplicación | Los grupos con vista general |

| Quién | Aprueba o rechaza |
|---|---|
| Jefatura directa | Las solicitudes de su equipo |
| Subrogante de una jefatura | Las de ese equipo, mientras subroga |
| Director/a | Las que no decide una jefatura directa |
| Subdirector/a | Las que decide el Director/a, mientras está ausente |
| Los demás, Recursos Humanos incluido | Nada |

- La jefatura directa no depende del cargo: es la persona que Recursos Humanos asigna en la ficha.
- Las jefaturas directas y sus subrogantes aprueban solo desde que Recursos Humanos registra la delegación del Director/a. Hasta entonces decide el Director/a.
- Nadie aprueba sus propias solicitudes. Las del Director/a se deciden fuera de la aplicación.
- Los grupos con vista general los elige la administración. Al instalar la suite no hay ninguno.
- Las jefaturas ven en Calendario las {ref}`ausencias del personal <recursos-humanos-ausencias>`, sin el motivo.

(permisos-ia)=
### «IA»

| Quién | Ve | Edita |
|---|---|---|
| Jefaturas, Secretario/a de Dirección y quien administra la suite | {guilabel}`Buscar en documentos` y {guilabel}`Documentos`, con los archivos que puede abrir; sus revisiones y reuniones; las revisiones automáticas de esos archivos y los boletines dirigidos a sus grupos | Pregunta, pide revisiones y graba reuniones |
| Grupos editores | También los documentos que siguen sus boletines y acciones automáticas | Los boletines y las acciones automáticas de su grupo |
| Jefaturas y quien administra la suite | También {guilabel}`Configuración` completa, con {guilabel}`Estado` | Los grupos editores, el horario, quién usa «Buscar en documentos» y «Escriba Virtual», los destinos de las actas y el tipo de un documento; termina o borra una grabación interrumpida |
| La jefatura de un equipo | | Si «IA» lee la carpeta de su equipo |
| Director/a y Subdirector/a | | Si «IA» lee cualquier carpeta de equipo, menos Recursos Humanos; quiénes usan «IA» |
| Quien administra la suite | | Quiénes usan «IA» y el modelo |
| Los demás | Nada: «IA» no está en su menú | |

- Director/a, Subdirector/a y quien administra la suite pueden {ref}`abrir «IA» a otros grupos <ia-quienes-usan>`.
- Los grupos editores los eligen las jefaturas o la administración. Al instalar la suite no hay ninguno. Sus miembros también necesitan tener «IA».
- «Buscar en documentos» y «Escriba Virtual», con que se graban las reuniones, pueden estar apagadas o limitadas a algunos grupos.

(permisos-inicio)=
### Inicio

| Quién | Ve | Edita |
|---|---|---|
| Todo el personal | Las páginas de la intranet | Crea, edita y elimina páginas, cambia el menú y comenta |
| Quien administra la suite | También los ajustes de Inicio | También los ajustes y los comentarios de otras personas, que puede eliminar |

## Notas

- Corresponde a Farmacia 0.17.1, Territorio 0.84.2, Epidemiología 0.13.1, Tótem 0.5.2, Estadística 0.7.0, Recursos Humanos 0.4.0, «IA» 0.5.0 e IntraVox 3.4.3.
- La versión 1.4.0 de la suite no trae la carpeta REM ni el permiso de las jefaturas para administrar «IA». En ella, solo los administradores de la suite configuran Estadística e «IA».
- En la versión 1.5.0 de la suite, solo Jefe/a de SOME y los grupos elegidos en Estadística llenan las planillas REM, y solo Jefe/a de SOME y quien administra la suite configuran Estadística.
- Farmacia, Tótem, Estadística, Recursos Humanos e «IA» son opcionales: están solo si tu centro las activó.
- Un administrador de la suite no ve las fichas de Recursos Humanos ni las carpetas de la dirección por serlo, pero puede dar y quitar esos permisos.
