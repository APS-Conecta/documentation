---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [ia]
resumen: "Contratos de ia: la aplicación «IA», que revisa documentos y escribe boletines con el modelo local; aplicación opcional de la suite."
---
# ia

## Propósito y diseño

[ia](https://github.com/APS-Conecta/ia) es la aplicación «IA»: revisa documentos y escribe boletines con el modelo local, junto al Asistente de la plataforma base, sin ser un chat. Es una aplicación Nextcloud nativa (Nextcloud 34, PHP 8.2–8.5, Vue 3) bajo AGPL-3.0-or-later. El uso diario está en {doc}`/usuario/ia` y la administración, en {doc}`/administracion/ia/ia`.

- **Un solo camino al modelo.** «IA» pide cada respuesta como una tarea `core:text2text` de TaskProcessing, que el conector estándar `integration_openai` lleva al modelo; nunca llama al servidor del modelo directamente.
- **Fuera de horario.** El trabajo desatendido corre solo en la ventana nocturna que fija la administración.

Las decisiones están en los ADR del repositorio, en `docs/adr/`:

| ADR | Decisión |
|---|---|
| 0001 | El modelo lee lo que puede abrir la persona para la que trabaja, incluidas las aplicaciones con datos de pacientes, con los permisos de la plataforma comprobados en vivo y sin registro de lo leído; la única excepción es la carpeta Recursos Humanos, que «IA» nunca lee |
| 0002 | Las ediciones se publican sin aprobación: llegan a sus lectores apenas termina su trabajo fuera de horario, marcadas como escritas por IA, y cualquier editor de su grupo las corrige o las retira después |
| 0003 | Las actas viven dentro de «IA»: «Escriba Virtual» es una sección de «IA», no una aplicación propia |
| 0004 | Cada acta se escribe una sola vez, como ODT en el destino del Secretario de actas, y se corrige en ese archivo: «IA» nunca lo reescribe, y **Rehacer acta** escribe un archivo nuevo junto a él |
| 0005 | La grabación y la transcripción se guardan como archivos en la carpeta personal de la cuenta de grabaciones, no en la base de datos, y el respaldo nocturno de la suite salta esa carpeta; lo que pasa por la base de datos lo detalla {doc}`/administracion/ia/escriba-virtual` |
| 0006 | «IA» es la sede de la IA de la suite: una función de IA nueva es una sección de «IA» y reutiliza su acceso al modelo, su motor de trabajos y sus reintentos, la ventana fuera de horario, las entradas de «Estado» y el trabajo de retención; una aplicación que solo necesita una respuesta breve la pide a la IA de la plataforma sin depender de «IA»; el instalador mantiene el servidor del modelo, el modelo fijado y el contenedor del modelo de voz; y el Buscador Documental sigue como producto aparte, fuera de la suite |

El vocabulario está en el `CONTEXT.md` del repositorio y la API OCS, en su `openapi.json`, generado desde el controlador.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/ia.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/ia>
```

## Deuda técnica y límites

- **Opcional.** El asistente de instalación la ofrece desactivada por omisión; su primera versión publicada es la v0.1.0 y los cambios visibles de cada versión se registran en {doc}`/proyecto/novedades/ia`.
- **Sin escaneos.** Lee PDF con texto, DOCX, ODT, TXT y MD; un PDF escaneado no se lee y «Documentos» lo muestra «Escaneado, sin texto».
- **Dos costuras de prueba.** Su batería de integración llega a la aplicación solo por su API OCS y `occ`; la de navegador maneja la página de «IA» en un Chromium sin interfaz (Playwright), con una reunión sintética como micrófono. Ambas corren contra una instancia desechable con el modelo y el modelo de voz reales, y comprueban lo que no depende de la redacción de ninguno de los dos modelos.
