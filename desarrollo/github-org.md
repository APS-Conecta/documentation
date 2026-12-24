---
tipo: referencia
audiencia: desarrollo
apps: [.github]
resumen: "El repositorio .github: los archivos comunitarios que GitHub sirve a cada repositorio y el flujo compartido de publicación de apps; qué no se hereda."
---
# .github

## Resumen

[APS-Conecta/.github](https://github.com/APS-Conecta/.github) es el repositorio de valores por defecto de la organización. GitHub sirve su Código de conducta, su guía de contribución, su política de seguridad y sus plantillas de incidencias y de pull request a cada repositorio de APS Conecta que no tiene una copia propia, y muestra `profile/README.md` como portada de la organización.

GitHub solo sirve esos valores desde un repositorio `.github` público, así que todo lo que contiene es legible por cualquiera, aunque los repositorios a los que sirve sean privados. La postura de seguridad —escaneo de secretos, protección contra inserción y reporte privado de vulnerabilidades— es la configuración de seguridad de la organización en los ajustes de GitHub, no un archivo de este repositorio.

Además de los archivos comunitarios, el repositorio lleva el flujo de trabajo compartido con que cada aplicación de la suite publica sus versiones firmadas.

## Tabla

| Archivo | Qué hace |
|---|---|
| `profile/README.md` | Portada pública de la organización: una línea de presentación con los enlaces a la documentación, al aviso de licencias y marcas y a la política de seguridad, y un catálogo de los repositorios públicos no archivados, agrupados en Suite, Aplicaciones, Componentes de la suite, Bibliotecas y datos y Documentación. |
| `CODE_OF_CONDUCT.md` | El Código de conducta: el Contributor Covenant 2.1 en español. Un comportamiento inaceptable se reporta con «Report content» → «Report to repository admins» en el issue, el pull request o el comentario, o con «Report abuse» ante GitHub donde esa opción no aparece. |
| `CONTRIBUTING.md` | La guía breve Contribuir, que este sitio muestra en {doc}`/_generated/contribuir`. |
| `SECURITY.md` | Política de seguridad: solo la última versión publicada de cada repositorio recibe correcciones de seguridad; «Report a vulnerability» en el repositorio afectado es el único canal; no hay un plazo de respuesta comprometido; el aviso de seguridad se publica una vez publicada la versión que corrige la vulnerabilidad. |
| `.github/PULL_REQUEST_TEMPLATE.md` | Una lista de cinco comprobaciones, en inglés: el título en inglés con Conventional Commits, el issue que resuelve el pull request, la compuerta del repositorio («Inicio rápido de desarrollo» de su README) en verde o el paso que no corrió, la documentación en el mismo pull request cuando cambió un hecho, y la etiqueta `ai-assisted` con el tráiler `Co-Authored-By` en cada commit asistido. |
| `.github/ISSUE_TEMPLATE/bug.yml` | Formulario «Bug» (tipo *Bug*), en inglés: qué ocurrió y los pasos para reproducirlo. |
| `.github/ISSUE_TEMPLATE/task.yml` | Formulario «Task» (tipo *Task*), en inglés: qué hay que construir y los criterios de aceptación. |
| `LICENSE` | El texto de la GNU Affero General Public License v3.0, el mismo archivo que llevan los repositorios de código. |
| `.github/workflows/ci.yml` | La CI propia del repositorio: `shellcheck` y las autopruebas del empaquetador, de la comprobación de comunidad, de la comprobación de estilo, de las reglas compartidas de agentes (`scripts/agent-rules.sh --self-test`), de la comprobación de voz (`scripts/voice-check.sh --self-test`), de los conjuntos de reglas de la organización (`scripts/rulesets.sh --self-test`), del pipeline de agentes y de su instalador; `actionlint` y `zizmor` sobre los flujos; y una llamada de prueba a cada flujo compartido. Las reglas de la comprobación de comunidad están en el encabezado de [`scripts/community-check.sh`](https://github.com/APS-Conecta/.github/blob/main/scripts/community-check.sh). |
| `.github/workflows/agent-rules.yml` | El flujo compartido de la comprobación de las reglas de agentes: compara el bloque de `AGENTS.md` y los archivos de `docs/agents/` del repositorio con las reglas de la organización. Qué compara y cuándo falla está en el encabezado de [`scripts/agent-rules.sh`](https://github.com/APS-Conecta/.github/blob/main/scripts/agent-rules.sh). |
| `.github/workflows/voice-check.yml` | El flujo compartido de la comprobación de voz: ejecuta `scripts/voice-check.sh` sobre las rutas del repositorio que lo llama. Qué lee, qué omite y qué reporta está en el encabezado de [`scripts/voice-check.sh`](https://github.com/APS-Conecta/.github/blob/main/scripts/voice-check.sh). |
| `.github/workflows/app-release.yml` | El flujo compartido de publicación de aplicaciones: en un pull request solo construye; en una etiqueta `v*` comprueba que la etiqueta coincide con la versión declarada, empaqueta de forma determinista, firma contra la clave de aplicaciones y publica los cuatro recursos de nombre fijo, con la aprobación del entorno `release`. |
| `rulesets/` y `scripts/rulesets.sh` | Los conjuntos de reglas de la organización que exigen las comprobaciones de reglas de agentes y de voz en la rama por defecto de cada repositorio de destino. Cómo se genera y se aplica un conjunto de reglas está en el encabezado de [`scripts/rulesets.sh`](https://github.com/APS-Conecta/.github/blob/main/scripts/rulesets.sh). |
| `scripts/pack-app.sh` | El empaquetador determinista que usa el flujo: nombres ordenados, fecha de commit, propietario numérico, `gzip -n`. |

## Notas

### Herencia

- Un repositorio con su propio archivo gana: GitHub busca primero en `.github/`, luego en la raíz y luego en `docs/` del repositorio, y solo después en el repositorio de la organización.
- La carpeta `ISSUE_TEMPLATE` se hereda entera o no se hereda: un repositorio con cualquier archivo propio en ella ignora todas las plantillas de la organización.
- `CODEOWNERS`, los workflows y los hooks de git no se heredan: cada repositorio lleva su copia.
- `LICENSE` tampoco se hereda: debe existir en cada repositorio para viajar con cada clon, paquete o descarga.
