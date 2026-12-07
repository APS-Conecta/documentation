---
tipo: referencia
audiencia: desarrollo
apps: []
resumen: "Las catorce reglas de código de la organización: la fuente única que cita la revisión de estándares de cada pull request."
---
# Estándares de código

## Resumen

Esta página reúne las reglas de código de todos los repositorios de la organización. Es la única fuente que cita el eje de estándares de la revisión de un pull request: un hallazgo de ese eje nombra una regla de esta tabla. El `AGENTS.md` de cada repositorio enlaza esta página y nombra sus costuras de prueba, es decir, dónde vive cada prueba. Las compuertas que corre cada repositorio antes de fusionar están en {doc}`/desarrollo/calidad`.

## Tabla

| N.º | Regla |
|---|---|
| 1 | Inglés para el código, los identificadores, los comentarios, las pruebas, los commits y los pull requests; español para lo que el producto muestra a una persona; los términos del glosario conservan su grafía. |
| 2 | KISS: la solución más simple que funciona; el cambio más pequeño que corrige la causa raíz. |
| 3 | YAGNI: ninguna capa, opción ni abstracción que la incidencia no necesite. |
| 4 | DRY: el conocimiento —una regla, un hecho— se escribe una sola vez y se reutiliza la función auxiliar existente, nunca una copia paralela; dos fragmentos de código que solo se parecen no se fusionan. |
| 5 | SOLID: se aplican la S (un solo motivo de cambio por módulo) y la D (se depende de las interfaces que ofrece {vendor}`Nextcloud`, no de clases concretas); la O, la L y la I se aplican donde una aplicación tiene jerarquías propias. |
| 6 | Los nombres dicen lo que una cosa hace o contiene, con las palabras del glosario. |
| 7 | Primero la prueba, en la costura de prueba acordada del repositorio: se afirma el comportamiento, no los detalles internos; los valores esperados vienen de una fuente independiente; la corrección de un error empieza con una prueba que lo reproduce. |
| 8 | Solo componentes `Nc*` y variables del tema. |
| 9 | Ni secretos, ni datos personales, ni texto de documentos, ni la salida del modelo en los registros. |
| 10 | Los archivos generados (archivos de bloqueo, especificaciones OpenAPI) nunca se editan a mano. |
| 11 | La documentación cambia en el mismo pull request, sin lápidas ni notas de historia. |
| 12 | Los rojos de CI se corrigen; nunca se omiten ni se eximen. |
| 13 | Un estilo de código por lenguaje, el de la herramienta estándar usada tal como se distribuye: PHP, con el estándar de código de {vendor}`Nextcloud` ([`nextcloud/coding-standard`](https://github.com/nextcloud/coding-standard)) mediante [PHP-CS-Fixer](https://github.com/PHP-CS-Fixer/PHP-CS-Fixer); JavaScript y Vue, con la configuración de ESLint de {vendor}`Nextcloud` ([`@nextcloud/eslint-config`](https://github.com/nextcloud-libraries/eslint-config)); Python, con `ruff format` y `ruff check` de [Ruff](https://github.com/astral-sh/ruff), con sus valores por omisión más el orden de las importaciones; shell, con [ShellCheck](https://github.com/koalaman/shellcheck). La CI lo comprueba. Un repositorio se convierte en un solo pull request que solo cambia el formato, y `git blame` ignora su commit; se omiten el código vendorizado y las copias sincronizadas. |
| 14 | Pocas dependencias, cada una fijada (archivo de bloqueo o huella) y con una licencia compatible con la de la organización ({doc}`/desarrollo/licencias`); el pull request que agrega una dependencia la justifica. |

## Notas

El reparto entre español e inglés de la regla 1 es el de la sección «Idioma y registro» de {doc}`/desarrollo/documentation`. Los identificadores y los ejemplos de código quedan en inglés, y el texto que lee una persona, en español:

```js
import { t } from '@nextcloud/l10n'

// The label a person reads is Spanish; the code around it is English.
const submitLabel = t('farmacia', 'Guardar')
```

Una lápida es el aviso que deja en un documento algo que se quitó; la regla 11 la descarta, y el cambio queda en el historial de commits y en el registro de cambios.
