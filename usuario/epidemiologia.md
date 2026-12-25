---
tipo: guia
audiencia: usuario
apps: [epidemiologia]
resumen: "Consultar las alertas del MINSAL, del ISP y de la OPS/OMS, el informe semanal de Circulación de Virus Respiratorios, el Tablero ETI e IRAG y EPIVIGILA."
perfil: Personal clínico y administrativo
version: Epidemiología 0.13.1
---
# Epidemiología

Epidemiología reúne las alertas que publican el MINSAL, el ISP y la OPS/OMS, el informe semanal de Circulación de Virus Respiratorios y el Tablero ETI e IRAG.
Desde ella entras también a EPIVIGILA, para la notificación obligatoria.

## Requisitos

- Una cuenta de la suite.
- Internet: las alertas se abren en el sitio oficial de quien las publica.
- Para EPIVIGILA: conexión a Red MINSAL y tu clave única.

La aplicación muestra información pública y no guarda datos de pacientes.

## Pasos

### Ver lo más nuevo

:::{figure} ../capturas/epidemiologia.png
:alt: «Inicio» con la última alerta vigente del MINSAL destacada, «También vigentes», «Lo último del ISP y la OPS/OMS» y la fila «Virus respiratorios» con siete semanas.

{guilabel}`Inicio`. Al pie de la navegación, «Última lectura» dice cuándo se leyó cada institución.
:::

1. Abre el menú de aplicaciones, arriba a la izquierda.
2. Selecciona {guilabel}`Epidemiología`. Se abre en {guilabel}`Inicio`.
3. Presiona {guilabel}`Abrir el documento` para leer la última alerta vigente del MINSAL.
4. Haz clic en el título de otra alerta para abrirla.

Cada documento se abre en una pestaña nueva.
La aplicación lee cada institución una vez por hora: lo nuevo llega en unas dos horas.
Las listas muestran las alertas que caben en la ventana: {guilabel}`Ver las … del MINSAL` y {guilabel}`Ver todas las alertas` abren la lista completa.
En un teléfono, «También vigentes» no aparece y la navegación se abre con {guilabel}`☰`.

### Buscar una alerta

:::{figure} ../capturas/epidemiologia-alertas.png
:alt: «Alertas» con el aviso «Problemas técnicos.», el cuadro «Buscar», los botones «Todas», «MINSAL», «ISP» y «OPS/OMS», los menús «Año», «Mes» y «Tipo» y la lista por mes.

{guilabel}`Alertas`, de la más nueva a la más antigua.
:::

1. Selecciona {guilabel}`Alertas`.
2. Elige una institución: {guilabel}`MINSAL`, {guilabel}`ISP` u {guilabel}`OPS/OMS`.
3. Escribe una palabra del título en {guilabel}`Buscar`, con o sin tildes.
4. Elige un {guilabel}`Año`.
5. Elige un {guilabel}`Mes`.
6. Elige un {guilabel}`Tipo`, por ejemplo {guilabel}`Retiro del mercado`. Con {guilabel}`MINSAL` este menú no aparece.
7. Presiona {guilabel}`Siguiente` para pasar de página. En un teléfono, desplaza la lista.
8. Haz clic en el título para abrir el documento.

Usa solo los filtros que necesites.
Para quitar uno, presiona la {guilabel}`×` junto a su nombre; al quitar el año se quita también el mes.
Para volver a ver todas las instituciones, presiona {guilabel}`Todas`.

| Institución | Qué contiene |
|---|---|
| MINSAL | Las alertas epidemiológicas vigentes y las del Departamento de Epidemiología. |
| ISP | Las alertas de medicamentos (ANAMED), de farmacovigilancia y de vigilancia de cosméticos. |
| OPS/OMS | Las alertas y actualizaciones epidemiológicas. |

Los títulos del ISP y de la OPS/OMS aparecen abreviados: deja el puntero sobre uno para leerlo completo.
Las alertas del MINSAL muestran solo el mes.

### Abrir un informe de virus respiratorios

:::{figure} ../capturas/epidemiologia-vigilancia.png
:alt: «Vigilancia» con las semanas 50 a 44 de «Virus respiratorios», el menú «Más semanas» y el Tablero ETI e IRAG del MINSAL.

{guilabel}`Vigilancia`, con los informes del ISP y el Tablero del MINSAL.
:::

1. Selecciona {guilabel}`Vigilancia`.
2. En «Virus respiratorios», haz clic en la semana epidemiológica. El PDF se abre en una pestaña nueva.
3. Para una semana anterior, abre {guilabel}`Más semanas`.

### Consultar el Tablero ETI e IRAG

1. Selecciona {guilabel}`Vigilancia`.
2. Espera a que cargue el Tablero; la primera vez puede tardar unos 20 segundos.
3. Presiona {guilabel}`ETI` o {guilabel}`IRAG` dentro del Tablero.
4. Elige la {guilabel}`Región` en ETI, o el hospital en {guilabel}`Centinela` en IRAG.
5. Para verlo más grande, presiona {guilabel}`Abrir en una pestaña nueva`.

### Entrar a EPIVIGILA

1. Presiona {guilabel}`Abrir EPIVIGILA`, al pie de la navegación. Se abre el sitio del MINSAL en una pestaña nueva.
2. Inicia sesión allí con tu clave única.

La clave única se escribe solo en el sitio del MINSAL.

### Encontrar una alerta desde cualquier aplicación

1. Abre la {doc}`búsqueda unificada </usuario/interfaz-web>`, en la barra superior.
2. Escribe una palabra del título.
3. En {guilabel}`Alertas epidemiológicas`, haz clic en un resultado. Se abre en la misma pestaña.

Los informes de virus respiratorios no aparecen en esta búsqueda.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| «Problemas técnicos. No hemos podido contactar con …, así que esta lista puede estar incompleta.» | Presiona {guilabel}`Ver en el sitio oficial` y revisa allí la lista. |
| «Problemas técnicos. No hemos podido contactar con …. Mostramos la última copia: puede faltar lo más reciente.» | Usa la copia, y revisa lo más nuevo en {guilabel}`Ver en el sitio oficial`. |
| «Sitios oficiales:» con varios enlaces | Falta el contacto con más de una institución. En lugar de {guilabel}`Ver en el sitio oficial`, el aviso muestra un enlace con el nombre de cada una: presiona el que necesites. |
| «Depto. de Epidemiología» siempre «sin contacto» | El sitio epi.minsal.cl rechaza algunos servidores. En {guilabel}`Alertas`, revisa esa lista con {guilabel}`Ver en el sitio oficial`; las demás alertas se leen igual. Quien administra la suite encuentra más en {doc}`/administracion/epidemiologia`. |
| «sin fecha» en «Última lectura» | Vuelve a abrir la aplicación más tarde: la hora aparece con la lectura siguiente. |
| «Sin coincidencias» | Quita un filtro o cambia la palabra. |
| «Sin alertas» | Nada que corregir: la institución respondió y no tiene alertas. |
| El PDF de una alerta del MINSAL no abre | Prueba desde otra conexión: parte de los documentos está en epi.minsal.cl, que rechaza algunas redes. |
| «Tablero no disponible» | Recarga la página. |
| «No pudimos mostrar esta sección» | Recarga la página. |
| EPIVIGILA no abre | Comprueba que estás en Red MINSAL. Si no puedes entrar, notifica a la SEREMI. |
