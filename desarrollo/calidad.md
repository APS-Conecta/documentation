---
tipo: guia
audiencia: desarrollo
apps: [gestion-aio, farmacia, estadistica, territorio, epidemiologia, IntraVox, aps-common, documentation]
resumen: "Las compuertas que corre cada repositorio antes de fusionar —documentación, pruebas, paquete, deriva, humo y aceptación limpia— y qué prueba cada una."
---
# Calidad

## Objetivo

Correr las compuertas de un repositorio antes de abrir un pull request y saber qué prueba cada una. La regla de la organización es correr la compuerta propia del repositorio antes del pull request; CI corre los mismos chequeos. Un paso que no se pudo correr se nombra en el pull request como no corrido, nunca como aprobado. Esta página dice qué prueba cada compuerta y deja que la compuerta imprima sus cifras.

| Compuerta | Dónde corre | Qué prueba |
|---|---|---|
| Documentación (`docs`) | Este sitio, en cada pull request y push | La estructura de cada página (`make structure`) y el barrido de secretos del rango; el idioma y el registro, en {doc}`/desarrollo/documentation` |
| Pruebas, paquete y deriva de aps-common | Cada aplicación propia | Que el código pasa sus pruebas, que la compilación produce el paquete y que las copias de aps-common están al día |
| Humo de la aplicación | farmacia y estadistica, contra una instancia desechable | El cableado real: cabeceras OCS, escrituras, rechazos, paquete y contrato |
| Compuertas estáticas de gestion-aio | Todo pull request y cada push a `main` de gestion-aio | Que el fork y la capa APS cumplen sus reglas sin levantar nada |
| Aceptación en una máquina limpia | Pull requests de gestion-aio que tocan la instalación, probados en grupo; cada noche, sobre `main`; cada compilación a pedido y cada publicación | Que el comando único instala la suite en una máquina nueva; en una publicación, también que la actualiza desde la versión anterior |
| Compilación del sitio | Este repositorio | Que el sitio compila sin advertencias, fiel a sus fuentes y con el nombre del producto |

## Requisitos

- Docker: las pruebas de PHP de las aplicaciones y su instancia de prueba corren en contenedores.
- Node.js y `npm ci` en cada aplicación; las aplicaciones usan npm, no pnpm.
- Python 3 para el verificador de documentación.
- En una aplicación propia, la copia hermana de aps-common en `../aps-common`. El clon de aps-common no necesita llave; si falla, los pasos que lo necesitan se nombran como no corridos, y ningún workflow se edita para sortearlo.

## Pasos

### En este sitio: la compuerta de documentación

1. Ejecutar la comprobación de estructura desde la raíz del sitio:

   ```bash
   make structure
   ```

2. Leer el código de salida: 0 significa sin errores.

El verificador canon de la era del gestor (repo-docs) se retiró con el corte: su motor, sus perfiles y las copias vendorizadas ya no existen en ningún repositorio. La compuerta `docs` de este sitio quedó en la estructura de cada página (`tools/check-structure.py`, con pruebas) más el barrido de secretos con gitleaks sobre el rango del pull request; el idioma y el registro de títulos y commits se fijan en {doc}`/desarrollo/documentation`, y los enlaces rotos los revisa `make linkcheck` en cada compilación completa.

### En una aplicación propia (plantilla farmacia)

1. Clonar aps-common junto al repositorio, en `../aps-common`, si falta.
2. Ejecutar el objetivo `aps-drift` del Makefile.
3. Instalar, revisar, probar y compilar el frontend:

   ```bash
   npm ci
   npm run lint-js
   npm test
   npm run build
   ```

4. Ejecutar el objetivo `test`, siempre después de `npm test`: copia en `vendor/` un archivo de `node:test` con el que `npm test` fallaría.
5. Ejecutar los objetivos `instance-up` y `smoke`, y al final `instance-clean`.
6. Ejecutar la compuerta de documentación.

| Paso | Qué prueba |
|---|---|
| `aps-drift` | Que las copias confirmadas de aps-common —`vendor/aps/common/src`, `src/aps/` y el stub de prueba— son iguales al paquete. Usa `git status --porcelain`, que también ve un renombre |
| `npm run lint-js` | ESLint sobre `src/`; la compuerta de la organización exige que cada configuración conserve `no-undef` como error y el plugin de Vue |
| `npm test` | Las pruebas del frontend con Vitest |
| `npm run build` | Que el frontend compila. En CI, el paso «The build produces the bundle» falla si la compilación no produce `js/farmacia-main.js` o `js/farmacia-main.js.LICENSE.txt` ([`ci.yml:72-78`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.github/workflows/ci.yml#L72-L78)). `js/` no se confirma ([`.gitignore:16-22`](https://github.com/APS-Conecta/farmacia/blob/7c50c8a0ad65cc7d07ec7987e5cbbb1b1f048a99/.gitignore#L16-L22)): el flujo de publicación compila el paquete antes de empaquetarlo ([`app-release.yml:112-121`](https://github.com/APS-Conecta/.github/blob/064711df8c14749c1de0be7f4975cf737103eed9/.github/workflows/app-release.yml#L112-L121)) |
| `test` | Las pruebas unitarias de PHPUnit, en un contenedor PHP sin Nextcloud |
| `smoke` | Contra una instancia real: la respuesta 412 sin la cabecera `OCS-APIRequest` y 200 con ella, una escritura sin token CSRF, los rechazos 400 y 404, el icono, los huecos de `.htaccess`, que la compilación produce el paquete y que `openapi.json` se regenera sin diferencias |

En CI, `aps-drift` corre antes que `test`: el `composer install` del contenedor de pruebas corre como root y copia aps-common en `vendor/aps/common`, y el `rm -rf` de `aps-sync` no puede borrar esos archivos en el runner.

Las demás aplicaciones varían sobre la plantilla:

- **territorio** agrega el objetivo `notices`, que exige que cada paquete distribuido figure en `THIRD-PARTY-NOTICES.md`, y un job con la comprobación `Instance suites (integration, browser)`, que corre la suite de integración y la puerta del navegador contra una instancia desechable.
- **epidemiologia** corre sus pruebas unitarias contra el código del servidor que trae la imagen y el chequeo del paquete. Su humo necesita una instancia aprovisionada con un usuario administrador y una contraseña de aplicación, y sigue siendo manual.
- **IntraVox** corre pruebas unitarias de PHP, análisis estático con PHPStan, un guardián del empaquetado y guardianes del frontend, entre ellos la tabla de rutas al día y la cobertura de OpenAPI.

### En aps-common

El paquete compartido corre el objetivo `test`, que primero ejecuta el objetivo `style` ([`Makefile:26`](https://github.com/APS-Conecta/aps-common/blob/38c4b1a53c13d98fba1d815e397479bc3c3a7b20/Makefile#L26)), cuyo paso de ESLint corre en el anfitrión después de `npm ci`, y luego la suite de PHP dentro de `Dockerfile.test`, que incluye la extensión `intl`: sin ella, las pruebas de acentos pasan sin correr. La mitad JS corre su corpus de conformidad:

```bash
node --test js/*.test.js
```

El `aps-drift` de cada aplicación prueba que su copia coincide con el paquete; solo este job prueba que el paquete funciona.

### En gestion-aio

| Flujo | Cuándo | Qué prueba |
|---|---|---|
| [`aps-gates.yml`](https://github.com/APS-Conecta/gestion-aio/blob/main/.github/workflows/aps-gates.yml) | Todo pull request, cada push a `main` y cada noche | Que el título del pull request es un Conventional Commit en inglés, las compuertas estáticas de `aps/gates/run.sh`, la aplicación de la suite en un {vendor}`Nextcloud` desechable ({doc}`/desarrollo/gestion-aio`) y que solo estén activos los flujos que admite el `AGENTS.md` del repositorio |
| [`aps-release.yml`](https://github.com/APS-Conecta/gestion-aio/blob/main/.github/workflows/aps-release.yml) | Pull requests que cambian una ruta de su filtro `paths`; cada noche, sobre `main`, y a pedido: sin versión, una compilación de prueba; con versión, una publicación | En cada corrida, las imágenes propias, entre ellas la del modelo de voz. Solo en un pull request de una rama `group/`, que reúne pull requests ya revisados, en la corrida nocturna y a pedido, también: el paquete y una prepublicación, el comando único en ejecutores nuevos y la aceptación en una máquina limpia. De esas corridas, las que no publican una versión restauran también un respaldo en un servidor nuevo y desinstalan la suite en máquinas limpias; la que publica una versión se instala también como actualización desde la versión anterior. La corrida nocturna no prueba nada si una compilación con el mismo contenido pasó todas las pruebas en los últimos siete días: {doc}`/desarrollo/gestion-aio` lo explica. Su encabezado describe el recorrido |

### En este sitio de documentación

El workflow `build` corre estos objetivos del Makefile del sitio:

```bash
make html
make test
make capture-check
make fidelity
make term-check
make readme-check
make rebrand-check
make linkcheck
make check-site
```

| Objetivo | Qué prueba |
|---|---|
| `html` | Que el sitio compila con `-W --keep-going` después de obtener la marca, el clon upstream y las páginas generadas; la tabla de componentes falla si gestion-aio distribuye algo que `componentes.yml` no declara, o al revés |
| `test` | Las pruebas unitarias de `tools/` y las autopruebas de los generadores |
| `capture-check` | Que las capturas añadidas o cambiadas no muestren un RUT ni una frase de `tools/capture-phrases.txt`; requiere `tesseract` con los datos en español |
| `fidelity` | Que cada bloque tejido dice lo que dice su fuente upstream, con cobertura completa |
| `term-check` | Las formas aprobadas de `glosario.yml` y ningún «usted», «Ud.» ni vosotros |
| `readme-check` | El `README` de cada fila del catálogo salvo la de tipo `org-defaults`: la forma, la imagen, el registro y el idioma |
| `rebrand-check` | Que el sitio compilado nombra el producto «APS Conecta Gestión» |
| `linkcheck` | Que los enlaces de la prosa de APS responden |
| `check-site` | El sitio servido bajo un subdirectorio, con Playwright: marca, capturas, las páginas de novedades que enlazan los README, fuentes, tema y aislamiento de terceros |

## Verificación

- Cada comando de los pasos termina con código 0.
- El pull request nombra lo que corrió y lo que no.

## Problemas frecuentes

| Lo que ves | Qué hacer |
|---|---|
| `npm test` falla después del objetivo `test` | El objetivo `test` deja en `vendor/` un archivo de `node:test`. Corre `npm test` antes que `test`. |
| Las rutas de una instancia nueva responden 404 | Los procesos web guardan en caché las rutas y el estado de las aplicaciones. Levanta la instancia con `instance-up`, que reinicia el servidor después de activar la aplicación. |
