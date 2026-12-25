---
tipo: referencia
audiencia: proyecto
apps: [farmacia]
resumen: "Cambios de farmacia visibles para usuarios y administradores, agrupados por versión."
---
# Novedades de farmacia

## Resumen

Esta página registra los cambios de farmacia que ve una persona usuaria o administradora, agrupados por versión. Los cambios internos no figuran. Los cambios aún no publicados aparecen como «Próxima versión». El historial anterior a la última versión publicada antes del 9 de octubre de 2026 está en el registro de cambios del repositorio, en inglés.

## Tabla

| Versión | Fecha | Cambio |
|---|---|---|
| 0.17.1 | 2026-12-25 | «Guardar» ya no pisa el cambio de otra persona: si el medicamento cambió después de abrir el formulario, no se guarda nada, el formulario lo dice y conserva lo que escribiste. |
| 0.17.1 | 2026-12-25 | Una edición guardada mientras se aplica o se deshace una planilla ya no se pierde. Si la planilla retira ese medicamento, la edición se rechaza. |
| 0.17.1 | 2026-12-25 | «Deshacer» un lote respeta un medicamento que alguien editó en el mismo segundo en que se aplicó. En los lotes aplicados antes de esta versión, una edición anterior a la actualización todavía se reconoce por su hora. |
| 0.17.1 | 2026-12-25 | «Actualizado el … por …» nombra siempre a quien guardó el último cambio, también si tuvo que esperar a que terminara una importación. |
| 0.17.1 | 2026-12-25 | Los nombres largos de categorías, niveles de lactancia y canales de abastece se leen completos. |
| 0.17.1 | 2026-12-25 | Para scripts: `?search=` busca `%`, `_` y `?` tal como se escriben, y responde 400 a un texto que no es UTF-8. |
| 0.17.0 | 2026-12-24 | **Antes de actualizar:** la etiqueta de auditoría en `nextcloud.log` pasa de `HIPAA_AUDIT` a `FARMACIA_AUDIT`: una búsqueda o una alerta debe buscar las dos. |
| 0.17.0 | 2026-12-24 | **Antes de actualizar:** una revisión de importación abierta en el navegador durante la actualización se recarga: sin recargar, «Aplicar» no aplica nada si el lote cambia o restaura un medicamento. Después se abre el lote desde «Lotes recientes» y se marca de nuevo. |
| 0.17.0 | 2026-12-24 | **Antes de actualizar:** para scripts: `POST /import/{id}/apply` no aplica nada cuando el lote cambia o restaura un medicamento y `marks` no devuelve el `mark` que la revisión entregó con esa fila. `occ farmacia:import --apply` no lo necesita. |
| 0.17.0 | 2026-12-24 | «Aplicar» ya no sobrescribe un medicamento de «Cambian» que alguien editó después de la revisión: no aplica nada, dice cuál y vuelve a mostrar su antes → después. |
| 0.17.0 | 2026-12-24 | Cada fila de «Están retirados» muestra lo que «Restaurar» cambiaría, o dice que no cambia nada, y «Aplicar» tampoco sobrescribe un medicamento marcado que cambió después de la revisión. |
| 0.17.0 | 2026-12-24 | Un formulario abierto cuando se aplica o se deshace un lote toma los valores guardados en los campos que no se editaron, así «Guardar» no revierte la importación; si la lista no se puede volver a leer y se cancela la recarga, la aplicación pide recargar la página. |
| 0.16.0 | 2026-12-23 | **Antes de actualizar:** la actualización (`occ upgrade`) cambia la base de datos: agrega los niveles de lactancia («Evitar», «Precaución» y «Compatible») y las columnas de las notas. Cada medicamento existente muestra «Lactancia» como «Sin dato» hasta que farmacia lo complete. |
| 0.16.0 | 2026-12-23 | **Antes de actualizar:** aplicar un lote ya no espera que se resuelvan todos los problemas: las filas con problemas quedan fuera y las demás entran, en la pantalla y con `occ farmacia:import --apply`. |
| 0.16.0 | 2026-12-23 | Cada medicamento admite un nivel de lactancia y una nota, y una nota de embarazo; la lista gana la columna y el filtro «Lactancia», y farmacia mantiene los niveles en «Niveles de lactancia». |
| 0.16.0 | 2026-12-23 | Importar es una página: muestra lo que cambia, permite corregir una fila en el momento y marcar qué retirar o restaurar, y «Deshacer» también revierte esas marcas. La revisión avisa de un medicamento repetido. |
| 0.16.0 | 2026-12-23 | La planilla se importa y se exporta en Excel o CSV, con una plantilla vacía para descargar y las columnas «Embarazo nota», «Lactancia» y «Lactancia nota». |
| 0.16.0 | 2026-12-23 | «Imprimir», para cualquier cuenta, muestra las hojas e imprime lo filtrado como tabla completa, tarjetas o fichas completas, en Carta u Oficio. |
| 0.16.0 | 2026-12-23 | El menú izquierdo ya no tapa el aviso de retiro: se puede presionar «Deshacer» y «Cerrar». |
| 0.16.0 | 2026-12-23 | Límites de un Excel: se lee solo la primera hoja, una celda con error (#VALUE!, #REF!…) cuenta como vacía y un valor de «Mg» como «3.125» queda por confirmar. |
| 0.15.0 | 2026-12-23 | **Antes de actualizar:** solo los grupos `role-jefe-farmacia` y `role-quimico-farmaceutico` y los administradores pueden editar y exportar. Conviene agregar a uno de esos grupos a quienes mantienen la lista; las demás cuentas, TENS de Farmacia incluidos, leen. |
| 0.15.0 | 2026-12-23 | **Antes de actualizar:** los medicamentos existentes muestran «falta la unidad» hasta que farmacia la complete en «Falta la unidad»; no se supone ni se convierte ningún valor. |
| 0.15.0 | 2026-12-23 | La lista de medicamentos se lee en una tabla o en tarjetas, con filtros desplegables en una franja superior, y una ficha de solo lectura con la seguridad primero. |
| 0.15.0 | 2026-12-23 | El menú izquierdo es de quien edita: agregar, importar, exportar, «Por completar» y «Configuración», con páginas para trazadores, categorías y canales de abastece. |
| 0.15.0 | 2026-12-23 | La concentración lleva su unidad, que también viaja en la columna «Unidad» de la planilla; la presentación sugiere las formas farmacéuticas del ISP y el formulario avisa de un medicamento repetido. |
| 0.15.0 | 2026-12-23 | «Sin disponibilidad» marca un medicamento con su fecha, y la ficha dice quién lo cambió por última vez. |
| 0.15.0 | 2026-12-23 | La búsqueda también encuentra por código, indicación y programa, y los medicamentos retirados aparecen en la búsqueda de quien edita. |
| 0.12.0 | 2026-10-24 | Las listas de GES y de restricciones de un medicamento agregan el valor escrito al presionar Enter. |
| 0.12.0 | 2026-10-24 | El campo para agregar un término del vocabulario queda vacío una vez guardado el término. |
| 0.12.0 | 2026-10-24 | La indicación del diálogo de exportación explica que la planilla es la lista de medicamentos que muestra la aplicación. |
