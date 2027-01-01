---
tipo: guia
audiencia: usuario
apps: [ia]
resumen: "Quién usa «IA» y cómo abrirla; revisar un documento, ver los documentos del centro y leer o preparar boletines y acciones automáticas."
perfil: Jefaturas y dirección del establecimiento
version: «IA» 0.5.0
---
# «IA»

«IA» ayuda a quienes dirigen el centro a trabajar con sus documentos. Funciona en el servidor del centro: ningún documento sale de él.

| Para | Usa |
|---|---|
| Preguntar algo que está en los documentos del centro | {doc}`Buscar en documentos <buscar-en-documentos>` |
| Encontrar los errores de un documento antes de compartirlo | {guilabel}`Revisar un documento` |
| Ver qué documentos hay y llevarlos a una planilla | {guilabel}`Documentos` |
| Saber qué cambió en los documentos que sigue tu equipo | {guilabel}`Para ti` y {guilabel}`Boletines` |
| Grabar una reunión y recibir su acta | {doc}`Escriba Virtual <escriba-virtual>` |

Lo que escribe el modelo lleva la marca «Escrito por IA» y puede estar equivocado. Compruébalo en el documento antes de actuar.

(ia-quien-la-usa)=
## Requisitos

- Tener acceso a «IA». Al instalar la suite lo tienen las jefaturas, Secretario/a de Dirección y quienes administran la suite. «Jefaturas» son Director/a, Subdirector/a, Médico/a Gestor/a y cada cargo que empieza con «Jefe/a».
- Para preparar boletines y acciones automáticas, pertenecer a un grupo editor. Los elige quien administra «IA».

El resto del personal no ve «IA» en su menú. Si abre su dirección, lee ««IA» no está abierta para ti por ahora. Pueden abrirla Dirección, Subdirección o un administrador.».
Si la necesitas, pídela a la dirección, a la subdirección o a quien administra la suite. Ellos pueden {ref}`abrirla a tu grupo <ia-quienes-usan>`.

## Pasos

### Abrir «IA»

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`IA`. Se abre en {guilabel}`Para ti`.

El menú de «IA» está a la izquierda. Arriba tiene el botón {guilabel}`Revisar un documento`. Siguen {guilabel}`Para ti`, {guilabel}`Buscar en documentos`, {guilabel}`Documentos`, {guilabel}`Boletines`, {guilabel}`Revisiones` y {guilabel}`Escriba Virtual`.
Si eres de un grupo editor, también ves {guilabel}`Acciones automáticas`, en «Para editores». Al pie está {guilabel}`Configuración`.

### Revisar un documento

Sirve para PDF con texto, DOCX, ODT, TXT y MD.

1. Presiona {guilabel}`Revisar un documento`.
2. Elige el archivo y presiona {guilabel}`Revisar`.
3. Si quieres, escribe en {guilabel}`Qué más revisar (opcional)` lo que te importa, como «Comprueba que los días de entrega no se contradigan.».
4. Presiona {guilabel}`Revisar`.
5. Espera el aviso «Revisión lista:» con el nombre del documento.

También puedes pedirla desde Archivos: abre el menú {guilabel}`⋯` del documento y elige {guilabel}`Revisar con IA`.

Un documento de hasta 10 páginas se revisa de inmediato, en unos minutos. Uno más largo espera la noche, y «IA» te lo dice.

### Leer una revisión

:::{figure} ../capturas/ia-revision.png
:alt: Una revisión de «Circular de entrega de medicamentos.docx», con los botones «Abrir el documento» y «Revisar de nuevo», la marca «Escrito por IA», cuántos hallazgos hay de cada tipo y cada hallazgo con su cita y su sugerencia.

El resultado de una revisión. El documento es inventado.
:::

1. Selecciona {guilabel}`Revisiones` y presiona la revisión.
2. Lee cada hallazgo: dice si es un «Error», algo que «Falta» o algo «Poco claro», qué parte del documento es y cómo corregirlo.
3. Presiona {guilabel}`Abrir el documento` y corrige lo que corresponda. «IA» no cambia el documento.
4. Para comprobar tus cambios, presiona {guilabel}`Revisar de nuevo`.

La revisión que pides la ves solo tú. Una automática la ve quien use «IA» y pueda abrir el archivo.

### Ver los documentos del centro

:::{figure} ../capturas/ia-documentos.png
:alt: «Documentos», con el botón «Descargar Excel», una cifra por cada tipo de documento, los filtros «Nombre», «Equipo» y «Año», y la tabla con el documento, su tipo, su equipo y su fecha.

«Documentos», con los documentos de un centro inventado.
:::

{guilabel}`Documentos` reúne los archivos de las carpetas de equipo que puedes abrir. No incluye tus archivos personales ni las carpetas protegidas.

1. Selecciona {guilabel}`Documentos`.
2. Presiona un tipo, arriba, para ver solo esos: actas, protocolos, instructivos y guías, informes, resoluciones y oficios, u otros.
3. Si quieres, busca por {guilabel}`Nombre` o elige el {guilabel}`Equipo` y el {guilabel}`Año`.
4. Presiona un documento para abrirlo. Se abre en otra pestaña.
5. Para llevarte la lista, presiona {guilabel}`Descargar Excel`. El archivo trae los documentos que dejaste a la vista con los filtros.

La lista se actualiza cada noche. Lo que «IA» todavía no lee falta en las cifras, en la lista y en el Excel, y la página no lo dice junto al número. Pasa sobre todo las primeras noches después de una actualización.
La fecha es la que dice el documento. Si no dice ninguna, es la del archivo.

{guilabel}`Documentos` está en el menú también cuando {guilabel}`Buscar en documentos` está apagada.

(ia-corregir-tipo)=
### Corregir el tipo de un documento

El tipo sale del nombre del archivo o de sus primeras líneas, y a veces está mal. Lo corrige quien administra «IA»: las jefaturas y quienes administran la suite.

1. En {guilabel}`Documentos`, busca el documento.
2. En la columna {guilabel}`Tipo`, elige el correcto.

«IA» responde «Tipo corregido. «IA» lo respeta desde ahora.» y el documento queda marcado «Corregido» para todos. Si te equivocaste, presiona {guilabel}`Deshacer`.

### Leer «Para ti»

:::{figure} ../capturas/ia-para-ti.png
:alt: «Para ti», con una reunión próxima, un protocolo por vencer y la última edición de un boletín.

«Para ti» de una persona que lee un boletín.
:::

{guilabel}`Para ti` muestra la última edición de cada boletín que lees, los protocolos de esas ediciones que vencen en 30 días y tus reuniones de los días que cubren.
Las reuniones salen de tu calendario, no del modelo.

1. Presiona un documento para leer su resumen.
2. Presiona {guilabel}`Abrir el documento` para verlo completo.

### Leer un boletín

Un boletín resume lo que cambió en las carpetas, documentos y calendarios que eligió un grupo editor. Cada edición se escribe de noche y se publica sin que nadie la apruebe antes.

:::{figure} ../capturas/ia-edicion.png
:alt: La edición de un boletín, con las marcas «Escrito por IA» y «Corregida por», su resumen, «Para ti en esta edición» y «Documentos nuevos y cambiados».

Una edición de un boletín.
:::

1. Cuando recibas el aviso «Nueva edición:», selecciona {guilabel}`Boletines` y elige el boletín.
2. Lee el resumen y presiona un documento para ver de dónde sale.
3. Para leer una anterior, elígela en {guilabel}`Edición`.

Ves una edición mientras puedas abrir todos los documentos que leyó. Si uno se elimina, aunque siga en la papelera, la edición se sigue viendo.

### Preparar un boletín

Este paso y los que siguen son para los grupos editores.

:::{figure} ../capturas/ia-boletin-fuentes.png
:alt: El panel de un boletín, con su nombre, los botones «Guardar» y «Eliminar» y las pestañas «Fuentes», «Horario», «Lectores» y «Redacción».

Las fuentes de un boletín.
:::

1. En {guilabel}`Boletines`, presiona {guilabel}`Nuevo boletín` y escribe su nombre.
2. En {guilabel}`Fuentes`, agrega carpetas, documentos o calendarios. Todo el grupo editor debe poder abrirlos.
3. En {guilabel}`Horario`, elige cada cuánto sale.
4. En {guilabel}`Lectores`, agrega los grupos que lo reciben. Debajo dice a cuántas personas llega. Solo lo leen quienes usan «IA».
5. En {guilabel}`Redacción`, elige el {guilabel}`Largo`, «Breve», «Normal» o «Detallado», y, si quieres, escribe qué destacar.
6. Presiona {guilabel}`Guardar`.

Para cambiarlo, ábrelo y presiona {guilabel}`Editar`. Una carpeta protegida no se puede agregar, y una que se protege después deja de aparecer en el boletín.

### Corregir o retirar una edición

1. Abre la edición y, junto a su título, el menú {guilabel}`⋯`.
2. Elige {guilabel}`Corregir el resumen`, cambia el texto y presiona {guilabel}`Guardar corrección`.
3. Para que nadie más la lea, elige {guilabel}`Retirar esta edición`. {guilabel}`Deshacer` la publica de nuevo.

### Revisar todo lo que llega a una carpeta

Una acción automática revisa de noche cada archivo que llega a una carpeta o cambia en ella, y avisa a quien lo puso o lo cambió.

:::{figure} ../capturas/ia-acciones-automaticas.png
:alt: «Acciones automáticas», con una acción sobre la carpeta «Borradores» y su panel abierto: nombre, grupo editor, carpeta e instrucciones.

Una acción automática.
:::

1. Selecciona {guilabel}`Acciones automáticas` y presiona {guilabel}`Nueva acción automática`.
2. Escribe su nombre.
3. Presiona {guilabel}`Elegir carpeta` y elige una que todo el grupo editor pueda abrir.
4. Si quieres, escribe en {guilabel}`Instrucciones (opcional)` qué más revisar.
5. Presiona {guilabel}`Guardar`.

### Seguir los documentos de tus boletines

1. En {guilabel}`Documentos`, presiona {guilabel}`De tus boletines y acciones`.
2. Elige {guilabel}`Nuevos y cambiados`, {guilabel}`Por vencer` o {guilabel}`Con hallazgos`.
3. Presiona un documento para ver su resumen, su última revisión y los boletines en que aparece.

## Qué datos guarda

- Las revisiones se borran a los 90 días, y las ediciones de los boletines, a los 12 meses.
- «IA» lee solo lo que tú puedes abrir, y lo comprueba cada vez.
- «IA» nunca lee la carpeta Recursos Humanos.

{ref}`Todo lo que «IA» guarda <ia-que-guarda>` está en la guía de administración.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «IA» no está en tu menú | Pídela a la dirección, a la subdirección o a quien administra la suite. |
| «Por ahora «IA» revisa archivos PDF, DOCX, ODT, TXT y MD.» | Guarda el documento en uno de esos formatos. |
| «Es un documento escaneado: «IA» todavía no lee escaneos. …» | Para una revisión, usa una versión con texto. {guilabel}`Buscar en documentos` sí lee escaneos. |
| «No se pudo leer el archivo: puede estar dañado o protegido con contraseña.» | Guarda una copia sin contraseña. |
| «La revisión falló» | Presiona {guilabel}`Revisar de nuevo` más tarde. Si se repite, avisa a quien administra «IA». |
| ««IA» no lee esto por su cuenta.» | La carpeta está protegida. {ref}`Quién la cambia <ia-carpetas>` está en la guía de administración. |
| «Esa carpeta ya tiene una acción automática.» | Cambia la acción que ya tiene. |

```{toctree}
:hidden:

Buscar en documentos <buscar-en-documentos>
Escriba Virtual <escriba-virtual>
```
