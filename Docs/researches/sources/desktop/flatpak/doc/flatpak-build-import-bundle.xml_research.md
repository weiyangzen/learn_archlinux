# Research: sources/desktop/flatpak/doc/flatpak-build-import-bundle.xml

Source group: `group-009668-3cda12f22c75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/flatpak/doc/docbook.css`
- **Purpose:** Styling for generated DocBook/HTML command docs.
- **Important symbols/config:** Class selectors for `.permission`, `.synopsis`, `.programlisting`, `.variablelist`, `div.table table`, link hover behavior, and basic typography.
- **Dependencies:** Assumes DocBook HTML output emits these class names/structures.
- **Integration role:** Presentation layer for the manpage-like web docs.
- **Risks:** `div.toc { border: 2em; }` is unusual/incomplete-looking CSS; global `a { text-decoration:none; }` can reduce link discoverability.
- **Study notes:** Map selectors back to generated DocBook HTML to verify which are still used.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-bundle.xml`
- **Purpose:** Documents `flatpak build-bundle` for creating single-file bundles from a local repo.
- **Important symbols/config:** Positional args `LOCATION FILENAME NAME [BRANCH]`; key options `--repo-url`, `--runtime-repo`, `--gpg-keys`, `--from-commit`, `--oci`, `--oci-layer-compress`.
- **Dependencies:** Flatpak repository state, OSTree static deltas, optional GPG tooling, optional OCI workflow.
- **Integration role:** Packaging/export step after repository content exists.
- **Risks:** Bundle format changes with `--oci`; update behavior depends on correct `--repo-url`/runtime repo metadata.
- **Study notes:** Compare with `build-export`, `build-import-bundle`, and `install --bundle/--image`.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-commit-from.xml`
- **Purpose:** Documents creating new commits in destination repo from source commits/refs (same or different repo).
- **Important symbols/config:** `DST-REPO DST-REF`; `--src-repo`, `--src-ref`, `--untrusted`, `--gpg-sign`, `--subset`, `--extra-collection-id`, EOL flags, `--timestamp`.
- **Dependencies:** OSTree commit graph, collection IDs, optional GPG signing.
- **Integration role:** Curation/promote workflow (e.g., clean, re-signed commits).
- **Risks:** Trust boundary (`--untrusted`), summary staleness when `--no-update-summary`, metadata/signing mistakes; duplicated `--disable-fsync` entry indicates doc maintenance drift.
- **Study notes:** Trace how rewritten commits affect deltas and repo summary regeneration.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-export.xml`
- **Purpose:** Documents exporting a finalized build directory into an OSTree repo.
- **Important symbols/config:** `LOCATION DIRECTORY [BRANCH]`; commit filter includes only `files/`, `export/`, `metadata`; options for `--collection-id`, include/exclude patterns, `--metadata`, `--files`, signing, appstream/summary updates.
- **Dependencies:** Requires build dir finalized by `build-finish`; OSTree repo operations.
- **Integration role:** Main publish step from build artifact to repository history.
- **Risks:** Forgetting summary/appstream updates; wrong collection ID for public distribution; exclude/include rules can accidentally omit required files.
- **Study notes:** Pair with `build-update-repo` behavior and branch/ref naming conventions.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-finish.xml`
- **Purpose:** Documents finalization of build directories before export.
- **Important symbols/config:** Very large permission surface (`--share`, `--socket`, `--device`, `--filesystem`, bus policies, env, extensions, USB portal rules, conditional `*-if` options, runtime/sdk overrides, extra-data).
- **Dependencies:** Build dir layout (`files`, `metadata`), metadata schema (`flatpak-metadata(5)`), runtime permission inheritance.
- **Integration role:** Security and runtime-contract definition stage between build and export.
- **Risks:** Over-permissioning, conflicting overrides, version-gated options (`since 1.15/1.17`), inherited runtime permissions may surprise unless disabled.
- **Study notes:** Treat as policy authoring reference; test with minimal privileges then add only required capabilities.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-import-bundle.xml`
- **Purpose:** Documents importing `.flatpak` bundle (or OCI image) into local repo.
- **Important symbols/config:** `LOCATION FILENAME`; options `--ref`, `--oci`, summary/appstream update, signing.
- **Dependencies:** Output format from `build-bundle`; OSTree repository.
- **Integration role:** Inbound path for offline/transferred artifacts into repo.
- **Risks:** Ref override can relabel unexpectedly; `--no-update-summary` leaves repo not ready for HTTP serving.
- **Study notes:** Check parity with `install --bundle/--image` and repo signing practices.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-init.xml`
- **Purpose:** Documents initialization of build directory with app ID, SDK, runtime, branch.
- **Important symbols/config:** Creates `metadata`, `files/`, `var/`; options for arch, writable SDK, tags/extensions, update mode, base app/version, type (`app|runtime|extension`).
- **Dependencies:** Installed SDK/runtime refs; optional base app content.
- **Integration role:** Entry point for `build -> finish -> export` pipeline.
- **Risks:** Re-init behavior unless `--update`; writable SDK can create non-reproducible build assumptions.
- **Study notes:** Verify `--type` and `--sdk-dir` interactions before multi-artifact builds.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-sign.xml`
- **Purpose:** Documents adding GPG signatures to app/runtime commits in a local repo.
- **Important symbols/config:** `LOCATION ID [BRANCH]`; `--gpg-sign`, `--gpg-homedir`, `--runtime`, `--arch`.
- **Dependencies:** Existing commit in repo and available GPG keys.
- **Integration role:** Post-export trust hardening or additional signature workflow.
- **Risks:** Signing wrong arch/branch/ref; key management errors.
- **Study notes:** Compare with signing during `build-export` and `build-update-repo`.

## FILE: `sources/desktop/flatpak/doc/flatpak-build-update-repo.xml`
- **Purpose:** Documents summary/metadata refresh for repositories.
- **Important symbols/config:** Repo identity metadata (`--title`, `--description`, `--homepage`, `--icon`), collection deployment flags, GPG import/sign, static deltas, prune controls.
- **Dependencies:** OSTree summary mechanics and optional GPG.
- **Integration role:** Required publishing/serving maintenance after repo changes.
- **Risks:** `--deploy-collection-id` described as irreversible once published; prune/depth can remove needed history; missing summary breaks remote usability.
- **Study notes:** Operational command for CI release jobs after imports/exports.

## FILE: `sources/desktop/flatpak/doc/flatpak-build.xml`
- **Purpose:** Documents running build commands inside initialized Flatpak build sandbox.
- **Important symbols/config:** Mount model (`/usr`, `/app`, `/var`), sandbox overrides (share/socket/device/filesystem/env/bus/policy), bind mounts, readonly mode, metadata override.
- **Dependencies:** Directory initialized via `build-init`; metadata-driven runtime context.
- **Integration role:** Iterative build/test execution environment.
- **Risks:** Temporary permission overrides may diverge from final app permissions; pre-1.17 host FS default note can affect reproducibility/security assumptions.
- **Study notes:** Cross-check with `build-finish` to align dev-time overrides vs shipped metadata.

## FILE: `sources/desktop/flatpak/doc/flatpak-config.xml`
- **Purpose:** Documents global/per-installation Flatpak config key management.
- **Important symbols/config:** Keys `languages`, `extra-languages`, `report-os-info`; actions `--list/--set/--unset/--get`; scope selectors (`--user`, `--system`, `--installation`).
- **Dependencies:** Installation config directories and locale/environment behavior.
- **Integration role:** Administrative tuning for installation behavior and privacy header reporting.
- **Risks:** Misconfigured language keys can affect locale extension pull behavior.
- **Study notes:** Distinguish global config here from per-remote (`remote-modify`) and per-app (`override`) settings.

## FILE: `sources/desktop/flatpak/doc/flatpak-create-usb.xml`
- **Purpose:** Documents creating sideloadable USB repositories from installed refs.
- **Important symbols/config:** `MOUNT-PATH REF...`; installation scope selectors, `--destination-repo`, `--allow-partial`, app/runtime assumption flags.
- **Dependencies:** Installed refs, configured remotes/collection IDs, OSTree sideload discovery paths.
- **Integration role:** Offline/air-gapped transfer and caching workflow.
- **Risks:** Mixed-installation refs are invalid; partial exports (locales) may fail on destination config differences.
- **Study notes:** Pair with `install --sideload-repo` behavior and collection ID prerequisites.

## FILE: `sources/desktop/flatpak/doc/flatpak-docs.xml.in`
- **Purpose:** Top-level DocBook reference index template for Flatpak docs.
- **Important symbols/config:** `@VERSION@`, `@srcdir@` substitutions; XInclude list ordering for commands/file formats.
- **Dependencies:** Build system templating and all included XML doc files.
- **Integration role:** Aggregates individual command manpages into one reference manual.
- **Risks:** Missing include files break doc build; ordering determines reference flow.
- **Study notes:** Useful manifest for repo-wide documentation coverage mapping.

## FILE: `sources/desktop/flatpak/doc/flatpak-document-export.xml`
- **Purpose:** Documents exporting local files into document portal for sandboxed app access.
- **Important symbols/config:** `FILE`; flags for unique/transient/noexist; per-app grant/revoke capabilities (`read/write/delete/grant-permission`).
- **Dependencies:** Document portal and FUSE path `/run/user/$UID/doc/`.
- **Integration role:** Fine-grained ad-hoc file sharing into sandbox apps.
- **Risks:** Over-granting write/delete or grant-permission privileges to apps.
- **Study notes:** Connect with `document-info`, `documents`, and `document-unexport` lifecycle.

## FILE: `sources/desktop/flatpak/doc/flatpak-document-info.xml`
- **Purpose:** Documents querying metadata about exported document-portal files.
- **Important symbols/config:** Accepts portal path or original path; outputs doc ID/path/origin/per-app permissions.
- **Dependencies:** Existing exported document entries.
- **Integration role:** Inspection/debug tool for portal permissions.
- **Risks:** Limited if file/doc was removed.
- **Study notes:** Use to audit least-privilege grants before unexporting or modifying permissions.

## FILE: `sources/desktop/flatpak/doc/flatpak-document-unexport.xml`
- **Purpose:** Documents removing document portal export entries.
- **Important symbols/config:** `--doc-id` to target ID directly even when file path no longer exists.
- **Dependencies:** Document portal state.
- **Integration role:** Cleanup/revocation endpoint in document-sharing flow.
- **Risks:** Immediate access revocation for all sandbox apps relying on that doc entry.
- **Study notes:** Prefer `--doc-id` for deleted/moved files.

## FILE: `sources/desktop/flatpak/doc/flatpak-documents.xml`
- **Purpose:** Documents listing exported document-portal files.
- **Important symbols/config:** Optional `APPID` filter; standard verbosity flags.
- **Dependencies:** Document portal database/state.
- **Integration role:** Inventory view for exported files and target apps.
- **Risks:** Operationally low; mostly observability.
- **Study notes:** Baseline command for periodic permission audits.

## FILE: `sources/desktop/flatpak/doc/flatpak-enter.xml`
- **Purpose:** Documents entering a running sandbox and executing commands inside it.
- **Important symbols/config:** `INSTANCE COMMAND [ARG...]`; instance can be PID/app ID/instance ID.
- **Dependencies:** Running Flatpak sandbox; may require user namespaces or `sudo -E`.
- **Integration role:** Live debugging and inspection of runtime state.
- **Risks:** Elevated invocation fallback (`sudo`) and command execution inside app context can be sensitive.
- **Study notes:** Use with `flatpak ps` for stable instance targeting.

## FILE: `sources/desktop/flatpak/doc/flatpak-history.xml`
- **Purpose:** Documents viewing install/update/remove history from journal.
- **Important symbols/config:** Time filters (`--since/--until`), ordering (`--reverse`), scoped installations, customizable columns.
- **Dependencies:** systemd journal entries with Flatpak message ID.
- **Integration role:** Audit trail and troubleshooting of deployment events.
- **Risks:** History availability depends on journal retention/policies.
- **Study notes:** `--columns=help`/`all` provides schema for automation/reporting.

## FILE: `sources/desktop/flatpak/doc/flatpak-info.xml`
- **Purpose:** Documents querying installed app/runtime metadata and machine-readable fields.
- **Important symbols/config:** selectors for ref/origin/commit/size/metadata/runtime/sdk/permissions/location/extensions/file access.
- **Dependencies:** Installed refs across selected installations/architectures.
- **Integration role:** Primary introspection command for deployment state and policy checks.
- **Risks:** Ambiguity across user/system installs if scope not specified.
- **Study notes:** Script-friendly when combining `--show-*` options.

## FILE: `sources/desktop/flatpak/doc/flatpak-install.xml`
- **Purpose:** Documents installation/update-style entrypoint from remotes, bundles, flatpakref, or OCI images.
- **Important symbols/config:** Dual synopsis (remote+refs or direct source), partial ref matching/fuzzy behavior, sideload repo support, dependency/related/debug/sdk controls, noninteractive automation flags.
- **Dependencies:** Remote configuration, optional sideload repos/collection IDs, OCI transport support, GPG keys for bundle validation.
- **Integration role:** Main acquisition path for apps/runtimes.
- **Risks:** Fuzzy matching can install unintended refs without careful noninteractive controls; `--no-deps`/`--no-related` may create incomplete environments.
- **Study notes:** For automation, combine explicit refs with `--assumeyes`/`--noninteractive` and pinned sources.

## FILE: `sources/desktop/flatpak/doc/flatpak-installation.xml`
- **Purpose:** Defines config file format for additional system-wide installation locations.
- **Important symbols/config:** INI section `[Installation "NAME"]`; keys `Path` (required), `DisplayName`, `Priority`, `StorageType`.
- **Dependencies:** `/etc/flatpak/installations.d/*.conf`.
- **Integration role:** Multi-installation topology for system-level Flatpak management.
- **Risks:** Misconfigured `Path` or conflicting priorities can affect admin expectations/tools.
- **Study notes:** Foundation for commands using `--installation=NAME`.

## FILE: `sources/desktop/flatpak/doc/flatpak-kill.xml`
- **Purpose:** Documents stopping a running Flatpak instance.
- **Important symbols/config:** Single `INSTANCE` argument (instance ID or app ID).
- **Dependencies:** Running instance discovery via `flatpak ps`.
- **Integration role:** Operational control for stuck/misbehaving apps.
- **Risks:** App ID targeting may affect multiple expectations if user intended one instance.
- **Study notes:** Pair with `flatpak ps` and `flatpak enter` for diagnose-then-stop workflows.

## FILE: `sources/desktop/flatpak/doc/flatpak-list.xml`
- **Purpose:** Documents listing installed apps/runtimes with optional filtering and columns.
- **Important symbols/config:** scope/arch filters, `--app`/`--runtime`, hidden extension visibility (`--all`), runtime reverse lookup (`--app-runtime`), column schema.
- **Dependencies:** Installation metadata database.
- **Integration role:** Core inventory/reporting command.
- **Risks:** Default output hides locale/debug extensions unless `--all`, which can mislead storage/debug audits.
- **Study notes:** Use `--columns` for stable scripting instead of parsing human-friendly defaults.

## FILE: `sources/desktop/flatpak/doc/flatpak-make-current.xml`
- **Purpose:** Documents switching which installed branch is “current” (host-visible exports).
- **Important symbols/config:** `APP BRANCH`; scope and arch options.
- **Dependencies:** Multiple installed branches of same app.
- **Integration role:** Controls desktop/icon/export selection when parallel branches exist.
- **Risks:** Changing current branch can alter host launch behavior unexpectedly.
- **Study notes:** Operationally important when testing/staging alternate branches.

## FILE: `sources/desktop/flatpak/doc/flatpak-mask.xml`
- **Purpose:** Documents masking refs from updates/auto-installation.
- **Important symbols/config:** Pattern-based partial refs with `*`; list when no args; `--remove` to unmask; scope options.
- **Dependencies:** Installation-level mask list state.
- **Integration role:** Policy gate for pinning/barring problematic refs or extensions.
- **Risks:** Over-broad patterns can silently block desired updates; manual installs remain possible but pinned behavior may surprise operators.
- **Study notes:** Keep mask rules explicit and periodically audit with bare `flatpak mask`.

