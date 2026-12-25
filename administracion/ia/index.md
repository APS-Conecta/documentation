---
tipo: referencia
esqueleto: plataforma
audiencia: administracion
apps: [gestion-aio]
resumen: "Índice de la IA de la plataforma base: visión general, asistente, apps de IA locales, IA como servicio, diagnóstico y cumplimiento de la Ley de IA de la UE."
---
# Inteligencia artificial

## Resumen

Esta sección reúne, para quienes administran el servidor, las páginas sobre las funciones de inteligencia artificial de la plataforma base: la visión general, el asistente, las apps que ejecutan modelos de IA en el propio servidor, la IA como servicio, el diagnóstico y el cumplimiento de la Ley de IA de la UE. En APS Conecta Gestión esto difiere, como indica el aviso al inicio del texto traducido.

## En APS Conecta Gestión

{ref}`Qué cambia en APS Conecta <que-cambia-aplicaciones>` compara este tema con {vendor}`Nextcloud`.

APS Conecta Gestión no instala el Asistente: la app `assistant` no está en el manifiesto de la suite (`aps/provisionador/apps.json`, en gestion-aio). Su inteligencia artificial es opcional y viene desactivada por omisión: la opción [«IA»](#instalar-gestion-aio-ia-local) del asistente de instalación corre el modelo en el servidor del establecimiento y apunta a él el conector `integration_openai` de la plataforma, y la aplicación {doc}`ia` revisa documentos y escribe boletines con ese modelo. Las aplicaciones de IA que corren como aplicaciones externas (ExApps) necesitan además un daemon de despliegue de AppAPI, y el Provisionador de gestion-aio no registra ninguno. Lo que ve cada persona usuaria está en {doc}`/usuario/asistente-ia`.

## Manual de la plataforma base

````{upstream} admin_manual/ai/index.rst@3ad91587229242efe4502ce61aed9c0f1154bd5e
:difiere: administracion/ia/index

- {nc-doc}`admin_manual/ai/overview`
- {nc-doc}`admin_manual/ai/app_assistant`
- {nc-doc}`admin_manual/ai/app_translate2`
- {nc-doc}`admin_manual/ai/app_llm2`
- {nc-doc}`admin_manual/ai/app_stt_whisper2`
- {nc-doc}`admin_manual/ai/app_text2image_stablediffusion2`
- {nc-doc}`admin_manual/ai/app_recognize`
- {nc-doc}`admin_manual/ai/app_context_chat`
- {nc-doc}`admin_manual/ai/app_summary_bot`
- {nc-doc}`admin_manual/ai/app_text2speech_kokoro`
- {nc-doc}`admin_manual/ai/app_live_transcription`
- {nc-doc}`admin_manual/ai/ai_as_a_service`
- {nc-doc}`admin_manual/ai/insight_and_debugging`
- {nc-doc}`admin_manual/ai/eu_ai_act`
````

```{toctree}
:maxdepth: 1
:glob:

*
*/index
```
