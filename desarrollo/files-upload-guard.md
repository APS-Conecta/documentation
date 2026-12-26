---
tipo: referencia
esqueleto: contratos
audiencia: desarrollo
apps: [files-upload-guard]
perfil: Desarrolladores
version: Protección de cargas 0.1.4
resumen: "Desarrollo de la protección de cargas: su diseño en breve y cómo preparar el entorno, cambiar, probar, publicar y corregir una falla."
---
# Protección de cargas

Esta aplicación conserva el archivo anterior cuando se rechaza el que lo reemplaza, y permite cargar en una carpeta de equipo desde el primer acceso.
Es una aplicación propia, sin pantallas.

Esta página describe la versión 0.1.4. Al escribirla, la rama `main` agregaba solo `NOVEDADES.md`, la comprobación que lo exige y cambios del `README`.

## Propósito y diseño

Es una aplicación de {vendor}`Nextcloud` 34 para PHP 8.2 o posterior, bajo AGPL-3.0-or-later. Su identificador es `files_upload_guard`. Viene en la imagen de la suite, en la versión que fija [`aps/pins.json`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/pins.json), entre las aplicaciones que se instalan siempre. {doc}`/administracion/componentes-de-fondo` explica cómo comprobarla.

Existe por una falla de la plataforma, [nextcloud/server#62853](https://github.com/nextcloud/server/issues/62853): si el antivirus rechaza un archivo que reemplaza a otro, el anterior, que estaba limpio, se pierde.

### Las partes

| Parte | Código | Qué hace |
|---|---|---|
| Registro | `lib/AppInfo/Application.php` | Conecta los dos listeners con sus eventos. |
| Protección | `lib/Listener/FilesystemSetupListener.php` | En las solicitudes PUT y MOVE, envuelve el almacenamiento con `StagingGuard`. |
| Ubicación temporal | `lib/Storage/StagingGuard.php` | Decide si la carga puede prepararse en un archivo temporal, o la rechaza. |
| Primer acceso | `lib/Listener/MountParentListener.php` | Crea las carpetas superiores que faltan antes de que WebDAV busque la ruta. |

### Cómo se protege una carga

1. WebDAV prepara la carga en un archivo temporal, junto al de destino, solo si la carpeta permite crear archivos. Si no, escribe directamente sobre el anterior.
2. `StagingGuard` reconoce el nombre de ese archivo temporal.
3. Si la carpeta permite crearlo y no existe otro con ese nombre, la carga sigue.
4. Si no, la carga se rechaza con «No se pudo preparar la carga. Contacta a la administración.», y el archivo anterior queda como estaba.

En una carga por partes, cada parte va a una carpeta aparte y no se envuelve; se protege el MOVE final, que arma el archivo. El permiso para cambiar el archivo de destino lo comprueba la plataforma.

### Lo que se rompe con facilidad

- **El nombre del archivo temporal.** `StagingGuard` lo reconoce por su forma, `<32 caracteres>.ocTransferId<número>.part`. Si una versión de la plataforma la cambia, la protección deja de actuar sin avisar.
- **La clase base.** `StagingGuard` extiende `OC\Files\Storage\Wrapper\Wrapper`, la única clase interna de la plataforma que usa la aplicación.
- **La excepción de las cargas por partes.** Vale solo para rutas `/dav/uploads/<cuenta>/<carga>/<parte>` sin `.` ni `..`. Ampliarla deja archivos sin protección.
- **El orden en WebDAV.** `MountParentListener` corre con prioridad 90, después de la autenticación. Sin una cuenta no hace nada.

Los cambios visibles de cada versión están en {doc}`/proyecto/novedades/files-upload-guard`.

## Deuda técnica y límites

- Admite solo la versión 34 de la plataforma.
- Las pruebas cubren `StagingGuard`. Los dos listeners se revisan a mano.
- La aplicación se retira cuando una versión 34 de la plataforma prepare los reemplazos en una ubicación temporal; [`aps/keep-list.txt`](https://github.com/APS-Conecta/gestion-aio/blob/main/aps/keep-list.txt), en gestion-aio, lo registra.

No tiene órdenes `occ`, ajustes ni rutas. Su referencia se genera desde el código:

```{include} ../_generated/attach/files-upload-guard.md
```

```{toctree}
:maxdepth: 1

Mapa de módulos <../_generated/mapa/files-upload-guard>
```

## Preparar el entorno

Necesitas Git, Docker y `curl`. PHP corre dentro de los contenedores, y no hay nada que compilar.

1. Sigue los pasos de {doc}`/_generated/inicio-rapido/files-upload-guard`, que vienen del `README`. El último termina con `staging checks: 13, failed: 0`.
2. Levanta una instancia desechable que lee tu clon:

   ```console
   docker run -d --name upload-guard -p 127.0.0.1:8088:80 -e SQLITE_DATABASE=nextcloud -e NEXTCLOUD_ADMIN_USER=admin -e NEXTCLOUD_ADMIN_PASSWORD=admin -v "$PWD:/var/www/html/custom_apps/files_upload_guard:ro" nextcloud:34-apache
   ```

3. Espera hasta que `http://localhost:8088` muestre la página de inicio de sesión.
4. Activa la aplicación: `docker exec --user www-data upload-guard php occ app:enable files_upload_guard`.
5. Reinicia la instancia para que tome la aplicación: `docker restart upload-guard`.

Para borrar la instancia y sus datos: `docker rm -f -v upload-guard`.

## Cambiar

1. Crea una rama desde `main`: `git switch -c <tipo>/<incidencia>-<tema>`.
2. Agrega primero la comprobación que falla, con `check(…)`, en `tests/staging.php`.
3. Haz el cambio más pequeño que la pone en verde.
4. Para verlo en la instancia, espera un minuto: el servidor web revisa los archivos cada 60 segundos.

Los mensajes que lee una persona se escriben en español y en «tú».

## Probar

1. Corre las comprobaciones con el último paso de {doc}`/_generated/inicio-rapido/files-upload-guard`. Es la misma orden de CI.
2. Prueba la protección en la instancia, como sigue.

### Probar un reemplazo rechazado

En cada carga y descarga, `curl` pide la contraseña: escribe `admin`.

1. Carga un archivo:

   ```console
   curl -u admin -T README.md http://localhost:8088/remote.php/dav/files/admin/prueba.md
   ```

2. Quita el permiso de crear archivos en la carpeta: `docker exec upload-guard chmod 555 data/admin/files`.
3. Intenta reemplazarlo con otro. La respuesta dice «No se pudo preparar la carga. Contacta a la administración.»:

   ```console
   curl -u admin -T LICENSE http://localhost:8088/remote.php/dav/files/admin/prueba.md
   ```

4. Comprueba que el primero sigue ahí. La respuesta es la primera línea del `README`:

   ```console
   curl -s -u admin http://localhost:8088/remote.php/dav/files/admin/prueba.md | head -n 1
   ```

5. Devuelve el permiso: `docker exec upload-guard chmod 755 data/admin/files`.

Con la aplicación desactivada, el paso 3 reemplaza el archivo.

Cada pull request corre las comprobaciones en [`ci.yml`](https://github.com/APS-Conecta/files-upload-guard/blob/main/.github/workflows/ci.yml) y empaqueta en [`release.yml`](https://github.com/APS-Conecta/files-upload-guard/blob/main/.github/workflows/release.yml). Las reglas para agentes y el uso del «tú» se comprueban en [`aps-agent-rules.yml`](https://github.com/APS-Conecta/files-upload-guard/blob/main/.github/workflows/aps-agent-rules.yml) y [`aps-voice-check.yml`](https://github.com/APS-Conecta/files-upload-guard/blob/main/.github/workflows/aps-voice-check.yml).

## Publicar

Los comandos exactos y lo que firma el flujo están en la sección [«Publicación de versiones»](https://github.com/APS-Conecta/files-upload-guard#publicaci%C3%B3n-de-versiones) del `README`. Solo una persona administradora de la organización puede crear la etiqueta.

1. Escribe la versión nueva en `appinfo/info.xml`.
2. Escribe en `NOVEDADES.md`, en español, la sección `## <versión> - AAAA-MM-DD` con lo que nota una persona, o «Sin cambios visibles.». Sin ella, `release.yml` falla. El repositorio no tiene `CHANGELOG.md`.
3. Fusiona el pull request con esos cambios.
4. Actualiza tu copia de `main`: `git switch main && git pull --ff-only`.
5. Crea la etiqueta: `git tag v<versión>`.
6. Súbela: `git push origin v<versión>`.
7. Aprueba el despliegue al entorno `release` en la ejecución del flujo «Release».
8. Comprueba los archivos publicados: `gh release view -R APS-Conecta/files-upload-guard`. Son `files_upload_guard.tar.gz`, `info.xml`, `SHA256SUMS` y `SHA256SUMS.minisig`.
9. Agrega la versión a {doc}`/proyecto/novedades/files-upload-guard`, en este sitio.

Los establecimientos la reciben con la versión de la suite que la fije en `aps/pins.json`.

## Corregir una falla

1. Reproduce la falla en la instancia, con `curl` como en «Probar».
2. Lee sus registros: `docker exec --user www-data upload-guard php occ log:tail 20`.
3. Agrega a `tests/staging.php` una comprobación que falle por esa causa, si es de `StagingGuard`.
4. Corrige la causa.
5. Repite todo «Probar».
6. Abre un pull request que cierre la incidencia. Si corregiste un listener, escribe en él qué probaste a mano.

| Lo que ves | Qué hacer |
|---|---|
| El reemplazo entra aunque la carpeta no permite crear | La aplicación no está activa. Repite los pasos 4 y 5 de «Preparar el entorno». |
| La orden del `README` responde `invalid reference format` | La variable `img` está vacía. Repite el paso que la lee, dentro del clon. |
| «port is already allocated» al levantar la instancia | Otro programa usa el puerto 8088. Cambia ese número en las órdenes. |
