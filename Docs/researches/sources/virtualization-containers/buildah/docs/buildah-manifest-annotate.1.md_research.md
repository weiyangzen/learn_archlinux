# Research: sources/virtualization-containers/buildah/docs/buildah-manifest-annotate.1.md

Source group: `group-027254-2f76f0bc79cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/docs/Makefile`
- **Purpose:** Builds manpages from `*.md`, installs them under man1, and cleans generated pages.
- **Important symbols/config:** `PREFIX/DATADIR/MANDIR`, `GOMD2MAN`, OS-specific `SED` (`gsed` on FreeBSD), `docs`, pattern rule `%.1: %.1.md`, `install`, `clean`.
- **Dependencies:** `go-md2man` binary at `../tests/tools/build/go-md2man`; `sed/gsed`; standard `install`.
- **Integration role:** Core docs pipeline converting Markdown to rendered CLI manpages used by packaging/install targets.
- **Risks:** Sed-based link/HTML stripping may remove intended content; hardcoded `GOMD2MAN` path can break in nonstandard build envs.
- **Study notes:** Pay attention to escaping and link-rewrite filters; they enforce manpage-friendly formatting (not source fidelity).

## `sources/virtualization-containers/buildah/docs/buildah-add.1.md`
- **Purpose:** Documents `buildah add` for adding files/URLs/directories into working containers.
- **Important symbols/config:** `--from`, `--checksum` (HTTP-only), `--exclude`, `--ignorefile`, `--link`, wildcard controls, ownership/mode/timestamp flags.
- **Dependencies:** Context ignore semantics from `containerignore(5)`; optional pulls/certs/TLS when `--from` points to image or HTTPS source.
- **Integration role:** Lower-level equivalent of `ADD` behavior in scripted workflows outside full `buildah build`.
- **Risks:** Archive auto-extraction and wildcard defaults can surprise; chrooted `--contextdir` breaks symlink escapes by design.
- **Study notes:** Contrast with `buildah copy`: `add` emphasizes URL/archive behaviors.

## `sources/virtualization-containers/buildah/docs/buildah-build.1.md`
- **Purpose:** Primary build command (`build`/`bud`) for Containerfile/Dockerfile-based image creation.
- **Important symbols/config:** Very broad option surface: platform/arch, caching (`--layers`, `--cache-from/to/ttl`), isolation/ns/runtime/resource flags, SBOM, secrets/ssh mounts, reproducibility (`--timestamp`, `--source-date-epoch`, `--rewrite-timestamp`), output/export modes.
- **Dependencies:** `containers.conf`, `registries.conf`, `policy.json`, auth files, runtime (`runc`/`crun`), optional emulation (`qemu-user-static`) for non-native builds.
- **Integration role:** Central orchestration point tying pull/run/copy/config/commit semantics into one build graph.
- **Risks:** Conflicting flags (`--platform` vs `--arch/--os/--variant`, `--timestamp` vs `--source-date-epoch`), many compatibility no-ops, and security-sensitive flags (`--network=host`, TLS disable).
- **Study notes:** Read by option families (cache, provenance/SBOM, isolation, reproducibility) rather than linearly.

## `sources/virtualization-containers/buildah/docs/buildah-commit.1.md`
- **Purpose:** Commits a working container into an image (optionally named/pushed via transport).
- **Important symbols/config:** `--change`, `--config`, format/compression/encryption flags, `--rm`, timestamp controls, SBOM flags, annotations/labels inheritance controls.
- **Dependencies:** Auth/certs/TLS for remote destinations; registries/policy configs; optional GPG signing.
- **Integration role:** Finalization step after `from/run/config/copy/add`, analogous to image snapshotting.
- **Risks:** History/metadata differences affect reproducibility; format conversion drops unsupported fields (e.g., Docker vs OCI annotation behavior).
- **Study notes:** Compare with `build`: commit acts on mutable container state; build operates from declarative file instructions.

## `sources/virtualization-containers/buildah/docs/buildah-config.1.md`
- **Purpose:** Mutates image config metadata on a working container prior to commit.
- **Important symbols/config:** `--env/--label/--annotation` add/remove patterns (`key-`, `-`), entrypoint string-vs-array semantics, healthcheck suite, OS/arch/variant metadata, user/ports/volumes/workingdir.
- **Dependencies:** OCI vs Docker format differences (many fields discarded in OCIv1).
- **Integration role:** Declarative metadata shaping between filesystem changes (`run/copy/add`) and `commit`.
- **Risks:** Entrypoint string form changes runtime behavior (`sh -c` wrapping); silent metadata loss when target format lacks fields.
- **Study notes:** Learn removal idioms (`foo-`, `-`) and history interaction with `--add-history`.

## `sources/virtualization-containers/buildah/docs/buildah-containers.1.md`
- **Purpose:** Lists working containers and their base images.
- **Important symbols/config:** `--all`, `--filter` (`id/name/ancestor`), `--format`, `--json`, `--quiet`, truncation/header controls.
- **Dependencies:** Local container storage state.
- **Integration role:** Operational introspection for selecting containers in later commands (`run/config/commit/rm`).
- **Risks:** Without `--all`, non-Buildah containers hidden; truncated IDs can cause selection mistakes.
- **Study notes:** Prefer `--json` or full IDs for automation.

## `sources/virtualization-containers/buildah/docs/buildah-copy.1.md`
- **Purpose:** Copies files/URLs/directories into working containers.
- **Important symbols/config:** `--from`, `--exclude`, `--ignorefile`, `--parents`, wildcard controls, ownership/mode defaults, `--link`.
- **Dependencies:** `containerignore(5)` pattern rules; registry/TLS/auth when copying from images.
- **Integration role:** Deterministic file injection primitive, close to Dockerfile `COPY`.
- **Risks:** Wildcards default enabled; chroot behavior under `--contextdir`; permissions defaults differ when `--from` is/ isn’t used.
- **Study notes:** Distinguish from `add`: `copy` is more explicit/predictable for non-archive content.

## `sources/virtualization-containers/buildah/docs/buildah-from.1.md`
- **Purpose:** Creates new working containers from images or `scratch`.
- **Important symbols/config:** Transport matrix (`docker://`, `oci:`, archives, daemon, dir), resource/ns/security/network flags, pull/auth platform selectors.
- **Dependencies:** `registries.conf`, `policy.json`, auth file, runtime/isolation stack.
- **Integration role:** Entry point for manual build pipeline (`from` -> `run/config/copy` -> `commit`).
- **Risks:** Cross-platform pulls may not be runnable without emulation; permissive network/security options can weaken isolation.
- **Study notes:** Understand transport semantics and short-name resolution precedence.

## `sources/virtualization-containers/buildah/docs/buildah-images.1.md`
- **Purpose:** Lists images in local storage with metadata and filtering.
- **Important symbols/config:** `--all`, `--digests`, rich `--filter`, `--format`, `--history`, `--json`, `--quiet`.
- **Dependencies:** Local image store; optional read-only additional image stores from storage config.
- **Integration role:** Inventory and query surface for cleanup, tagging, push, or manifest assembly.
- **Risks:** Filter terms include subtle states (`dangling`, `intermediate`, `readonly`) that are easy to misinterpret.
- **Study notes:** Use `--format` for scriptable extracts and reproducible tooling.

## `sources/virtualization-containers/buildah/docs/buildah-info.1.md`
- **Purpose:** Shows host + storage diagnostics for troubleshooting.
- **Important symbols/config:** `--debug`, `--format` template support.
- **Dependencies:** Runtime host/kernel/storage backend state.
- **Integration role:** Environment baseline for bug reports and build/runtime compatibility checks.
- **Risks:** Output can expose system details; avoid sharing sensitive environment metadata publicly.
- **Study notes:** Capture `store` and `host` blocks when debugging rootless/storage issues.

## `sources/virtualization-containers/buildah/docs/buildah-inspect.1.md`
- **Purpose:** Low-level inspect for containers/images/manifests.
- **Important symbols/config:** `--type` discriminator, Go template output via `--format`.
- **Dependencies:** Buildah internal object schemas and template knowledge.
- **Integration role:** Canonical source for programmatic state extraction in scripts/CI.
- **Risks:** Name collisions across object types return container by default unless `--type` is set.
- **Study notes:** Prefer explicit `--type` in automation.

## `sources/virtualization-containers/buildah/docs/buildah-login.1.md`
- **Purpose:** Authenticates to registries and stores credentials.
- **Important symbols/config:** `--authfile`, `--compat-auth-file`, `--username/--password/--password-stdin`, `--get-login`, TLS/cert controls.
- **Dependencies:** `containers-auth.json` format; registry TLS/cert chain.
- **Integration role:** Prerequisite for private pull/push/manifest operations.
- **Risks:** CLI password flag leaks via shell history/process list; prefer stdin.
- **Study notes:** Understand default auth path and `REGISTRY_AUTH_FILE` override.

## `sources/virtualization-containers/buildah/docs/buildah-logout.1.md`
- **Purpose:** Removes cached registry credentials.
- **Important symbols/config:** `--all`, `--authfile`, `--compat-auth-file`.
- **Dependencies:** Same auth store model as login.
- **Integration role:** Credential hygiene and session cleanup.
- **Risks:** `--all` can break unrelated workflows by clearing all registry sessions.
- **Study notes:** Pair with explicit authfile use in CI to avoid global state coupling.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-add.1.md`
- **Purpose:** Adds image entries or artifact manifests into manifest lists/indexes.
- **Important symbols/config:** `--all`, platform override flags, artifact creation flags (`--artifact-*`), auth/TLS.
- **Dependencies:** OCI index/list model, registry access, local manifest object.
- **Integration role:** Composition step for multi-arch and artifact-attached releases.
- **Risks:** `--all` with other overrides discouraged; wrong arch/os annotations can misroute pulls.
- **Study notes:** Artifact mode interprets trailing args as files, not image refs.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-annotate.1.md`
- **Purpose:** Updates annotations/platform metadata for entries or whole index.
- **Important symbols/config:** `--annotation`, `--index`, `--subject`, arch/os/variant/features.
- **Dependencies:** Existing local manifest list/index.
- **Integration role:** Post-processing metadata correction without rebuilding images.
- **Risks:** Mis-scoping annotation (entry vs index) can produce confusing metadata.
- **Study notes:** `--index` is implied for `--subject`.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-create.1.md`
- **Purpose:** Creates (or amends/replaces) manifest lists/image indexes.
- **Important symbols/config:** `--all`, `--amend`, `--replace`, `--annotation`.
- **Dependencies:** Local storage naming and possible remote source images.
- **Integration role:** Root object creation for multi-image publication workflows.
- **Risks:** `--replace` and `--amend` are mutually exclusive; replacing can detach existing names.
- **Study notes:** `--amend` can convert a regular image into a manifest list.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-exists.1.md`
- **Purpose:** Existence probe for local manifest list.
- **Important symbols/config:** Exit codes: `0` exists, `1` missing, `125` other error.
- **Dependencies:** Local manifest storage.
- **Integration role:** Lightweight conditional in scripts/CI before create/amend flows.
- **Risks:** Scripts must distinguish `1` vs `125` correctly.
- **Study notes:** No payload output; logic is exit-status-driven.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-inspect.1.md`
- **Purpose:** Prints JSON of local/remote manifest list or index.
- **Important symbols/config:** `--authfile`, `--tls-verify`.
- **Dependencies:** Registry access if object reference requires pull/remote lookup.
- **Integration role:** Verification step for multi-arch composition.
- **Risks:** Auth/TLS misconfig gives misleading “not found”-like failures.
- **Study notes:** Use after `create/add/annotate` and before `push`.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-push.1.md`
- **Purpose:** Pushes manifest list/index (and optionally referenced images) to registry.
- **Important symbols/config:** `--all` (default true), compression knobs, `--add-compression`, signing, digestfile, `--rm`.
- **Dependencies:** Registry auth/certs/TLS, local manifest and possibly all platform images.
- **Integration role:** Publication step for multi-platform images.
- **Risks:** Compression variant behavior is subtle (`--compression` replace vs `--add-compression` augment); `--rm` removes local object on success.
- **Study notes:** Validate remote manifest after push because media-type conversion can occur.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-remove.1.md`
- **Purpose:** Removes a specific image/artifact entry from manifest list/index.
- **Important symbols/config:** Target by image name or digest.
- **Dependencies:** Existing local manifest list/index.
- **Integration role:** Incremental curation before push.
- **Risks:** Removing by wrong digest can silently change platform coverage.
- **Study notes:** Follow with `manifest inspect` to confirm final entries.

## `sources/virtualization-containers/buildah/docs/buildah-manifest-rm.1.md`
- **Purpose:** Deletes local manifest list/index objects.
- **Important symbols/config:** Variadic target list; doc also references storage config context.
- **Dependencies:** Local containers/storage.
- **Integration role:** Cleanup for manifest lifecycle.
- **Risks:** Easy to confuse with `manifest remove` (entry removal) or `rmi` (image removal).
- **Study notes:** Use when deleting the index object itself.

## `sources/virtualization-containers/buildah/docs/buildah-manifest.1.md`
- **Purpose:** Top-level command index for manifest subcommands.
- **Important symbols/config:** Subcommand map (`create/add/annotate/inspect/push/remove/rm/exists`) and usage patterns.
- **Dependencies:** Underlying subcommand docs.
- **Integration role:** Workflow hub for multi-arch/image-index operations.
- **Risks:** Description includes “delete working container or image” wording that can confuse scope.
- **Study notes:** The examples clarify correct order (`add` arg order, `push --all`, use `manifest rm` for list deletion).

## `sources/virtualization-containers/buildah/docs/buildah-mkcw.1.md`
- **Purpose:** Converts regular images to confidential workload images for TEE/krun.
- **Important symbols/config:** Attestation/passphrase/workload-id, TEE type (`SEV`/`SNP`), slop/memory/cpu/firmware/base image controls.
- **Dependencies:** krun/libkrun ecosystem, optional key broker service.
- **Integration role:** Specialized supply-chain hardening path for confidential compute deployments.
- **Risks:** Wrong attestation/passphrase handling can make workload undecryptable; security properties depend on external TEE infrastructure.
- **Study notes:** Prefer attestation-url flow over static passphrase per doc guidance.

## `sources/virtualization-containers/buildah/docs/buildah-mount.1.md`
- **Purpose:** Mounts container rootfs on host and reports mountpoint.
- **Important symbols/config:** No-arg listing behavior; `--json`.
- **Dependencies:** Storage driver behavior; rootless requires `buildah unshare` for practical access.
- **Integration role:** Manual inspection/debug/edit path between build steps.
- **Risks:** Mount namespace mismatch in rootless mode; forgetting unmount can leak resources.
- **Study notes:** Pair with `umount` and `unshare` in scripted maintenance flows.

## `sources/virtualization-containers/buildah/docs/buildah-prune.1.md`
- **Purpose:** Cleans intermediate images plus build/mount cache.
- **Important symbols/config:** `--all`, `--force`.
- **Dependencies:** Local storage graph and container references.
- **Integration role:** Space reclamation and stale-cache cleanup.
- **Risks:** Aggressive pruning can remove data needed for fast incremental builds.
- **Study notes:** Title header says `buildah-rmi` though file is prune; note potential doc inconsistency.

## `sources/virtualization-containers/buildah/docs/buildah-pull.1.md`
- **Purpose:** Pulls images from registries/transports into local storage.
- **Important symbols/config:** Pull policy (`always/missing/never/newer`), platform selectors, auth/certs/TLS, retries, all-tags.
- **Dependencies:** `registries.conf`, `policy.json`, auth file, transport support.
- **Integration role:** Image acquisition primitive for `from`, `build`, and manifest workflows.
- **Risks:** Short-name resolution may pull unexpected registry; policy mode choices affect reproducibility/freshness tradeoff.
- **Study notes:** Prefer explicit transport and digest pinning in production scripts.

## `sources/virtualization-containers/buildah/docs/buildah-push.1.md`
- **Purpose:** Pushes local images/manifests to registries or other transports.
- **Important symbols/config:** destination transport semantics, compression/encryption/signing, digestfile, retries, `--all`, `--rm`.
- **Dependencies:** Registry auth/certs/TLS; local source image/manifest.
- **Integration role:** Distribution/publish endpoint for produced artifacts.
- **Risks:** Compression/encryption option interactions can alter compatibility; `--rm` on manifests deletes local index after success.
- **Study notes:** Distinguish image push vs `manifest push` behavior for multi-arch.

## `sources/virtualization-containers/buildah/docs/buildah-rename.1.md`
- **Purpose:** Renames local working containers.
- **Important symbols/config:** Simple `container -> new-name` syntax.
- **Dependencies:** Local container store naming.
- **Integration role:** Operational housekeeping for long-lived build containers.
- **Risks:** Scripts relying on old names break after rename.
- **Study notes:** Supports both name and ID input.

## `sources/virtualization-containers/buildah/docs/buildah-rm.1.md`
- **Purpose:** Removes working containers (and unmounts if needed).
- **Important symbols/config:** `--all` for Buildah-marked containers only.
- **Dependencies:** Container state/mount status in local store.
- **Integration role:** Cleanup step for build container lifecycle.
- **Risks:** `--all` disallows explicit IDs and can wipe active work containers.
- **Study notes:** Use after commit or failed build recovery.

## `sources/virtualization-containers/buildah/docs/buildah-rmi.1.md`
- **Purpose:** Removes local images.
- **Important symbols/config:** `--all`, `--force`, `--prune`; notes about short-name expansion and manifest-list caveat.
- **Dependencies:** Local image graph and container references; registries config for short-name expansion.
- **Integration role:** Image lifecycle cleanup.
- **Risks:** Removing by short name may match unintended image; command does not remove manifest list objects themselves.
- **Study notes:** For manifest objects, use `buildah manifest rm`.

## `sources/virtualization-containers/buildah/docs/buildah-run.1.md`
- **Purpose:** Executes commands in working containers with configurable isolation/runtime settings.
- **Important symbols/config:** namespace/network/runtime controls, mounts (`bind/cache/secret/tmpfs`), temp env/user/workingdir overrides, TTY handling, valid exit code list.
- **Dependencies:** OCI runtime (`runc`/`crun`), namespace/cgroup support, host paths for mounts, optional SELinux labels.
- **Integration role:** Imperative mutation/execution stage in manual build workflows and under `build` internals.
- **Risks:** Security-sensitive modes (`host` networking, capabilities), mount semantics are complex (discarded writes for some mount types), rootless device access pitfalls.
- **Study notes:** `--` delimiter is important to avoid option parsing ambiguity.

## `sources/virtualization-containers/buildah/docs/buildah-source-add.1.md`
- **Purpose:** Experimental subcommand to add source artifacts to source images.
- **Important symbols/config:** Adds artifacts as gzip-compressed tar (auto-tar/compress as needed); `--annotation key=value`.
- **Dependencies:** `buildah source` experimental feature set and source-image format.
- **Integration role:** Part of provenance/source-distribution pipeline.
- **Risks:** Experimental status implies potential CLI/format changes.
- **Study notes:** Text has minor typo (“Add add”), but intent is clear.

## `sources/virtualization-containers/buildah/docs/buildah-source-create.1.md`
- **Purpose:** Experimental creation/initialization of source-image OCI artifacts.
- **Important symbols/config:** `--author`, `--time-stamp`.
- **Dependencies:** Source-image custom config media type.
- **Integration role:** Bootstrap step before adding artifacts and pushing source images.
- **Risks:** Experimental API stability concerns.
- **Study notes:** Time-stamp default is enabled, relevant for reproducibility discussions.

## `sources/virtualization-containers/buildah/docs/buildah-source-pull.1.md`
- **Purpose:** Experimental pull of source images from registry to local path.
- **Important symbols/config:** `--creds`, `--quiet`, `--tls-verify`.
- **Dependencies:** Registry availability and source-image OCI compliance.
- **Integration role:** Retrieval side of source-artifact workflow.
- **Risks:** Fails if artifact does not match expected source-image format.
- **Study notes:** Treat as stricter-than-normal pull due to compliance check.

## `sources/virtualization-containers/buildah/docs/buildah-source-push.1.md`
- **Purpose:** Experimental push of local source image path to registry.
- **Important symbols/config:** `--creds`, `--digestfile`, `--quiet`, `--tls-verify`.
- **Dependencies:** Registry auth/TLS and source-image layout validity.
- **Integration role:** Publication endpoint for source-artifact bundles.
- **Risks:** Experimental behavior; registry interoperability may vary.
- **Study notes:** Use digestfile for immutable traceability.

## `sources/virtualization-containers/buildah/docs/buildah-source.1.md`
- **Purpose:** Command group for managing source images/artifacts.
- **Important symbols/config:** Subcommands `add/create/pull/push`; explicitly marked experimental.
- **Dependencies:** OCI artifact concepts and subcommand implementations.
- **Integration role:** Provenance-oriented companion to binary image workflows.
- **Risks:** Future breaking changes likely due to experimental status.
- **Study notes:** Useful for “source available” distribution compliance patterns.

## `sources/virtualization-containers/buildah/docs/buildah-tag.1.md`
- **Purpose:** Adds additional local names/tags to images.
- **Important symbols/config:** `buildah tag name new-name...`.
- **Dependencies:** Local image store naming.
- **Integration role:** Promotion/versioning step before push or manifest assembly.
- **Risks:** Multiple tags can hide what digest is actually deployed if governance is weak.
- **Study notes:** Supports tagging one image with multiple new names in one command.

## `sources/virtualization-containers/buildah/docs/buildah-umount.1.md`
- **Purpose:** Unmounts root filesystems of working containers.
- **Important symbols/config:** `--all` for all mounted containers.
- **Dependencies:** Prior `buildah mount` state.
- **Integration role:** Resource cleanup and lock release.
- **Risks:** Unmounting while external processes still use mountpoints can fail/disrupt workflows.
- **Study notes:** SEE ALSO line self-references `buildah-umount(1)` (doc quirk).

## `sources/virtualization-containers/buildah/docs/buildah-unshare.1.md`
- **Purpose:** Runs shell/command in a user namespace mapped to root inside namespace.
- **Important symbols/config:** `--mount` helper to mount container and export mountpoint via env var.
- **Dependencies:** `/etc/subuid`, `/etc/subgid`, `newuidmap/newgidmap`, user namespace support.
- **Integration role:** Key enabler for rootless mount/edit workflows and troubleshooting storage permissions.
- **Risks:** Namespace context confusion can lead to accidental filesystem operations in unexpected paths.
- **Study notes:** Essential companion for rootless `buildah mount`.

## `sources/virtualization-containers/buildah/docs/buildah-version.1.md`
- **Purpose:** Displays Buildah version/build/runtime metadata.
- **Important symbols/config:** `--json`, `--help`.
- **Dependencies:** Binary build metadata availability.
- **Integration role:** Baseline diagnostics for compatibility reports and reproducibility.
- **Risks:** None major; mainly informational.
- **Study notes:** Capture version + git commit when correlating behavior with docs/source.

