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
- **Como la persona.** El modelo lee lo que puede abrir la persona para la que trabaja, comprobado en vivo, sin registro de lo leído (ADR 0001 del repositorio).
- **Sin aprobación.** Las ediciones se publican completas y marcadas como escritas por IA; los editores las corrigen o las retiran (ADR 0002 del repositorio).
- **Fuera de horario.** El trabajo desatendido corre solo en la ventana nocturna que fija la administración.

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
