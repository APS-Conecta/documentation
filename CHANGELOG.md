# Changelog

All notable changes to `APS-Conecta/documentation` are recorded here.

Format: [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/).
Versioning: [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- A pull request fails when a capture it adds or changes shows a RUT or a phrase of
  `tools/capture-phrases.txt` (#563).

### Changed

- «aps-common» (#552): the page describes the Workbook classes (`XlsxReader`, `XlsxWriter`,
  `InvalidXlsxException`), their limits, the PHP extensions the package requires and the second OCP-bound
  trait, `RefusesOcs`, at APS-Conecta/aps-common@55231cc; «Desarrollo de aplicaciones» counts the two traits; the
  «Plegado» row says both halves remove the combining marks (`\p{Mn}`).

- «Epidemiología» (#528) describes v0.13.0: the guide and the developer page follow its three screens, the
  release notes gain 0.12.3, 0.12.4 and 0.13.0, and the screenshot is taken again.

- The repository carries the org's shared agent rules (#480): `AGENTS.md` opens with the block
  rendered from APS-Conecta/.github and keeps only this repository's rules under "This repo"; the
  one-line `CLAUDE.md` pointer and its build exclude leave; the developer page and the README name
  the `aps-agent-rules` flow, and the developer page names `AGENTS.md` as the only rules file.

- Custom Menu is a fork app of the suite manifest, installed from APS's signed release
  (gestion-aio #199): the catalogue row, the side_menu developer page, the AIO page's app
  channels, the apps administration page's channel table and the provisioning step row name
  the fork, its v6.2.1 release (upstream 6.2.0 plus APS's `lib/` changes) and the SHA256SUMS
  signature check, the news page records v6.2.1, and the components table carries the fork.

- The IA pages and the catalogue describe what the suite runs (gestion-aio #166): the Context
  Agent page leaves the IA administration section with its table row, its sections of the apps
  each function needs and its link from the local model's limitations; the «Auditoría»
  developer and news pages leave with their catalogue row and the dropped path's two
  `out_of_scope` names; and the weave map marks the Context Agent's upstream document without
  a page.
- The README is the site repository's landing (#354): the catalogue row's `role`, the CI and
  licence badges, and the sections of the README rule in `desarrollo/documentation.md`.
- Office, Talk and Custom Menu use official packages; manuals, attribution and UI string sources follow their upstream repositories.

- `upstream-fidelity` allows cuts (owner ruling, gestion#178): a block may omit upstream
  content, and what it keeps (headings, code, literals, links, cross-references, labels,
  official wording) must still be upstream's.
- Talk (`spreed`) joins the catalogue and the third-party inventory as a fork app with signed
  releases (ADR-0020): its hub page, its news page and the parity the manifest demands.
- The cutover (instalador #53): the catalogue keeps one row for the suite repository, `gestion` —
  the renamed instalador that absorbed the old gestion — and drops the old-gestion and repo-docs
  rows; the site's URLs name the new repository everywhere.
- The repo-docs canon retires from the site (D2): the page, the catalogue row, the
  `docs`-gate descriptions in `calidad` and `licencias` leave; the `docs` check of this site is
  `make structure` plus the range's gitleaks sweep.
- rpiv-artifacts retires from the site ahead of its deletion (gestion #55): its page, the
  toctree entry, the catalogue row and the license-table rows leave; the review pass also drops
  the stale module-map exception in `documentation`'s generator table and the now-unused
  `artifacts-store` kind from the generator vocabularies. Only the CHANGELOG history keeps the
  name in this repo (unlike repo-docs, rpiv-artifacts leaves no retirement prose or provenance).
- The generators read the suite checkout at its new name (`gestion`): manifest, components,
  brand fetch, upstream major, map and catalogue; the drift pins and selftests that froze the
  pre-cutover roster are deleted (the registro selftest stays, re-pinned to gestion).

### Added

- The install guide prepares the SSH backup computer (gestion-aio #137): Borg, the SSH server, a user without a
  password, the repository folder and AIO's key; a Borg hosting service needs only the key. «Almacenamiento» names the
  disks it cannot read (locked encrypted, inactive LVM or RAID) and what the immutable mount point covers.

- «Territorio» pages (#376), checked against APS-Conecta/territorio@7699b22: the developer page states how the
  Boundary features are loaded with `tools/boundary-features.php` and `occ territorio:import … --boundary`, which keeps
  their Dataset off the ordinary reads of `FeatureMapper`, and refreshed by re-running both, and what the
  `EnsureSeedData` repair step writes on install and after every migration; the user manual adds «Planilla ODS de
  activos», the template, review, update and undo flow of «Importar y deshacer». The developer page drops the
  `AnalisisView.vue` and `IndiceView.vue` aliases, which territorio removed (`CHANGELOG.md:510`).
- Per-app captures (#356): `make captures` (`tools/fetch-captures.py`) writes each
  `screen: true` row's capture to `capturas/<slug>.png` from the newest release of gestion-aio or
  buscador-documental that carries `<repo>.png`, test pre-releases included, and reports a row no
  release carries; the `build` workflow runs it before the site build, `make html` publishes every
  file of `capturas/` under `_images/`, and `check-site` checks each one is served there.
- README rule and checks (#353): «Idioma y registro» in `desarrollo/documentation.md` sets the
  README shape of APS-Conecta/.github#22, its fork landing and its image rule; `make readme-check`
  (`check-structure --readmes`, `term-check --readmes`) and `gen-inicio-rapido` report each
  catalogue README's findings per repo, and `upstreamlib.README_ENFORCED` (off) turns them into
  failures.
- Catalogue rows for `eurooffice` and `side_menu` (#352); `spreed` joins `out_of_scope`; each
  app with a screen carries `screen: true`. `gen-catalogo` requires every
  row's developer page (its first `desarrollo/` manual), keeps rows off `out_of_scope` and takes
  `screen` only as `true`. `about-sync` writes and reads back each row's About box: description
  (`role`), website (the developer page) and topics; it skips archived repositories, and
  `--dry-run` reports each drifting field.
- The «Contribuir» page (#355): `tools/gen-contribuir.py` links `_generated/contribuir.md` to
  the `CONTRIBUTING.md` of the build's `.github` clone, so the site shows the org's text and keeps
  no copy of it; a clone without the file fails the build.
- The «Escriba Virtual» pages (#319): `usuario/escriba-virtual.md` for the Secretario de actas
  (recording a Meeting, pausing, Interrumpida Meetings, Destinos, the Acta anterior, listening,
  «Rehacer acta», «Finalizar» and the one-day rule) and `administracion/ia/escriba-virtual.md`
  for admins (the switch and groups, the fixed privacy facts, «Estado»'s parts, the Recordings'
  disk, the 14 GiB rule, NVIDIA credited for the Speech model); `administracion/ia/ia.md`'s
  «Estado» gains the parts «Escriba Virtual» adds, and the catalogue lists both manuals under
  `ia`.
- The Absences calendar «Ausencias del personal» (#320): `usuario/recursos-humanos.md` says who
  sees it in Calendar (the Jefaturas, the Director and the Subdirector), what each event shows
  («Nombre – Ausente», a Sick leave like any absence) and when a Request appears in it;
  `administracion/recursos-humanos.md` names the `cat-jefaturas` group that opens it.
- «Recursos Humanos» events and audit log (#321): `administracion/recursos-humanos.md` lists the
  eleven event classes the webhooks app forwards, what a Request's and a Movement's payload carry,
  how an admin registers a webhook, and each audit-log line; `desarrollo/recursos-humanos.md`
  points to it from API v1.
- The «Recursos Humanos» pages (#291): `usuario/recursos-humanos.md` for staff (asking for days,
  «Mis días», «Mis solicitudes»), Jefaturas and Stand-ins («Por decidir», «Mi equipo») and HR
  officers («Por registrar», «Personal», «Ajustes», the Initial load and the Record sheet);
  `administracion/recursos-humanos.md` for admins (requirements, Overview groups, background jobs,
  `occ` commands, Year close); and `desarrollo/recursos-humanos.md` with API v1 (app-password
  authentication, resources, refusals, the v1/v2 promise). Screenshots come from
  `APS-Conecta/recursos-humanos`'s `main` on its throwaway instance; the catalogue lists
  `recursos-humanos` as an unreleased app.
- The «IA» pages (#289): `usuario/ia.md` for staff and Editors («Para ti», Reviews from «IA» and
  from Files, Bulletins and their Editions, Automatic actions, «Documentos») and
  `administracion/ia/ia.md` for admins (what «IA» needs from the server and the Model, Editor
  groups, Off hours, delegation, «Estado» with «Reintentar», the Flow rule), with screenshots of
  `APS-Conecta/ia`'s `main` on its throwaway instance; the catalogue lists `ia` as an unreleased app
  with its `desarrollo/ia.md` hub.
- The «Marca» page under `desarrollo/` (#287): the brand manual's rules, next to «Tema»; its
  palette table is generated from gestion-aio's brand token file (`tools/gen-marca.py`).
- The «Estándares de código» page under `desarrollo/` (#292): the org's twelve coding
  rules, the one source the review's Standards axis cites; it links «Calidad» for the gates.
  «Idioma y registro» now lists issue titles and bodies among the English texts.
- Catalogue rows for the fork apps (`side_menu`, `eurooffice`) and `totem`
  (instalador #51): the forks publish from their own repos; totem rides instalador #41 — an
  optional wizard app, off by default, first signed release v0.3.0 — with `desarrollo/` and
  `proyecto/novedades/` pages; `componentes.yml` now reads base images from the suite's
  containers and app versions from each app's own repo checkout.
- The «Idioma y registro» section of `desarrollo/documentation` (docs-SSOT D1): the org-wide
  Spanish/English split, its first statement of Conventional Commits, and the README shape every
  repo keeps.
- `tools/check-structure.py` (`make structure`): a stdlib port of the retired repo-docs
  `site-structure` rule, with tests; the `docs` workflow now runs it plus a range-scoped gitleaks
  scan (job-level `RANGE`).
- Store apps' Spanish UI strings (`spreed`, `calendar`, `contacts`, `groupfolders`, `notify_push`)
  fetched from their own upstream repositories into `_generated/apps/` (`fetch-upstream.sh`),
  replacing the retired gestion tarballs as the source `upstream-fidelity` swaps labels against.
  A roster repo that pushes a broken `l10n/es.json` degrades to a stderr note instead of
  failing the build (IntraVox and estadistica did, mid-run).
- `usuario/estadistica` (#313): «Direcciones y enlaces» names each view's address, that a reload
  keeps it and Back steps between views, the Metas year in the address, «Copiar enlace» on a
  tablero, and what a dead link shows (estadistica#131, estadistica#132).
- `usuario/estadistica` (#314): «Reabrir una pregunta en Consultar» describes «Editar consulta»,
  «Guardar como nueva», «Reemplazar» with its dialog naming the tableros that show the pregunta,
  who sees it, the «La pregunta ya no existe.» race, why a pregunta does not reopen, and the
  `#/preguntas/<número>/editar` address (estadistica#133, estadistica#134).
- `usuario/estadistica` (#317): «Cifras de un Archivo de la unidad» describes asking a unit's own
  CSV or XLSX table in Consultar and what it can't compare, the file's shape and sample file, and
  each shape and identifier-guard refusal; «Administrar Estadística» gains «Archivos de la unidad»:
  registering a file and its sheet, the re-read on save and every hour, «Leer ahora», the last good
  read, «El archivo ya no está.» and removal (estadistica#135).
- OSM-only basemap pages: `administracion/mapas-base` and its dependents describe the
  OpenStreetMap tile service directly and the retired PMTiles file (redo of the closed #190).
- gestion's `LICENSING.md` §3.2/§3.4 (OFL fonts, Geoportal coordinates), `WELCOME-SCREEN.md`
  (storage-folder rename, walls) and `ARCHITECTURE.md` access model merged into `licencias`,
  `intravox` and `usuarios-y-grupos`.

### Fixed

- The Territorio gates line states territorio's own gate (#485): the browser gate is `make build` and
  `make test-browser` on the throwaway instance, without the version bump and the two-axis review, and the
  steps point at the «This repo» section of APS-Conecta/territorio@ae67e88's `AGENTS.md`, where
  APS-Conecta/territorio#298 moved them.

- A map build leaves each checkout under `APS_ORG_ROOT` byte-identical (#493): `tools/gen-mapa.py` writes its
  `.graphifyignore` into a detached worktree of the checkout and runs graphify there, with the same ignore set.

- The quotes of app texts that the apps' «tú» PRs rewrote match each app's main (#494): the AIO install page
  quotes gestion-aio@9ce8528 and the Territorio page quotes territorio@9871ba0; the design foundations' wording
  guideline gives its example message and its «tu» rule in «tú».

- `upstream-fidelity` reads the formal imperatives of the shared voice check from APS-Conecta/.github
  `scripts/voice-check.sh` at the commit the `aps-voice-check` workflow pins, which moves to a4fa8bb, instead of a
  copy of its list (#491); a build that cannot fetch the script stops. The lines of «AIO», «Acceder a los archivos
  de Nextcloud mediante WebDAV» and «Calendario» with a form the copy lacked speak «tú».

- The site speaks «tú» (#481, spec APS-Conecta/.github#30): the pages drop every «usted» form the shared voice
  check reports, a quote of an app text still in «usted» is shortened or described, and «Idioma y registro» and
  the gate tables name «tú»; `term-check` reports «usted», «Ud.» and vosotros instead of tuteo; `upstream-fidelity`
  adapts an official msgstr with one of those or with a formal imperative of the voice check and copies a «tú»
  msgstr verbatim; the `aps-voice-check` workflow runs the voice check over the site's text paths.

- The install guide's restore follows APS-Conecta/gestion-aio v1.2.0 (gestion-aio #137): a new server restores on
  AIO's first-run page, before «Dirección», with the old server's encryption password, since AIO's running page
  restores only with the server's own; the restored files stay on the system disk, which «Almacenamiento» then keeps;
  and the wizard takes the centre's name back through «Pedir que se libere el nombre», or by itself for a test
  establishment. AIO's page opens through Nextcloud's «Nextcloud All-in-One» link while the suite runs.
- The components drift gate counts the app the «IA» step installs off the suite manifest (`IA_APP` in
  gestion-aio's `aps/provisionador/steps/local_ai.py`), so the `ia` row stays shipped after it left `apps.json`
  and the site build is green again.
- «Usuarios y grupos» (#437) names AIO as the source of the `admin` group, as APS-Conecta/gestion-aio@0e5b448 runs it:
  Nextcloud's first install, which AIO's Nextcloud container runs with the administrator `admin`, creates the group with
  that account in it; the person marked in «Primer administrador» joins it through the «Cuentas del personal» step. The
  group «Todo el personal» holds every cargo account and the account of each person the staff spreadsheet lists, except
  a person retired with «Retirar».
- «Almacenamiento externo» (#430) states what APS-Conecta/gestion-aio@0e5b448 does with the External storage app: the
  Suite manifest does not list it, no Provisionador step turns it on or checks it, and the mastercontainer starts with
  no `NEXTCLOUD_STARTUP_APPS`, so Nextcloud's first install installs or enables AIO's default list, which leaves it out.
  The «Carpetas de equipo y permisos» step creates the group folders, and the page names the mastercontainer, its
  `docker run` in `aps/bootstrap/mastercontainer.sh` and AIO's backup where it said «el asistente» or «la provisión».
- «Licencias» (desarrollo) and the components table (#428) give gestion-aio's licence as `AGPL-3.0-or-later`, as the
  «Licencia» section of its landing and the SPDX header of upstream files it keeps unchanged from v14.4.3, such as
  `php/src/Data/OfficeSuite.php`, declare (APS-Conecta/gestion-aio@0e5b448 `.github/README.md:103`,
  `php/src/Data/OfficeSuite.php:7`); the AGPL-3.0-only components «Licencias» names are the `AGPL-3.0-only` rows of
  `componentes.yml`: the `eurooffice` connector, the Euro-Office document server and OnlyOffice Document Server.
- Four user pages (#435) state APS-Conecta/gestion-aio v1.1.0's folder model: «Compartir archivos» says that whoever
  manages a folder shares its documents; «Inicio (IntraVox)» describes the welcome page the Provisionador writes (the
  greeting, the folders paragraph and the «Archivos», «Calendario», «Contactos» and «Talk» links, with «Inicio» alone in
  the menu); «Oficina» and «Crear un documento con Euro-Office» give no read-only folder example. `Transversal`, the
  Jefaturas' read-only access and «En la próxima versión» leave the four pages.
- files-fulltextsearch's catalogue `status` (#427), which the catalogue page shows, names the latest release, v34.0.3,
  and says that the suite installs the app among its default apps (APS-Conecta/gestion-aio@0e5b448
  `aps/provisionador/apps.json:6`, `aps/provisionador/steps/apps.py:72-78`), in place of a pending integration.
- «AIO» (administración, #407) states what APS-Conecta/gestion-aio@0e5b448 does on the lines left from the deleted
  installer: the «Inicio de la suite» step's waits, the release's own images and digest pins, the first password on
  stdin, the data folder on the server, AIO's upload limit, ClamAV's scan size and its 90-second start wait, Talk's
  TURN, STUN and signaling at the suite's name on port 443, the acceptance call, the wait for the recording server,
  the «Aplicaciones» step's failures and the log panel's stylesheet URL. It names the mastercontainer and AIO's page
  where it said «el asistente», and drops the session recovery, the next-version and IP-install sentences, the
  Protección de cargas 0.1.2 note, the scanner's chunked-upload and encrypted-archive claims, the 68-message count,
  the 90-second store wait and the domain-or-IP limit.
- «Instalar APS Conecta Gestión (un comando)» (#408) lists the wizard's six screens and adds the «Almacenamiento» step of
  APS-Conecta/gestion-aio@0e5b448: the files disk, the backup destination, the disks' refusals and the room each
  part needs. The one command's disk line asks for 21 GB, and 27 GB is what the system disk needs at «Almacenamiento»
  with everything on it; the space check falls back to `/var/lib` when `/var/lib/docker` is missing; the command's
  table adds its leftover-volume line; «Revisar» lists «Archivos del personal»; the components leave HaRP off; the
  nightly backup goes to the chosen destination.
- files-upload-guard's catalogue `status` (#404), which the catalogue page shows, names the latest release, v0.1.2,
  and says that the suite installs the app among its default apps (APS-Conecta/gestion-aio@0e5b448
  `aps/provisionador/apps.json:5`, `aps/provisionador/steps/apps.py:72-78`), in place of v0.1.1 and a pending integration.
- «IntraVox» developer page (#394): the deleted repository's per-section seeding, its section rows, its interrupted
  seeding and its storage-folder rename leave the page. «Muro», the `MOUNT_NAME_INVALID` row and the invariants state
  what the «Página de bienvenida» step of APS-Conecta/gestion-aio@0e5b448 and APS-Conecta/IntraVox@488bfff do: the step
  writes the home page and the menu only where the Intranet folder lacks them and marks no wall; an empty
  `groupfolder_name` reads as `IntraVox`; with the Dashboard off, a login without IntraVox lands on the first enabled app of the person's own app order, else on Files.
- «Seguridad» (#393) checks the posture of a gestion-aio install with `occ config:list` in the
  `nextcloud-aio-nextcloud` container, the read that the Provisionador's end-of-install check makes, in place of the
  deleted repository's smoke test and divergence gate. Its posture table names the Provisionador's steps at
  APS-Conecta/gestion-aio@0e5b448 and Nextcloud's open app store, and drops the development stack, `lookup_server`,
  the leaked-password check, `weather_status` and IntraVox telemetry, which gestion-aio does not set.
- Six pages (#395) that described the deleted repository's provisioning phases and tools state what the Provisionador
  of APS-Conecta/gestion-aio@0e5b448 does: «Oficina» names AIO's container start and the «Office con Euro-Office» step
  as the connector's two owners; «Usuarios y grupos» lists the groups and group folders of `aps/provisionador/teams.py`
  and what «Retirar» does; «Operaciones» lists the backup, the daily jobs window and the host timers in UTC, without the
  weekly re-provisioning or the firewall commands; «territorio» says that an administrator chooses the comuna in the
  app; «Búsqueda de contenido en Archivos» names the step that builds the full-text index, and «Almacenamiento externo»
  the step that adds the ISP's certificate.
- «Territorio» user manual (#375): the export table lists ODS, the format APS-Conecta/territorio@78575bf offers
  (`lib/Service/ExportService.php:39`, `src/components/ExportDialog.vue:44,83`): an editable spreadsheet of Places,
  those with no location included, that keeps the IDs to update them on import; the export refuses a selection
  that holds a Zone, a Route or a territorial division (`lib/Service/ExportService.php:98-99`), and «Análisis»
  with «Tipo de activo» set to «Lugar» leaves only Places (`src/analytics.js:20,45`); map layers and search filter the
  map, the list and «Índice», and «Análisis» has its own filters, whose results «Exportar resultados» exports
  (`src/components/AnalysisView.vue:10`, `src/App.vue:259-260,519-520,580`).
- «Epidemiología» (#373): `js/` and `css/` are build output that a clone builds with `npm ci && npm run build` and
  the signed release carries built, a real installation installs the signed release with no build step, the update
  steps apply to a clone that `EPI_CONTAINER` serves, build the frontend and run `occ upgrade` there, «Añadir una
  fuente» requires `npm run build` to produce `js/epidemiologia-main.mjs` and `css/epidemiologia-style.css`, and
  `EPI_CONTAINER`'s default is `aps-conecta-nextcloud`, as APS-Conecta/epidemiologia@41ce445's `.gitignore`,
  `.nextcloudignore`, `README.md` and `scripts/*.sh` set.
- «aps-common» (#380): the «Slug» row says that a slug keeps the letters `a` to `z` and the digits `0` to `9` of the
  fold, with one `_` per run of other characters between them and none at the ends, as `Text::slugFor()` builds it
  at APS-Conecta/aps-common@2e9c4f5; the «Plegado» row says that the PHP half removes combining marks (`\p{Mn}`) and
  the JS half removes the characters with the Unicode `Diacritic` property (`\p{Diacritic}`), spacing signs such as
  `^` and `·` included, as `Text::fold()` and `fold` in `js/filters.js` do at that commit.
- epidemiologia's catalogue `role` (#372), which the catalogue page and epidemiologia's About description show,
  names the three publishers whose information the app shows, MINSAL, the ISP and the OPS/OMS (APS-Conecta/epidemiologia@aaa923c
  `appinfo/info.xml:8-9`, `src/pure.js:35-51`), and holds no word of the _Avoid_ lists of epidemiologia's `CONTEXT.md`.
- «Epidemiología» (usuario) (#396): the `resumen` names the informe semanal de Circulación de Virus Respiratorios
  and the Tablero ETI e IRAG, and the steps of «Consultar el Tablero ETI e IRAG» name the pane by that name, as
  APS-Conecta/epidemiologia@aaa923c `CONTEXT.md:59-60` and `:71` and `src/panes.js:60` and `:65` set.
- totem's catalogue `role` (#367), which the catalogue page and totem's About description show, says what totem
  does in the terms of totem's glossary (APS-Conecta/totem@0f675f2 `CONTEXT.md`) and holds no word of its _Avoid_
  lists: the paciente saca su turno en el tótem, the ventanilla calls it and the pantalla de sala announces it.
- totem's developer page (#383): its `resumen` and opening paragraph hold no word of the _Avoid_ lists of
  APS-Conecta/totem@0f675f2 `CONTEXT.md`: the paciente saca su turno en el tótem, the ventanilla calls it and the
  pantalla de sala announces the llamado with a Spanish voice; its Ventanilla row names the main button that follows
  the turno's estado and, with a turno llamado, «Llamar de nuevo» and «No se presentó» (totem@0f675f2
  `README.md:15`).
- totem's «Novedades» page (#387): outside the Ventanilla's button labels, copied from totem@fb74812 (v0.3.0)
  `src/box/BoxView.vue`, and the clause on the statistics board, which the owner's exception at
  APS-Conecta/totem@0f675f2 `CONTEXT.md:9` keeps, its v0.3.0 row holds no word of the _Avoid_ lists of that
  `CONTEXT.md`: the paciente saca su turno en el tótem, preferente o general, and the ventanilla shows the main
  button that follows the turno's estado and, with a turno llamado, «Llamar de nuevo» and «No se presentó».
- «aps-common» and «Calidad» (#363): «aps-common» says that the package's first CI job checks each language's
  code style with the `style` target before the PHP suite, and its command block runs `npm ci` before `make test`;
  «Calidad» says that the `test` target first runs `style`, whose ESLint step runs on the host after `npm ci`, and
  then the PHP suite inside `Dockerfile.test`. Both cite the `style` target at APS-Conecta/aps-common@38c4b1a.
- «AIO» (desarrollo) (#400) states the fork layout of APS-Conecta/gestion-aio@0e5b448: the licence is
  `AGPL-3.0-or-later`, as the repository's landing, the SPDX header its `AGENTS.md` asks of each new file and upstream
  files such as `php/src/Data/OfficeSuite.php` declare, and AIO's page links the repository as its source code; `php/`
  is AIO's page, the mastercontainer's interface, whose Playwright suite and new upstream texts the page names as
  such; the fork builds the suite's own images.
- «AIO» (administración) (#389) states the install flow of APS-Conecta/gestion-aio@0e5b448: the one command checks the
  server, verifies the bundle's sha256, installs Docker Engine when missing, starts the mastercontainer and the
  Provisionador and prints the one-time link; store apps come from Nextcloud's open app store; the lock file lives in
  the Provisionador's folder; an upgrade reruns the one command; the containers are `nextcloud-aio-*`. The bundle
  signature, the `aps-conecta` command and its subcommands, the proxy profile, the provisioning phases, the silent
  install, the commune data import and the AppAPI section leave the page.
- Pages that named the deleted `gestion` and `instalador` repositories (#364) state what gestion-aio does at
  APS-Conecta/gestion-aio@02cde2f, or drop the line where gestion-aio has no counterpart: the install folder
  `/opt/aps-conecta/gestion`, the suite manifest `aps/provisionador/apps.json`, the Provisionador's steps, the static
  gates and CI of gestion-aio on «AIO» and «Calidad», and the adaptations table of the legal notice. The «Entorno»
  page, the development stack of «Arquitectura» and the organization drift gate leave the site. «Documentación»,
  «Estadística», «IntraVox» and «files-fulltextsearch» drop the ADR numbers of the deleted `gestion` repository.
- files-upload-guard pages (#378) say that gestion-aio installs the app among the suite's default apps from its
  newest signed release the running Nextcloud admits (APS-Conecta/gestion-aio@02cde2f `aps/provisionador/apps.json:5`),
  and the developer page cites gestion-aio's `aps/keep-list.txt:57` for why the suite keeps the app and when it
  goes; its tests row names the 13 checks of `tests/staging.php` (APS-Conecta/files-upload-guard@b971b84), and
  the deleted installer's phase, ADR and acceptance test leave the pages.
- «Buscador Documental» (#382): the S6 «Pila» line says that `js/` and `css/` are built and not committed, as
  ADR-0016's amendment of 2026-10-23 decides; the `make -C app build-js` line says that `.github/workflows/release.yml`
  builds and packs the bundle through the org's shared workflow on each pull request and `v*` tag; the
  `make -C app test-js` line gives no test count and names the four source rules of `app/src/test/lint.test.js`; the
  S4 «Búsqueda» line says that page 1 rechecks the ranked list in order and stores the ids of at most 100 readable
  files, as `Searcher` does at APS-Conecta/buscador-documental@6547bc2.
- «IA» pages (#340): the developer page lists ia's decision records 0001–0006, each with its rule at
  APS-Conecta/ia@5a04470, and the «Escriba Virtual» admin page says that the Recording and Transcript files stay
  out of backups while parts of the Transcript pass through the database, which the nightly backup copies, until the
  Acta is written; its fixed rules say the Recording and Transcript go when the Acta is finalized or a day after.
- «Tema» (#348): the shared style check's paragraph names its colour-name and font-family checks, says
  that a template's `style` and SVG paint attributes are read as style, that `transparent`,
  `currentColor` and `none` pass and that a colour or font family in a script is not checked, as
  `scripts/style-check.sh` reads at APS-Conecta/.github@56370c5.
- «aps-common» (#341): the page names the six apps whose `aps-sync` copies the package and the five whose CI
  runs `aps-drift`, each cited at a pinned sha, in place of four and three. It says the path repository and
  the autoloader belong to the apps that copy the PHP half, that epidemiologia's `aps-sync` copies `js/` only, and
  that the doctrine covers what the apps copy; the licence cites `composer.json`, and the sentence on a
  🔗 Integrator routine leaves (aps-common#9 removed the routine).
- «Estándares de código» (#339): rules 2 (KISS), 4 (DRY), 5 (SOLID) and 9 (logs) say what reviewers
  enforce, and rule 13 (one code style per language, each language's standard tool) and rule 14
  (dependencies) join the table, as spec APS-Conecta/ia#110 sets.
- `ia` is an optional app of the suite, as gestion-aio's Suite manifest lists it (APS-Conecta/gestion-aio#189,
  #337): its catalogue row is a `nextcloud-app` row with its news page `proyecto/novedades/ia.md`,
  `componentes.yml` gains its `own-app` row, its development page includes its generated reference and
  module map, its pages say it is offered off by default, the «IA local» step's values, Cargo list and
  minimum server are what gestion-aio#189 sets, and every list of the optional apps names it.
- «IA» (#328): `desarrollo/ia.md` says its tests live at two seams, the integration suite
  through its OCS API and `occ` and the browser suite, headless Chromium on «IA»'s page with
  a synthetic meeting as the microphone, both against the throwaway instance with the real
  Model and Speech model, as APS-Conecta/ia#77 ships them.
- «Recursos Humanos» as an optional app (#329): every list of the optional apps names it, and the
  install, «Recursos Humanos» and developer pages say that the install creates
  `Unidades/Recursos Humanos` when the establishment chooses the app (APS-Conecta/gestion-aio#185),
  that the app sets that folder's groups from then on, that an upgrade of a suite installed with
  the app creates the folder again when it is missing, and that a suite installed without the app
  needs it created by hand.
- «IA» (#330): `usuario/ia.md` describes «Para ti», an Edition's «Para ti en esta edición»,
  «Documentos» and a document's Reading without the Cargos a Reading names, as APS-Conecta/ia#89
  ships them hidden, and says why in one sentence; the «Para ti», Edition and «Documentos»
  screenshots are retaken from ia's `main` at that merge.
- `recursos-humanos` is an optional app of the suite, as gestion-aio's Suite manifest lists it
  (#332): its catalogue row is a `nextcloud-app` row with its news page
  `proyecto/novedades/recursos-humanos.md`, `componentes.yml` gains its `own-app` row, its
  development page includes its generated reference and module map, and its three pages say it
  is offered off by default.
- «Tema» (#288) describes gestion-aio's theme as it is built: the brand token file, the variable
  map (linked), the theme step, the legacy screens, the guards, how to change a colour and the
  measured rules. `tools/tests/test_tema.py`, which the unit-test step runs with `APS_ORG_ROOT`,
  holds it to gestion-aio: each file it names links to its repository's `main` and is in the
  roster checkout, and each other name it writes in code is in a file it links.
- The site's stylesheet and Furo variables (#287) take every brand colour and font from the
  brand token file the brand fetch serves at `_static/brand/`, with the fonts beside it under the
  suite's file names; the off-palette `#d0c4e8`, `#f7f5fb` and `#e06f00` take the nearest roles,
  violet-tint-hover, violet-wash and warning.
- `desarrollo/estadistica` (#297): `Completeness` compares a servicio with the same months of
  the nearest complete year (estadistica#24).
- `desarrollo/estadistica` (#298): a código its year's dictionary lacks takes the nearest later
  year's label, else the nearest earlier year's, marked «etiqueta de <año>» (estadistica#26).
- `desarrollo/estadistica` (#299): the known limitations list only B-012 under «Interfaz», since
  estadistica's production build ships no CSS source maps (estadistica#23).
- `desarrollo/estadistica` (#300): the template debt lists only B-016, the `.htaccess` 403s, and
  the browser check leaves «Pruebas fuera de CI», since estadistica's main delivers B-015, B-017,
  B-018 and B-019 (estadistica#104–#107).
- `desarrollo/estadistica` (#302): B-032 narrows to a national whole-hoja consulta grouped by
  columna, and the snapshot transaction also sets JIT off (estadistica#27).

### Changed

- The tooling reads the suite repo (`instalador`) instead of the old gestion: `fetch-brand.sh`,
  `upstream.yml` (Nextcloud major from `Containers/nextcloud`), `gen-catalogo.py` (parity against
  `apps.json`, the single app manifest), `gen-componentes.py`, `build.yml` (`SUITE_SRC`).
- Site pages that linked gestion ADRs or docs repointed at the suite repo's renumbered ADRs or
  at this site (instalador #51); the wizard step renumbering and the retired `/tiles/` route
  followed the OSM basemap change through `aio`, `calidad`, `arquitectura`, `operaciones`.
- `.github/`: the vendored `repo-docs.py`, profiles, issue/PR templates, `CODEOWNERS` and canon
  markers removed (org defaults and this repo's own gates cover them).

- `desarrollo/apis/`: the APIs section (index plus five pages: Geoportal de Chile CSW and GeoServer, health/education/bomberos layers, administrative boundaries, FONASA and ciclovías, platform and internal REST). `Databases/APIs/catalog.yaml` stays the owner of each service's status.
- Catalogue row for `buscador-documental` (kind `app-in-design`: registered, not distributed with the suite, exempt from OWN_APPS parity and from the map scan) with three `esqueleto: borrador` placeholder pages (usuario, administracion/ia, desarrollo); `gen-catalogo.py` roster 16 → 17. The full Spanish drafts live in `APS-Conecta/buscador-documental`, `buscador/docs-site/`.
- Initial Spanish documentation site for APS Conecta (docs-es R2): Sphinx +
  MyST-Parser + sphinx_rtd_theme with build-time brand transplant, the four
  Spanish audience trees (`usuario/`, `administracion/`, `desarrollo/`,
  `proyecto/`), `aviso.md`, `catalogo.yml` (15 repos) with generated catalog
  and per-app reference pages, graphify module maps, README quickstart
  includes, tracker pages, `build.yml` (CI + Pages), `about-sync.yml`, and
  the governance set (COPYING CC BY 3.0, AGPL, REUSE, canon files).
- Per-app release notes (scribe S2a): `proyecto/novedades/` holds one page per
  catalog row whose `kind` is suite, distribution-fork or nextcloud-app, listed in
  that row's `manuals`. `gen-catalogo.py` fails the build when such a row lacks its
  page, so the page set follows the catalog.
- Daily `schedule:` on `build.yml` (09:30 UTC) that also deploys, so
  the generated reference follows every repo's `main` on days nothing merges here.
- The base-platform machinery (scribe S2b): `upstream.yml` (source rule
  `nextcloud/documentation` `stable<major>`, the site-wide rename rule, and the map
  of all 509 upstream docs to APS pages); `tools/upstreamlib.py`, its one reader;
  the `{upstream}` directive (marker, attribution, «difiere» notice) and the
  `nc-doc`/`nc-ref` roles, which resolve to the woven APS page or to
  docs.nextcloud.com; `_ext/rebrand.py` («Nextcloud» → «APS Conecta Gestión» on
  every page except code, URLs, attribution, legal names and the legal notice);
  `tools/upstream-fidelity.py` and `tools/rebrand-check.py`, both in CI;
  `glosario.yml` published as `proyecto/glosario`; `tools/fetch-upstream.sh`;
  unit tests under `tools/tests/`.
- The legal notice states where everything comes from (scribe S2c): `aviso.md`
  «Origen: distribución derivada de Nextcloud» — the problem (no reliable document
  version in a CESFAM) and the goal (a primary-care centre installs the platform
  without a system administrator), the unmodified base, what APS modifies, the
  primary-care adaptations, own code, the manual text, and a components table
  generated from `componentes.yml` by `tools/gen-componentes.py` (versions from
  gestion `compose.yaml`/`VENDOR`, patch counts from the `.patch` files and the AIO
  queue; the build fails when gestion ships a component the file does not list, or
  the file lists one gestion no longer ships). The footer links it on every page.
- The site design (scribe S2d): Furo with the APS palette and fonts through its CSS
  variables, light only (`_templates/base.html`), Spanish interface strings
  (`locales/es/LC_MESSAGES/sphinx.po`); Pagefind instant search in the sidebar with
  `audiencia` and `apps` filters from each page's front matter (`_ext/pagefind_meta.py`,
  `pagefind.yml`), built by `make html`; every page typed with `tipo`, `audiencia`,
  `apps` and `resumen` and opted into repo-docs `site-structure` (`.github/site-structure`),
  placeholders marked `esqueleto: borrador`; chapters the upstream map turns into folders
  moved to `<chapter>/index.md` with a glob toctree; `check-site.py` re-targeted (brand
  sidebar, light under a dark preference, no sideways scroll at 360 px, drawer, Pagefind
  query and filter).
- The AI disclosure (scribe S2e): `aviso.md` «Uso de inteligencia artificial» — how
  APS Conecta Gestión is built (vibe coding from Daniel Espinoza Charrier's idea,
  through rpiv, Claude Code multi-agent workflows, Claude routines, pi and Jules),
  a tools-and-models table generated from `ia.yml` by `tools/gen-ia.py`, what AI
  writes and what it does not, and how each change is reviewed. `tools/ia-check.py`
  and the weekly `ia-check` workflow fail when an APS-authored commit carries a
  Co-Authored-By model or a bot author `ia.yml` does not declare (12,018 commits
  scanned on 2026-10-09: 0 problems).

### Changed

- `tools/gen-catalogo.py` reads the `OWN_APPS` parity registry from `instalador` (`provisioning/phases/12-apps.sh`) instead of `gestion`, which is about to delete its frozen copy of the executor (gestion #245); the missing-registry error names the instalador path, and `--selftest` pins the lookup. `build.yml` needs no change: `instalador` is already a roster row, so it is cloned beside `gestion`. Prose in `desarrollo/documentation.md` and `desarrollo/repo-docs.md` follows.
- `tools/gen-inicio-rapido.py` pins (`--selftest`) re-verified against the live org (2026-10-18): six READMEs now carry the quickstart section (repo-docs, aps-common, Databases, epidemiologia, estadistica, farmacia); `instalador` replaces `rpiv-artifacts` among the repos without a root `README.md`.
- `README.md` status brought current (site built and published on Pages, four audience trees populated).
- APS-Conecta/AIO is gone from the catalogue (roster 15 → 14) and from the generators' pins; `desarrollo/aio.md`, `desarrollo/instalador.md` and `administracion/aio.md` now say the repository was deleted after instalador absorbed it, with its full commit history. The two `aio` pages stay: they document the fork, which instalador now holds.
- Theme: `sphinx_rtd_theme` → Furo (scribe Q22); `catalogo.yml` paths follow the
  chapter folders.
- `catalogo.yml` `manuals` accept nested pages (`<audience>/<dir>/<page>.md`).
- Vendored repo-docs re-rendered to canon after repo-docs #11 (no `Docs:` line in
  the PR gate) and #12 (the opt-in `site-structure` rule).
