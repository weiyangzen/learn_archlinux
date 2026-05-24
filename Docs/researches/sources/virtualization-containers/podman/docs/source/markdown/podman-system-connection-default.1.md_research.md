# Research: sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-default.1.md

Source group: `group-034623-97318bed0636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-pull.1.md.in`
- **Purpose:** User-facing reference for pulling images from registries/other transports into local Podman storage.
- **Important symbols/config:** `SOURCE` transport syntax, short-name resolution, `--policy` (`missing|never|always`), retry/tls/auth flags, `@@option` macro expansion points, short-name cache files, `registries.conf`, `TMPDIR`.
- **Dependencies/integration:** Depends on `containers-transports(5)`, registries config, auth material, and links to `podman-push/login`; consumed by generated manpage pipeline (`.md.in` template).
- **Risks:** Short-name ambiguity/squatting risk, remote-client transport limitations, potential insecure pulls if `--tls-verify=false`.
- **Study notes:** Focus on short-name alias flow and policy behavior; note remote-only `docker` transport constraint.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-push.1.md.in`
- **Purpose:** Documents pushing local images/manifests/indexes to registries or local/archive transports.
- **Important symbols/config:** `DESTINATION` transport handling, signing/encryption options (`--sign-*`, `--encryption-key`, `--encrypt-layer`), format selection, compression flags, `@@option` inclusions.
- **Dependencies/integration:** Tied to image signing stack (simple signing/sigstore), transport docs, auth/cert settings, and remote-client capability constraints.
- **Risks:** Misconfigured signatures/encryption; remote clients cannot use some signing flags; wrong transport/format can break downstream compatibility.
- **Study notes:** Compare with `pull` semantics; track what is remote-disabled vs local-only.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet-basic-usage.7.md`
- **Purpose:** Tutorial-style guide for Quadlet basics (container, volume, port publishing, systemd lifecycle).
- **Important symbols/config:** `.container`/`.volume` files, `[Unit]/[Container]/[Install]`, `WantedBy=multi-user.target`, rootless vs rootful paths and commands.
- **Dependencies/integration:** Integrates Quadlet with systemd (`daemon-reload`, `systemctl`, `journalctl`, `systemd-analyze`).
- **Risks:** User/system mode confusion, syntax errors causing missing generated services, false expectations on first-run volume output.
- **Study notes:** Good onboarding reference; map examples to `podman-systemd.unit(5)` semantics.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet-install.1.md`
- **Purpose:** CLI reference for installing single/multiple Quadlet files or app bundles.
- **Important symbols/config:** `podman quadlet install`, `.quadlets` multi-doc format with `---` + `# FileName=...`, `--reload-systemd`, `--replace`.
- **Dependencies/integration:** Writes into user systemd Quadlet dir and optionally reloads systemd; app grouping logic affects future removal behavior.
- **Risks:** Installing from directory/`.quadlets` couples files into one “application”; removing one member removes all.
- **Study notes:** Critical detail is install-unit granularity (single file vs app bundle).

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet-list.1.md.in`
- **Purpose:** Lists installed Quadlets with status and metadata.
- **Important symbols/config:** `--filter` (`name`, `status`, `pod`), `--format` Go template placeholders, `@@option noheading`.
- **Dependencies/integration:** Pulls status from corresponding systemd units; template-based output for scripting.
- **Risks:** Filter values are strict strings (status forms include slash pairs); easy to misuse if not exact.
- **Study notes:** Useful for inventory/automation; note `.md.in` template macros.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet-print.1.md`
- **Purpose:** Prints full Quadlet file contents (including comments).
- **Important symbols/config:** Aliases `print` and `cat`; simple positional quadlet argument.
- **Dependencies/integration:** Read-only helper tied to Quadlet store and `podman quadlet` command family.
- **Risks:** Minimal operational risk; may expose sensitive inline config if users store secrets in files.
- **Study notes:** Best paired with `list` for discover-then-inspect workflow.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet-rm.1.md`
- **Purpose:** Removes installed Quadlets (or applications).
- **Important symbols/config:** `--all`, `--force`, `--ignore`, `--reload-systemd`; app-level deletion rule.
- **Dependencies/integration:** Coordinates with install metadata and systemd reload behavior.
- **Risks:** Deleting one Quadlet in an app removes all app files; `--force` can disrupt running services.
- **Study notes:** Understand app-boundary semantics before cleanup automation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-quadlet.1.md`
- **Purpose:** Top-level index for Quadlet subcommands.
- **Important symbols/config:** Subcommand table (`install/list/print/rm`) and linkage to `podman-systemd.unit(5)`.
- **Dependencies/integration:** Entry point for declarative systemd-managed Podman resources.
- **Risks:** None directly; risk is conceptual if users assume orchestration-level features.
- **Study notes:** Use as command map; details live in subcommand manpages.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-remote.1.md`
- **Purpose:** Explains remote Podman CLI behavior, global options, env vars, URL schema, and exit codes.
- **Important symbols/config:** `--connection`, `--url`, `--identity`, env precedence (`CONTAINER_HOST`, `CONTAINER_SSHKEY`, etc.), `containers.conf` locations.
- **Dependencies/integration:** Couples local client with remote API service over SSH/TCP/unix; intersects `podman system connection` management.
- **Risks:** Insecure `tcp` usage, credential/path precedence confusion, platform-specific config path pitfalls.
- **Study notes:** Precedence tables are key; exit-code section mirrors `run` behavior expectations.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-rename.1.md`
- **Purpose:** Renames existing containers.
- **Important symbols/config:** Simple `container newname`; supports any container state.
- **Dependencies/integration:** Container metadata operation only (pods/volumes not supported).
- **Risks:** Running containers may continue emitting old name context until restart.
- **Study notes:** Good example of “metadata immediate, runtime effects delayed.”

## `sources/virtualization-containers/podman/docs/source/markdown/podman-restart.1.md.in`
- **Purpose:** Restart/start containers by ID/name, with broad selection controls.
- **Important symbols/config:** `--all`, `--running`, `--cidfile`, `--filter`, `--time`, `@@option latest`.
- **Dependencies/integration:** Uses common container filter framework; aligns with start/stop lifecycle commands.
- **Risks:** Wide filters or `--all` can disrupt services; ambiguous selection in scripted usage.
- **Study notes:** Compare with `start` and `stop` to understand lifecycle symmetry/asymmetry.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-rm.1.md.in`
- **Purpose:** Removes containers from host storage.
- **Important symbols/config:** `--force`, `--depend`, `--volumes`, `--cidfile`, filters, `--time` requires `--force`, explicit exit-status matrix.
- **Dependencies/integration:** Interacts with container dependency graph and anonymous volume cleanup.
- **Risks:** Forced removal can delete containers unknown to Podman (e.g., other engines) and remove paused/running workloads.
- **Study notes:** Exit codes 0/1/2/125 are important for robust automation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-rmi.1.md`
- **Purpose:** Removes local images (and optional dependent containers via `--force`).
- **Important symbols/config:** `--all`, `--force`, `--ignore`, `--no-prune`, dangling-parent behavior.
- **Dependencies/integration:** Local store cleanup; references skopeo for remote registry deletion.
- **Risks:** `--force` removes using containers; prune behavior may surprise if parent retention expected.
- **Study notes:** Distinguish local deletion (`rmi`) from remote deletion (`skopeo delete`).

## `sources/virtualization-containers/podman/docs/source/markdown/podman-run.1.md.in`
- **Purpose:** Comprehensive runtime reference for creating/running containers; largest option surface.
- **Important symbols/config:** Extensive `@@option` includes, transport matrix, env precedence rules, mount types, rootless requirements, conmon model, exit status.
- **Dependencies/integration:** Central integration point for storage/network/security/userns/systemd/healthcheck/secrets/SELinux/runtime configs; defaults via `containers.conf`.
- **Risks:** Misconfigured security flags (`--privileged`, label disable), networking/DNS conflicts, rootless UID/GID mapping issues, remote transport limits.
- **Study notes:** Treat as canonical behavior spec; prioritize sections on image transport, env precedence, mounts, rootless, and security options.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-save.1.md.in`
- **Purpose:** Saves images to stdout/file/directory in multiple archive formats.
- **Important symbols/config:** `--format`, `--multi-image-archive`, `--output`, `--uncompressed`, `@@option dir-compress`.
- **Dependencies/integration:** Pairs with `podman load`; uses transport format semantics from containers/image stack.
- **Risks:** Format mismatches affect interoperability; filename restrictions (`:`) can break scripts.
- **Study notes:** Docker-archive multi-image support is a key nuance.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-search.1.md.in`
- **Purpose:** Searches registries for images/tags.
- **Important symbols/config:** `--limit`, `--list-tags`, `--format`, `--compatible`, `--filter`, registries.conf default search set.
- **Dependencies/integration:** Depends on registry API behavior (v1/v2 differences), auth/certs, registries config.
- **Risks:** Not reliable for existence checks; registry support inconsistent; per-registry limit can mislead result counts.
- **Study notes:** Use for discovery, not validation; tag listing requires fully qualified image.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret-create.1.md`
- **Purpose:** Creates secrets from file/stdin/env with pluggable drivers.
- **Important symbols/config:** Drivers (`file`, `pass`, `shell`), `--replace` vs `--ignore` mutual exclusion, size cap (512kB), labels.
- **Dependencies/integration:** Integrates with `podman run --secret`, `podman login` use-cases, and secret driver backend configs.
- **Risks:** `--showsecret` elsewhere can leak values; shell driver scripts become trust boundary; env-based input can leak via process environment handling.
- **Study notes:** Rotation semantics: replace affects new containers only.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret-exists.1.md`
- **Purpose:** Boolean existence check for secrets.
- **Important symbols/config:** Exit codes `0` exists, `1` absent, `125` other errors.
- **Dependencies/integration:** Designed for scripting/guard checks in secret workflows.
- **Risks:** Minimal; misuse if scripts ignore non-125 failures.
- **Study notes:** Strong utility command for idempotent automation branches.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret-inspect.1.md`
- **Purpose:** Detailed inspection of secret metadata and optionally secret content.
- **Important symbols/config:** `--format`, `--pretty`, `--showsecret`, Go placeholders (`.Spec.*`, `.SecretData`).
- **Dependencies/integration:** Works with secret lifecycle and labeling conventions.
- **Risks:** `--showsecret` can expose sensitive material to terminal/logs/history.
- **Study notes:** Prefer metadata-only output in automation unless content is explicitly needed.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret-ls.1.md.in`
- **Purpose:** Lists available secrets with optional filtering/templating.
- **Important symbols/config:** `@@option filter.secret-ls`, `--format`, `--quiet`, `@@option noheading`.
- **Dependencies/integration:** Inventory command for secret management scripts.
- **Risks:** Name-only output may hide key metadata (driver/update times) if overused.
- **Study notes:** Template placeholders support concise audit/export views.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret-rm.1.md`
- **Purpose:** Removes one or more secrets.
- **Important symbols/config:** `--all`, `--ignore`; safety note for secrets already mounted into existing containers.
- **Dependencies/integration:** Secret lifecycle cleanup; behavior tied to copy-at-container-create model.
- **Risks:** False assumption that deleting secret updates running/created containers; it does not retroactively rotate.
- **Study notes:** Requires container recreation for effective secret rotation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-secret.1.md`
- **Purpose:** Top-level command index for secret subcommands.
- **Important symbols/config:** Subcommand matrix (`create`, `exists`, `inspect`, `ls`, `rm`).
- **Dependencies/integration:** Navigation hub for secret lifecycle docs.
- **Risks:** None directly.
- **Study notes:** Good anchor when mapping operational runbooks.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-start.1.md.in`
- **Purpose:** Starts one or more containers; optional attach/interactive behavior.
- **Important symbols/config:** `--all`, `--attach`, `--interactive`, filters, detach keys, sig-proxy, `latest` macro.
- **Dependencies/integration:** Works with container creation-time tty/interactive settings and filter system.
- **Risks:** Attach behavior constraints can surprise users; duplicate example blocks indicate doc maintenance noise.
- **Study notes:** Clarify difference between “start running container with attach” vs “start stopped container.”

## `sources/virtualization-containers/podman/docs/source/markdown/podman-stats.1.md.in`
- **Purpose:** Streams or snapshots container resource metrics.
- **Important symbols/config:** `--format` placeholders, `--interval`, `--no-stream`, `--all`, no-reset/no-trunc macros.
- **Dependencies/integration:** Depends on runtime/cgroup metrics and networking stack; rootless networking caveats.
- **Risks:** Rootless network metrics can be incomplete/misattributed (`lo` behavior with rootlesskit).
- **Study notes:** Prefer `--no-stream --format json` for machine parsing.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-stop.1.md.in`
- **Purpose:** Stops running containers with configurable grace period.
- **Important symbols/config:** `--time`, `--all`, `--cidfile`, filters, ignore/latest macros; SIGTERM then SIGKILL lifecycle.
- **Dependencies/integration:** Honors stop signal configured at image/create time.
- **Risks:** Too-short timeout can force-kill workloads; `--all` excludes paused containers (possible operator confusion).
- **Study notes:** Pair with `rm --time --force` semantics for shutdown/removal pipelines.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-check.1.md`
- **Purpose:** Validates storage consistency; optional automated repair/removal.
- **Important symbols/config:** `--quick`, `--repair`, `--force`, `--max` age heuristic for orphan layers.
- **Dependencies/integration:** Works across image/container storage layers, including cross-engine artifacts.
- **Risks:** Repair with force can remove containers tied to damaged images; running containers from other engines are unpredictable.
- **Study notes:** Strongly operational; run carefully during maintenance windows.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-add.1.md`
- **Purpose:** Adds named remote connection endpoints for Podman service access.
- **Important symbols/config:** Destination forms (`ssh`, `unix`, `tcp`), `--default`, `--identity`, `--socket-path`, TLS options.
- **Dependencies/integration:** Feeds `podman system connection` store and remote CLI resolution.
- **Risks:** Insecure endpoint choices (especially unauthenticated TCP) and key/cert misconfiguration.
- **Study notes:** Understand URI vs `--port`/`--socket-path` interactions.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-default.1.md`
- **Purpose:** Sets one named connection as default.
- **Important symbols/config:** Single positional `name`.
- **Dependencies/integration:** Affects default remote target resolution for future remote commands.
- **Risks:** Wrong default can redirect all remote operations to unintended host.
- **Study notes:** Use with clear naming conventions to avoid operator mistakes.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-list.1.md`
- **Purpose:** Lists configured service connections.
- **Important symbols/config:** `--format` placeholders (`.Default`, `.ReadWrite`, `.URI`, TLS fields), `--quiet`.
- **Dependencies/integration:** Reads mixed sources (editable JSON-backed vs read-only containers.conf entries).
- **Risks:** Misreading `ReadWrite=false` entries may lead to failed edit/remove expectations.
- **Study notes:** Template output is useful for health checks and inventory export.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-remove.1.md`
- **Purpose:** Deletes one or all named connections.
- **Important symbols/config:** `--all`.
- **Dependencies/integration:** Mutates connection registry used by remote commands.
- **Risks:** Removing defaults can break remote workflows until reconfigured.
- **Study notes:** Keep scripted backups of connection metadata if mass-removing.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection-rename.1.md`
- **Purpose:** Renames saved connection identifiers.
- **Important symbols/config:** positional `old new`.
- **Dependencies/integration:** Affects name-based references in user workflows/scripts.
- **Risks:** Script breakage if hardcoded old names remain.
- **Study notes:** Rename is metadata-only; endpoint URI remains unchanged.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-connection.1.md`
- **Purpose:** Top-level command group for connection management.
- **Important symbols/config:** Storage path behavior (`podman-connections.json`, `PODMAN_CONNECTIONS_CONF`, fallback config dirs), command table.
- **Dependencies/integration:** Bridges transient CLI operations with persistent remote endpoint config and `containers.conf`.
- **Risks:** Manual file edits discouraged; mixing file-managed and config-managed connections can confuse operators.
- **Study notes:** Key concept is `ReadWrite` origin: JSON-backed editable vs config-backed read-only.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-df.1.md`
- **Purpose:** Reports disk usage for images/containers/volumes.
- **Important symbols/config:** `--format`, `--verbose`; note about reclaimable-size inaccuracies for shared layers.
- **Dependencies/integration:** Consumes storage accounting from Podman store.
- **Risks:** Reclaimable estimates can overstate real prune gains.
- **Study notes:** Use as trend indicator, not exact reclaim predictor.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-hyperv-prep.1.md`
- **Purpose:** Windows admin helper to prepare/reset Hyper-V host requirements for Podman machine VSock.
- **Important symbols/config:** `--mounts`, `--status`, `--reset`, `--force`; registry entries + Hyper-V Administrators membership.
- **Dependencies/integration:** Windows-only; interacts with HKLM registry and local group membership.
- **Risks:** Requires elevated privileges; reset can disrupt existing machine access/mount behavior.
- **Study notes:** Newer operational surface (history April 2026); valuable for Windows fleet setup docs.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-migrate.1.md`
- **Purpose:** Migrates containers/state for version/runtime/db transitions.
- **Important symbols/config:** `--migrate-db` (BoltDB→SQLite in Podman 6), `--new-runtime`, rootless pause-process/subuid/subgid notes.
- **Dependencies/integration:** Intersects database backend, runtime selection, systemd services (must stop competing Podman processes).
- **Risks:** Race conditions during migration, runtime incompatibilities after forced switch.
- **Study notes:** Migration preconditions are operationally critical; reboot path often safer.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-prune.1.md`
- **Purpose:** Removes unused resources (containers/images/pods/networks, optionally volumes/build artifacts).
- **Important symbols/config:** `--all`, `--build`, `--external`, `--filter` (`label`, `until`), `--volumes`, `--force`.
- **Dependencies/integration:** Storage/network/build cache cleanup with optional transient-store external cleanup mode.
- **Risks:** Data loss potential with aggressive flags; `--build` unsafe during active builds; `--external` changes default prune semantics.
- **Study notes:** Understand incompatibility (`--external` vs `--all`/`--filter`) before automation.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-renumber.1.md`
- **Purpose:** Reallocates lock numbers after `num_locks` changes or legacy lock model migration.
- **Important symbols/config:** Dependency on `containers.conf` `num_locks`.
- **Dependencies/integration:** Needed for pod/container lock consistency across Podman startup and object creation.
- **Risks:** Running alongside other Podman processes may produce contention/inconsistency.
- **Study notes:** Mandatory after lock-count changes to avoid startup errors.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-reset.1.md`
- **Purpose:** Full destructive reset of Podman storage/resources/machines to clean initial state.
- **Important symbols/config:** Removes graphRoot/runRoot; must run before changing key storage settings (`driver`, `static_dir`, etc.); `--force`.
- **Dependencies/integration:** Reads current config to locate storage paths; may require manual restart of `podman.service/socket`.
- **Risks:** High data-loss risk if paths are misconfigured or important; config changed before reset can leave stale data.
- **Study notes:** Sequence (reset before config mutation) is the core operational warning.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system-service.1.md`
- **Purpose:** Runs Podman REST API service (Docker-compat + Libpod APIs), typically via systemd socket activation.
- **Important symbols/config:** Endpoint URI, `--time`, TLS triple (`--tls-cert`, `--tls-key`, `--tls-client-ca`), `--cors`, default sockets for root/rootless.
- **Dependencies/integration:** Strongly tied to systemd units/sockets and remote clients (`podman-remote`, `DOCKER_HOST` tooling).
- **Risks:** API grants full Podman control; insecure TCP exposure without mTLS is dangerous.
- **Study notes:** Security section is central; socket-permissions and SSH forwarding are preferred access patterns.

## `sources/virtualization-containers/podman/docs/source/markdown/podman-system.1.md`
- **Purpose:** Top-level index for `podman system` command family.
- **Important symbols/config:** Command table covering check/connection/hyperv-prep/df/events/info/migrate/prune/renumber/reset/service.
- **Dependencies/integration:** Organizes lifecycle/maintenance/admin subcommands.
- **Risks:** None direct; broad command family includes highly destructive operations.
- **Study notes:** Good taxonomy entry point for system-level Podman operations.

