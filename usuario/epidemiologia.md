---
tipo: guia
audiencia: usuario
apps: [epidemiologia]
resumen: "Consultar las alertas del MINSAL, del ISP y de la OPS/OMS, el informe semanal de Circulación de Virus Respiratorios, el Tablero ETI e IRAG y EPIVIGILA."
---
# Epidemiología

## Objetivo

Consultar dentro de la intranet la información epidemiológica que publican el MINSAL, el ISP y la OPS/OMS: las alertas vigentes, el informe semanal de Circulación de Virus Respiratorios, el Tablero ETI e IRAG y el acceso a EPIVIGILA.

APS Conecta Gestión instala la aplicación **Epidemiología** en cada establecimiento y la ubica entre las primeras del menú de aplicaciones: una alerta que nadie ve mientras está vigente es la falla que la aplicación existe para evitar.

La aplicación lee y enlaza información pública. Guarda solo lo necesario para mostrarla, nunca datos de pacientes: los metadatos de lo que publican el MINSAL, el ISP y la OPS/OMS, como el título, el enlace y la fecha, y una copia de cada informe de Circulación de Virus Respiratorios. Cada alerta se abre en el sitio oficial de quien la publica.

## Requisitos

- Una cuenta de la plataforma: todas las pantallas de la aplicación están disponibles para cualquier persona con sesión iniciada.
- Para EPIVIGILA, una conexión a Red MINSAL y la clave única, que se escribe solo en el sitio del MINSAL.

:::{note}
Esta guía describe la versión 0.13.0 de la aplicación. En una versión anterior, el panel de navegación muestra una entrada por cada lista de alertas en vez de **Alertas** y **Vigilancia**.
:::

## Pasos

### Leer Inicio

**Inicio** reúne lo más nuevo en una sola pantalla:

- **Última alerta vigente del MINSAL**, destacada, con el mes en que se publicó.
- **También vigentes**, las demás alertas del MINSAL. En un teléfono o una ventana angosta esta lista no aparece: esas alertas están en **Alertas**.
- **Lo último del ISP y la OPS/OMS**, de la más nueva a la más antigua.
- **Virus respiratorios**, los informes de las últimas semanas.

Cada lista muestra las alertas que caben enteras en la ventana.

1. Abrir **Epidemiología** en el menú de aplicaciones. Se abre **Inicio**.
2. Hacer clic en **Abrir el documento** o en el título de una alerta para abrirla en el sitio oficial, en una pestaña nueva.
3. Hacer clic en **Ver las … del MINSAL** o en **Ver todas las alertas** para abrir la lista completa en **Alertas**.
4. Hacer clic en una semana de **Virus respiratorios** para abrir el PDF de su informe.

### Buscar en Alertas

**Alertas** reúne en una lista las alertas de las tres instituciones, de la más nueva a la más antigua y agrupadas por mes. Un documento que aparece en más de una lista, como algunas notas de farmacovigilancia del ISP, se muestra una sola vez.

| Institución | Qué contiene |
|---|---|
| **MINSAL** | Los oficios de su página de alertas vigentes y las alertas que el Departamento de Epidemiología mantiene vigentes en la suya. |
| **ISP** | Las alertas de medicamentos (ANAMED), farmacovigilancia y vigilancia de cosméticos. |
| **OPS/OMS** | Las alertas y actualizaciones epidemiológicas. |

1. Hacer clic en **Alertas** en el panel de navegación.
2. Elegir **MINSAL**, **ISP** u **OPS/OMS** para ver solo las alertas de esa institución, o **Todas**.
3. Escribir una palabra del título en **Buscar**. Las tildes no cambian el resultado.
4. Elegir un año en el menú **Año** y un mes en el menú **Mes**. El menú **Mes** ofrece solo los meses que tienen alertas.
5. Elegir una clase de alerta en el menú **Tipo**, por ejemplo **Retiro del mercado**. Con **MINSAL** elegido, este menú no aparece.
6. Pasar de página con **Siguiente** y **Anterior**. En un teléfono o una ventana angosta la lista es una sola y se desplaza.
7. Hacer clic en el título de una alerta para abrir su documento en el sitio oficial, en una pestaña nueva.
8. Quitar un filtro con el botón de cierre que aparece junto a él. Quitar el año quita también el mes.

Cada alerta muestra su fecha y la institución que la publica. Las del ISP y de la OPS/OMS llevan además una etiqueta corta, como «Retiro del mercado N° 42/26», en lugar del comienzo que se repite en sus títulos. El título completo aparece al dejar el puntero sobre él. Cuando la fuente no indica un día, como la página de alertas vigentes del MINSAL, la alerta muestra solo el mes.

### Abrir un informe de Circulación de Virus Respiratorios

1. Hacer clic en **Vigilancia** en el panel de navegación.
2. Hacer clic en la semana epidemiológica, en la fila **Virus respiratorios**. El PDF se abre en una pestaña nueva.
3. Para una semana anterior, abrir el menú **Más semanas**. Aparece cuando hay más de siete informes.

La aplicación guarda una copia de cada informe y abre esa copia. Cuando el ISP publica una versión corregida de una semana, la copia nueva reemplaza a la anterior. Si la copia no está disponible, el enlace abre la página del ISP para esa semana.

### Consultar el Tablero ETI e IRAG

1. Hacer clic en **Vigilancia** en el panel de navegación. El Tablero ETI e IRAG ocupa el resto de la pantalla.
2. Esperar a que termine de cargar: la primera vez tarda entre 15 y 20 segundos. Después queda cargado al cambiar de pantalla.
3. Elegir la región dentro del Tablero ETI e IRAG.
4. Para verlo más grande, hacer clic en **Abrir en una pestaña nueva**.

### Entrar a EPIVIGILA

1. Hacer clic en **Abrir EPIVIGILA**, al pie del panel de navegación. El sistema se abre en el sitio del MINSAL, en una pestaña nueva.
2. Iniciar sesión en el sitio del MINSAL con la clave única.

### Encontrar una alerta desde la búsqueda unificada

1. Abrir la {doc}`búsqueda unificada </usuario/interfaz-web>` desde el icono de búsqueda de la barra superior.
2. Escribir una palabra del título de la alerta. Las tildes no cambian el resultado: «sarampion» encuentra «sarampión».
3. Revisar el grupo **Alertas epidemiológicas**. Cada resultado indica qué tipo de alerta es, con la institución que la publica, y su año.
4. Hacer clic en un resultado para abrir la alerta en el sitio oficial.

La búsqueda cubre los seis sectores de alertas; los informes semanales no aparecen en ella.

## Verificación

- **Última lectura**, al pie del panel de navegación, dice cuándo se leyó cada institución. La aplicación revisa cada fuente una vez por hora, aunque nadie la abra, así que lo que publica una institución llega a **Inicio** en un plazo de unas dos horas.
- **sin contacto** señala una institución a la que la aplicación no pudo leer, entera o en parte. **sin fecha** aparece unos minutos después de una actualización, hasta la lectura siguiente.
- **Sin alertas** significa que las fuentes respondieron y no tienen alertas en este momento. **Sin coincidencias** significa que ninguna alerta coincide con los filtros elegidos.

## Problemas frecuentes

- **Aviso «Problemas técnicos.»** Nombra a quien no se pudo leer. Si dice que se muestra la última copia, puede faltar lo más reciente; si no, la lista puede estar incompleta. Hacer clic en el enlace del aviso para leer la lista en el sitio de quien la publica.
- **«Depto. de Epidemiología» aparece siempre sin contacto.** El sitio epi.minsal.cl rechaza las conexiones de un servidor instalado en un centro de datos (medido el 22 de diciembre de 2026). Las alertas de la otra página del MINSAL se leen igual. Mientras tanto, **Alertas** muestra el aviso «Problemas técnicos.» con **Todas** y con **MINSAL**. Desde una conexión residencial se leen las dos.
- **El PDF de una alerta no abre.** Cada enlace es el que publica la institución, sin cambios. Parte de los documentos del MINSAL enlazan a epi.minsal.cl, el sitio anterior del MINSAL: en septiembre de 2026 esos enlaces no abrían desde ninguna red.
- **Tablero no disponible**. Recargar la página.
- **No pudimos mostrar esta sección**. Recargar la página. Las demás secciones siguen funcionando.
- **No se puede entrar a EPIVIGILA.** Solo ingresan los establecimientos públicos con conexión a Red MINSAL. Si no es posible entrar, notificar a la SEREMI con sus propios formularios de notificación obligatoria: la aplicación no los distribuye.
