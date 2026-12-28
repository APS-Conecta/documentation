---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [totem]
perfil: Desarrolladores
version: Totem 0.7.0
resumen: "Desarrollo de Totem: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# totem

Totem gestiona los turnos de un centro: el paciente saca su turno en el tótem, la ventanilla lo llama y la pantalla de sala lo anuncia con voz en español.

## Propósito y diseño

Es una aplicación Nextcloud nativa ([ADR-0001](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0001-native-nextcloud-app.md)) para Nextcloud 34 y PHP 8.2 a 8.5, bajo AGPL-3.0-or-later. En la suite es opcional y está desactivada por omisión.

| Superficie | Ruta | Quién la usa | Código |
|---|---|---|---|
| Tótem | `/apps/totem/totem` y `/apps/totem/totem/<slug>` | Anónima, táctil | `src/totem/` |
| Pantalla de sala | `/apps/totem/display/<slug>` | Anónima | `src/display/` |
| Atender | `/apps/totem/box` | Con sesión | `src/box/` |
| Estadísticas | `/apps/totem/estadisticas` | Con sesión | `src/stats/` |
| Configuración | `/apps/totem/admin` | Con sesión | `src/admin/` |

En el servidor, `lib/Controller` recibe cada ruta de `appinfo/routes.php`, `lib/Service` aplica las reglas, `lib/Domain` guarda las que no tocan la base de datos y `lib/Db` lee y escribe. El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/totem/blob/main/CONTEXT.md): en el código hay `Servicio` y `Box`, y la pantalla muestra «Unidad» y «Ventanilla».

Antes de cambiar un área, lee su decisión:

| Si cambias | Lee |
|---|---|
| Cómo se actualiza la pantalla de sala | [ADR-0002](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0002-polling-not-sse.md) |
| Lo que puede hacer una persona anónima | [ADR-0003](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0003-public-kiosk-bounded-abuse.md) y el [modelo de amenazas](https://github.com/APS-Conecta/totem/blob/main/docs/threat-model.md) |
| Los datos que se guardan | [ADR-0004](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0004-no-patient-identification.md) |
| La voz de la pantalla | [ADR-0005](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0005-bundled-offline-tts.md) |
| La forma de las pantallas | [ADR-0006](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0006-fluid-screens.md) y las [maquetas](https://github.com/APS-Conecta/totem/tree/main/docs/mockups) |
| Las cifras de Estadísticas | [ADR-0007](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0007-statistics-are-counts-of-turnos.md) |
| El menú y las secciones con sesión | [ADR-0008](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0008-staff-shell.md) |
| La impresión del ticket | [ADR-0009](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0009-server-side-ticket-printing.md) |

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/totem`.

## Deuda técnica y límites

- Una instancia atiende un solo establecimiento ([ADR-0001](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0001-native-nextcloud-app.md)).
- La velocidad de la voz en el equipo de cada pantalla la mide quien lo instala ([ADR-0005](https://github.com/APS-Conecta/totem/blob/main/docs/adr/0005-bundled-offline-tts.md)).
- Comparte las reglas de texto con las demás aplicaciones propias a través de aps-common, que se copia dentro del repositorio.

Sus comandos `occ`, ajustes y rutas:

```{include} ../_generated/attach/totem.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/totem>
```

## Preparar el entorno

Necesitas Git, Docker con Compose y Node.js en una versión de `engines` en `package.json`.

1. Clona el repositorio: `git clone https://github.com/APS-Conecta/totem.git`.
2. Entra en su carpeta: `cd totem`.
3. Sigue los pasos de {doc}`/_generated/inicio-rapido/totem`, que vienen del `README`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Si cambiaste `src/`, compila los bundles: `npm run build`. Con `npm run watch` se compilan al guardar.
5. Si cambiaste `appinfo/info.xml`, `appinfo/routes.php` o una migración, recarga la aplicación en la instancia: `make instance-reload`.
6. Si agregaste una ruta, anótala en la lista de `tests/unit/Controller/SurfaceTest.php` que dice quién la puede usar.
7. Corrige el estilo: `make format`.
8. Anota el cambio en `CHANGELOG.md`, bajo `[Unreleased]`.

Tres partes del repositorio se generan y se cambian solo con su orden:

| Archivos | Orden |
|---|---|
| `vendor/aps/common/src/`, `src/aps/` y `tests/stubs/OC/Hooks/Emitter.php`, copias de aps-common | `make aps-sync` |
| `js/tts/`, la voz incluida (unos 160 MB) | `make tts-assets` |
| `js/totem-*.js`, los bundles, que no se versionan | `npm run build` |

Los textos que lee una persona se escriben en español y en «tú», directamente en el código, sin `t()` ni `$l->t()`. Una sección nueva de la interfaz con sesión es una línea en `src/staff/sections.js` y su componente. Los colores y las fuentes son los del tema.

## Probar

El comportamiento del servidor se prueba en `tests/integration/`, contra la instancia; el de la interfaz, en `e2e/`, con Playwright.

1. Corre el estilo y las pruebas unitarias de PHP: `make test`.
2. Corre las pruebas del frontend: `npm test`. Para un solo archivo: `npx vitest run src/box/BoxView.test.js`.
3. Levanta la instancia: `make instance-up`.
4. Corre la integración: `make test-integration`.
5. Compila los bundles que sirve la instancia: `npm run build`.
6. Corre las pruebas e2e: `make e2e`. Para un solo archivo: `npx playwright test e2e/staff.spec.js`.
7. Elimina la instancia y sus datos: `make instance-clean`.

Cada pull request repite estas suites y la comprobación de estilo en [`ci.yml`](https://github.com/APS-Conecta/totem/blob/main/.github/workflows/ci.yml). Las reglas para agentes, el uso del «tú» y los indicadores de carga se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/totem/blob/main/.github/workflows/aps-agent-rules.yml), [`aps-voice-check.yml`](https://github.com/APS-Conecta/totem/blob/main/.github/workflows/aps-voice-check.yml) y [`aps-loading-check.yml`](https://github.com/APS-Conecta/totem/blob/main/.github/workflows/aps-loading-check.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/totem#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Mueve las entradas de `[Unreleased]` de `CHANGELOG.md` a la sección de la versión nueva.
2. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla.
3. Sube la versión de `package.json` y `package-lock.json`: `npm version --no-git-tag-version <versión>`.
4. Escribe la misma versión en `appinfo/info.xml`.
5. Fusiona el pull request con esos cambios.
6. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
7. Crea la etiqueta: `git tag v<versión>`.
8. Súbela: `git push origin v<versión>`.
9. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
10. Comprueba los archivos publicados: `gh release view -R APS-Conecta/totem`. Son `totem.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.

## Corregir una falla

1. Reproduce la falla en la instancia desechable.
2. Lee el registro de la instancia: `make instance-log`.
3. Escribe una prueba que falle por esa causa, en `tests/integration/` si es del servidor o en `e2e/` si es de la interfaz.
4. Corrige la causa.
5. Corre todas las suites de «Probar».
6. Anota la corrección en `CHANGELOG.md`, bajo `[Unreleased]`.
7. Abre un pull request que cierre la incidencia.

Para consultar la instancia con `occ`, usa `make instance-occ CMD="app:list"`. Si la instancia quedó en mal estado, elimínala con `make instance-clean` y levántala otra vez.
