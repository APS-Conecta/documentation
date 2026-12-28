---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [gestion-aio]
perfil: Desarrolladores
resumen: "Desarrollo de la suite: su diseño en breve y cómo preparar el entorno, agregar un paso, probar, publicar y corregir una prueba de aceptación que falló."
---
# gestion-aio

gestion-aio es el repositorio de la suite: el fork de [Nextcloud All-in-One](https://github.com/nextcloud/all-in-one) (AIO) y, bajo `aps/`, todo lo que APS Conecta le agrega.

Esta página describe la rama `main` al 26 de diciembre de 2026 (`2e84cb3`). La última versión publicada, 1.4.0, es anterior: no tiene la aplicación de la suite, y el Provisionador escribe allí todos los ajustes.

## Propósito y diseño

El fork cambia lo menos posible: un interruptor o un ajuste de AIO antes que su código, y lo que la suite no usa se apaga, no se borra. [`aps/keep-list.txt`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/keep-list.txt) nombra cada ruta que difiere del original, con su razón. Lo que esos cambios hacen en un servidor está en {doc}`/administracion/aio`.

El glosario del dominio es [`CONTEXT.md`](https://github.com/APS-Conecta/gestion-aio/blob/main/CONTEXT.md), y las reglas de trabajo están en [`AGENTS.md`](https://github.com/APS-Conecta/gestion-aio/blob/main/AGENTS.md). La licencia es AGPL-3.0-or-later.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Arranque | `aps/bootstrap/` | `install.sh` es el comando único: revisa el servidor, instala Docker e inicia el contenedor maestro y el Provisionador. |
| Página de AIO y contenedores | `php/`, `Containers/`, `community-containers/` | El código de AIO, con los cambios de `aps/keep-list.txt`. |
| Provisionador | `aps/provisionador/` | El asistente web de la instalación, en Python y sin dependencias. `runner.py` ejecuta los pasos, y solo `suite.py` habla con AIO, con el servicio de nombres y con `occ`. |
| Aplicación de la suite | `aps/suite/` | «Administración de la suite» (`aps_suite`). Escribe los ajustes de {vendor}`Nextcloud` al instalar y al actualizar. |
| Marca y tema | `aps/brand/`, `aps/theme/` | La ficha de colores y fuentes, y el tema. {doc}`tema` explica cómo cambiarlos. |
| Comando de reparación | `aps/command/` | Lo que hace `sudo aps-conecta` en un servidor. |
| Servicio de nombres | `aps/name-service/` | Entrega la dirección de cada establecimiento. Se publica solo, al cambiar en `main`. |
| Registro DEIS | `aps/deis/` | Los establecimientos que ofrece el asistente. |
| Pruebas y publicación | `aps/gates/`, `aps/acceptance/`, `aps/release/` | Las comprobaciones automáticas («compuertas»), la prueba en una máquina limpia y los scripts que arman una versión. |

### Los dos tipos de paso

| | Paso de la aplicación de la suite | Paso del Provisionador |
|---|---|---|
| Dónde | `aps/suite/lib/Steps/<número>-<tema>.php` | `aps/provisionador/steps/<tema>.py` |
| Para qué | Un ajuste de {vendor}`Nextcloud` o de una aplicación, o un grupo | Lo que necesita AIO, el servidor o las respuestas del asistente: discos, copias, cuentas, carpetas, «IA» |
| Cuándo corre | Una vez por servidor, en el orden de su número. Si devuelve `false`, corre cada vez. | Al instalar, al presionar «Reintentar» y al actualizar con el comando de instalación, después de los pasos que declara en `NEEDS` |
| Si falla | Queda pendiente y los demás siguen | Muestra su motivo en español, y solo esperan los pasos que lo necesitan |

El paso «Pasos de la suite» del Provisionador une los dos: entrega las respuestas del asistente a la aplicación y ejecuta sus pasos. {doc}`/administracion/aprovisionamiento` dice qué escribe cada uno.

Un ajuste que un administrador cambió se conserva. La excepción es la lista de seguridad: el antivirus, el registro de auditoría, la ausencia de «Recordarme» y la marca se vuelven a poner en cada actualización.

### Las imágenes

Cada versión construye y firma siete imágenes propias. Las demás son las oficiales de AIO y, para «IA», la de Ollama, todas fijadas por su digest.

| Imagen | Qué trae |
|---|---|
| `gestion-mastercontainer` | La página de AIO, el comando de reparación y el digest de las demás imágenes. Su `Dockerfile` está en `Containers/mastercontainer/`; los demás, en `aps/images/`. |
| `gestion-nextcloud` | {vendor}`Nextcloud`, las aplicaciones propias y los forks en la versión de `aps/pins.json`, la aplicación de la suite y el tema. |
| `gestion-borgbackup` | Las copias de seguridad. |
| `gestion-caddy` | El certificado, sin abrir puertos, y la página de mantenimiento. |
| `gestion-address` | La publicación de la dirección interna del servidor. |
| `gestion-speech` y `gestion-reader` | El modelo de voz y el lector de documentos de «IA». |

### Antes de cambiar un área, lee su decisión

| Si cambias | Lee |
|---|---|
| Las actualizaciones, los canales o los ajustes que vuelven | [ADR 7](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0007-updates-follow-aio-s-channel.md) |
| El tema | [ADR 3](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0003-the-brand-reaches-apps-only-through-nextcloud-s-variables.md) |
| El modelo de «IA» o quién lo usa | [ADR 5](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0005-our-apps-reach-the-model-only-through-nextclouds-ai-layer.md) y [ADR 6](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0006-the-suite-ai-serves-a-model-of-the-release-s-list-fitted-to-each-server.md) |
| El modelo de voz | [ADR 4](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0004-speech-to-text-runs-parakeet-in-its-own-container.md) |
| El lector de documentos | [ADR 8](https://github.com/APS-Conecta/gestion-aio/blob/main/docs/adr/0008-the-reader-opens-documents-in-a-container-without-network.md) |

### Lo que se rompe con facilidad

- **Un paso de la suite ya publicado.** El servidor guarda el nombre de los que ejecutó y no los repite: un valor nuevo va en un paso nuevo. No renombres ni renumeres uno publicado.
- **`occ` dentro de un paso de la suite.** Durante una actualización, el servidor está en mantenimiento y ese `occ` no conoce los comandos de las aplicaciones. Un paso que necesita `occ` comprueba antes `$settings->inMaintenance()` y, si es verdadero, devuelve `false` para correr después. Los demás usan los métodos de la tabla de «Agregar un paso de la aplicación de la suite».
- **El motivo de un paso que falla.** Se escribe en español y nunca lleva una contraseña ni lo que imprimió `occ`.
- **El código DEIS de un establecimiento.** Solo puede estar en el registro, en `aps/deis/`.

## Deuda técnica y límites

- La prueba en una máquina limpia corre solo en GitHub: necesita una máquina virtual desechable y credenciales de APS Conecta.
- Una versión de AIO que cambia el número mayor, el suyo o el de {vendor}`Nextcloud`, se fusiona a mano. Las demás llegan solas: cada noche, [`aps-upstream.yml`](https://github.com/APS-Conecta/gestion-aio/blob/main/.github/workflows/aps-upstream.yml) abre un pull request con la más nueva y lo fusiona si todo pasa.
- Un texto nuevo de AIO queda en inglés hasta que alguien lo traduce.

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/gestion-aio>
```

## Preparar el entorno

Necesitas lo que pide [«Requisitos»](https://github.com/APS-Conecta/gestion-aio#requisitos) para desarrollar.

1. Sigue los pasos de {doc}`/_generated/inicio-rapido/gestion-aio`, que vienen del `README`. Las compuertas usan internet y tardan unos 15 minutos.
2. Dile a `gh` que use este repositorio y no el de AIO: `gh repo set-default APS-Conecta/gestion-aio`. Sin esto, sus comandos fallan.
3. Crea un entorno de Python junto al clon, para las pruebas de la aplicación de la suite: `python3 -m venv ../navegador`.
4. Instala Playwright en él: `../navegador/bin/pip install playwright==1.64.1`. Es la versión que usa [`aps-gates.yml`](https://github.com/APS-Conecta/gestion-aio/blob/main/.github/workflows/aps-gates.yml).
5. Instala su navegador: `../navegador/bin/playwright install chromium`. Si al sistema le faltan bibliotecas, agrega `--with-deps`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Escribe primero la prueba que falla (ve «Probar»).
3. Haz el cambio más pequeño que la pone en verde.
4. Corrige el estilo: `aps/gates/style.sh fix`.
5. Si el cambio se nota, cuéntalo en `aps/novedades/<incidencia>-<tema>.txt`. La línea empieza con `Novedades: ` para el personal o con `Administración: ` para quien administra.
6. Abre un pull request con un título en inglés, como `fix(provisionador): …`.

### Agregar un paso de la aplicación de la suite

1. En `aps/suite/seam/test_seam.py`, escribe una prueba que ejecute `aps_suite:steps` y lea el ajuste con `occ`.
2. Córrela y confirma que falla:

   ```console
   ../navegador/bin/python -I -B -m unittest discover -s aps/suite/seam -k <nombre de la prueba>
   ```

3. Copia un paso parecido, como `0006-locale.php`, con el número que sigue al último.
4. Escribe el ajuste con el método que corresponde en la tabla.
5. Agrega el paso a las listas de las dos pruebas que nombran todos los pasos. Las encuentras con `git grep -n 0014-startup-apps -- aps/suite/seam`.
6. Repite la prueba.
7. Agrega el paso a {doc}`/administracion/aprovisionamiento`, en este sitio.

| Lo que quieres | Método de `Settings` |
|---|---|
| Un valor que el administrador puede cambiar | `system()`, `app()` o `group()` |
| Un valor de la lista de seguridad | `enforceSystem()`, `enforceApp()`, `enforceTheming()`, `enableApp()` o `disableApp()`; el paso devuelve `false` |
| Dejar de fijar un ajuste | `forgetSystem()` |
| Leer una respuesta del asistente | `answer()`. Una respuesta nueva se agrega en `answers()`, en `aps/provisionador/steps/suite_steps.py` |

### Agregar un paso del Provisionador

1. Lee el contrato de un paso, al comienzo de [`aps/provisionador/steps/__init__.py`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/provisionador/steps/__init__.py).
2. Escribe la prueba en `aps/provisionador/test_provisionador.py`. Usa `FakeSuite`, una suite de mentira que anota lo que se le pide.
3. Crea `aps/provisionador/steps/<tema>.py` con `NAME`, `NEEDS` y `run()`. El Provisionador lo encuentra solo.
4. Si el paso pide algo nuevo a AIO, al servidor o a `occ`, agrega ese método a `Suite` y a `FakeSuite`, en `suite.py`.
5. Si el resultado se puede comprobar al final de la instalación, agrega `check()`.
6. Agrega el nombre del paso a las pruebas que comparan la lista completa: fallan hasta que lo haces.
7. Corre las pruebas:

   ```console
   python3 -I -B -m unittest discover -s aps/provisionador -k <nombre de la prueba>
   ```

8. Agrega el paso a {doc}`/administracion/aprovisionamiento`, en este sitio.

### Otros cambios

| Si cambias | Haz además |
|---|---|
| Un archivo de AIO, o uno nuevo fuera de `aps/` y `docs/` | Agrega su fila a `aps/keep-list.txt`, con la razón en inglés. |
| La versión de una aplicación propia o de un fork | Escribe su etiqueta en `aps/pins.json`. Una aplicación nueva lleva además su fila en `aps/provisionador/apps.json`. |
| Una imagen propia | Fija por digest cada imagen base de su `Dockerfile`. |
| Un color o una fuente | Sigue {doc}`tema`. |

## Probar

| Qué cambias | Dónde va su prueba |
|---|---|
| El asistente o un paso del Provisionador | `aps/provisionador/test_provisionador.py` |
| La aplicación de la suite | `aps/suite/seam/test_seam.py`, contra un {vendor}`Nextcloud` desechable en Docker |
| El servicio de nombres | `aps/name-service/names.test.mjs` |
| Una compuerta o un flujo de CI | `aps/gates/test_gates.py` |
| Lo que solo se ve en un servidor real | `aps/acceptance/checks/<número>-<tema>`, un ejecutable `.py` o `.sh` |

1. Antes de subir la rama, corre todas las compuertas: `aps/gates/run.sh`. Se detienen en la primera que falla y terminan con `gates: green`.
2. Si cambiaste `aps/suite/`, corre también su batería completa: el comando de «Agregar un paso», sin `-k`. En CI se divide en partes que corren a la vez, y tarda unos 15 minutos.

Cada pull request repite todo eso en `aps-gates.yml`. Si toca una ruta que entra en una versión, [`aps-release.yml`](https://github.com/APS-Conecta/gestion-aio/blob/main/.github/workflows/aps-release.yml) construye además las imágenes y prueba el modelo de voz y el lector.

### Probar en una máquina limpia

La prueba de aceptación instala la suite con el comando único en una máquina virtual nueva, recorre el asistente en un navegador y comprueba el resultado. Un grupo usa varias máquinas a la vez, y cada una prueba una parte:

- **Las comprobaciones.** Se reparten entre varias máquinas Debian 12. En una de ellas, la suite vuelve atrás desde una versión que falla.
- **La restauración.** Un servidor nuevo recibe una copia de la misma compilación, y otro, la de una versión publicada antes.
- **La desinstalación.** Quita la suite de un Debian 12 que tiene otro programa y de un Ubuntu 26.04 sin nada más, donde después la instala otra vez. En otro Debian 12, restaura la copia que la desinstalación conservó.

Si no tiene que esperar, todo termina en unos 53 minutos, con la construcción de las imágenes incluida. Reúne varios pull requests ya revisados:

1. Crea una rama `group/<número>` desde `main`.
2. Fusiona en ella cada rama revisada, en orden.
3. Abre un pull request con esa rama. El prefijo `group/` es lo que activa la prueba.
4. Espera a que todos sus trabajos pasen.
5. Fusiona en `main` cada pull request, en el mismo orden.
6. Cierra el pull request del grupo sin fusionarlo.

Para probar una sola rama sin pull request: `gh workflow run aps-release.yml --ref <rama>`. Cada noche, el mismo flujo prueba `main`; GitHub puede iniciarlo horas después. Si una compilación con el mismo contenido pasó todas las pruebas en los últimos siete días, no prueba nada, y `gh run view <id>` dice cuál fue.

La prueba puede empezar tarde sin que nada falle:

- **Espera su turno.** Los trabajos «The CI queue's turn» comparten un servicio de nombres de prueba. Su registro dice detrás de quién esperan.
- **Espera la copia nocturna.** Si la prueba puede alcanzar las 06:00 UTC, cuando AIO detiene la suite para copiarla, empieza a las 06:30.

## Publicar

El comando y lo que hace el flujo están en [«Publicación de versiones»](https://github.com/APS-Conecta/gestion-aio#publicaci%C3%B3n-de-versiones) del `README`. Una versión sale siempre de `main`, y nadie crea la etiqueta a mano.

1. Comprueba que las compuertas de `main` pasaron: `gh run list -w aps-gates.yml -b main -L 1`.
2. Comprueba que ese mismo código pasó la prueba en una máquina limpia: `gh run list -w aps-release.yml -L 10`. Si falta, lánzala con `gh workflow run aps-release.yml --ref main`. La publicación no prueba la restauración de una copia ni la desinstalación.
3. Lee las notas que se publicarán: `GITHUB_REPOSITORY=APS-Conecta/gestion-aio aps/release/novedades.sh`.
4. Mira cuál es la última versión: `gh release view`. La nueva debe ser mayor.
5. Lanza el flujo con el comando del `README`.
6. Sigue la ejecución: `gh run watch <id>`.
7. Comprueba que la versión quedó publicada: `gh release view`. Trae el paquete, `install.sh` con sus dos nombres y `SHA256SUMS`.

El flujo publica primero una candidata, que nadie debe instalar. La prueba en una máquina limpia y la prueba de actualización desde la versión anterior. Si todo pasa, la candidata queda como «Latest» y el canal `stable` apunta a ella: los servidores que siguen ese canal la instalan en su próxima noche. Si algo falla, el flujo retira la candidata y su etiqueta, y puedes volver a publicar el mismo número.

No hagas más de cinco intentos por semana: cada uno pide certificados reales, y Let's Encrypt entrega cinco por semana a cada nombre.

## Corregir una falla

1. Escribe una prueba que falle por esa causa. La tabla de «Probar» dice dónde.
2. Corrige la causa y sigue los pasos de «Cambiar».
3. Abre un pull request que cierre la incidencia.

### Leer una prueba de aceptación que falló

1. Busca la ejecución: `gh run list -w aps-release.yml -L 10`.
2. Mira qué falló: `gh run view <id>`. Los errores están bajo «ANNOTATIONS», cada uno con su trabajo: puede haber más de una máquina.
3. Guarda el registro: `gh run view <id> --log-failed > ../falla.log`.
4. Lee lo que imprimió la comprobación antes de fallar: `grep -B 20 '##\[error\]84-ia' ../falla.log`, con su nombre en lugar de `84-ia`.
5. Descarga la evidencia: `gh run download <id> -p 'acceptance-evidence*' -D ../evidencia`.
6. Abre la carpeta de esa comprobación.

| Lo que dice el error | Qué significa |
|---|---|
| El nombre de una comprobación, como `84-ia` | Falló esa. Su código está en `aps/acceptance/checks/`; si restaura una copia, en `aps/acceptance/restore/`, o si desinstala la suite, en `aps/acceptance/uninstall/`. |
| Una frase, como `boot a fresh Debian 12 VM` | Falló una etapa de [`aps/acceptance/run.sh`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/acceptance/run.sh). Si el mismo trabajo muestra además el nombre de una comprobación, falló esa: empieza por ella. Si no, la evidencia está en la carpeta `run`. |

La carpeta trae el registro de cada contenedor (`nextcloud-aio-*.log`), sin contraseñas; el del asistente, paso por paso (`aps-provisionador.log`); el disco y los contenedores de la máquina (`machine.txt`); y las pantallas que abrió la comprobación, si usa el navegador.

Si sospechas de la memoria, descarga `acceptance-hardware*` del mismo modo: en `peaks.txt`, la columna `oom` cuenta los procesos que el sistema cerró por falta de memoria.

Al corregir una falla puede aparecer otra: la vuelta a la versión anterior solo se prueba si las demás comprobaciones de esa máquina pasan, y una restauración o una desinstalación se detiene en la primera que falla.

La corrección va en el pull request que la causó, y se prueba con un grupo nuevo. Repetir la misma ejecución solo sirve en una versión de prueba y si la causa fue externa, como una descarga que se cortó: `gh run rerun <id> --failed`. Una publicación que falló no se repite así, porque el flujo ya retiró la candidata: lánzala de nuevo con los pasos de «Publicar».

### Otras fallas

| Lo que ves | Qué hacer |
|---|---|
| `conformance: differs from upstream outside the keep-list` | Agrega esa ruta a `aps/keep-list.txt`, o deshaz el cambio. |
| Falla `store.py`, y tu cambio no toca las aplicaciones | La tienda ofrece una versión mayor de una aplicación nuestra. Publica una superior y súbela en `aps/pins.json`. |
| Falla «Only APS workflows are active» | Se activó un flujo de AIO. Desactívalo con `gh workflow disable <archivo>`. |
| Una incidencia «upstream AIO … conflicts with our changes» | La fusión nocturna chocó con un cambio nuestro. Fusiona esa versión a mano en una rama `group/`, y llévala a `main` con una fusión, no con squash. |
