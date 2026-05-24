# Research: sources/virtualization-containers/podman/docs/source/markdown/podman-container-runlabel.1.md.in

Source group: `group-034621-7959b26a8368`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/docs/source/markdown/.gitignore`
- **Purpose:** Excludes generated manpage markdown outputs from source control in this docs subtree.
- **Important symbols/config:** Flat list of generated `*.1.md`, `*.5.md`, `*.7.md` targets; includes artifact, container, pod, network, quadlet docs.
- **Dependencies/integration:** Tied to doc generation pipeline that renders `.md.in` templates into `.md`.
- **Risks/study notes:** Contains duplicate entries (`podman-init.1.md`, `podman-pod-inspect.1.md`), signaling possible maintenance drift.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-add.1.md.in`
- **Purpose:** Documents `podman artifact add` for creating/updating OCI artifacts from local files.
- **Important symbols/config:** `--append`, `--replace`, `--type`, `--file-type`, per-layer annotation (`org.opencontainers.image.title`), auto-created `org.opencontainers.image.created` timestamp.
- **Dependencies/integration:** Uses shared option macro `@@option annotation.manifest`; integrates with artifact mount/use flow and `podman-artifact(1)`.
- **Risks/study notes:** Option conflicts (`--append` vs `--type`/`--replace`) are key behavioral constraints; spelling typo (“unigue”) indicates doc QA gap.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-extract.1.md`
- **Purpose:** Documents extracting OCI artifact blobs to file/dir targets.
- **Important symbols/config:** Blob selectors `--digest` and `--title` (mutually exclusive), filename resolution via `org.opencontainers.image.title`.
- **Dependencies/integration:** Works with artifacts created/pulled in local store; complements `artifact add/pull/inspect`.
- **Risks/study notes:** Multi-layer artifacts require selector when target is a file/nonexistent path; overwrite behavior is explicit and potentially destructive.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-inspect.1.md`
- **Purpose:** Documents JSON inspection of local OCI artifacts.
- **Important symbols/config:** `--format` with Go templates; placeholders `.Artifact`, `.Digest`, `.Manifest`, `.Name`, `.TotalSizeBytes`.
- **Dependencies/integration:** Central introspection command for artifact metadata and annotations.
- **Risks/study notes:** Consumers should treat output shape as contract-sensitive for automation.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-ls.1.md.in`
- **Purpose:** Documents listing artifacts in local store.
- **Important symbols/config:** `--format`, `--no-trunc`, `--noheading`; fields for created time, digest, repo/tag, size.
- **Dependencies/integration:** Uses shared option macros (`@@option no-trunc`, `@@option noheading`); output parallels `podman images` style.
- **Risks/study notes:** Human-readable vs exact size fields (`.Size` vs `.VirtualSize`) matters for scripts.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-pull.1.md.in`
- **Purpose:** Documents pulling artifacts from registries to local artifact store.
- **Important symbols/config:** Registry auth/TLS/retry options via macros; `--quiet`; source semantics.
- **Dependencies/integration:** Relies on registry/auth stack (`authfile`, `cert-dir`, creds, TLS); linked to `podman-login`.
- **Risks/study notes:** Empty `## FILES` section suggests incomplete doc template population.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-push.1.md.in`
- **Purpose:** Documents pushing local artifacts to registries.
- **Important symbols/config:** Auth/TLS/retry/digestfile/signing options (`--sign-by`, sigstore variants, sq fingerprint/passphrase).
- **Dependencies/integration:** Uses same registry transport and signing subsystems as image push.
- **Risks/study notes:** Remote-client limitations on signing options are operationally important.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact-rm.1.md`
- **Purpose:** Documents artifact deletion from local store.
- **Important symbols/config:** `--all` vs named/digest args conflict; `--ignore` to suppress missing-item errors.
- **Dependencies/integration:** Fits cleanup lifecycle with `ls/inspect`.
- **Risks/study notes:** Digest-prefix deletion can cause accidental removals if operators assume uniqueness too broadly.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-artifact.1.md`
- **Purpose:** Top-level command index for artifact subcommands.
- **Important symbols/config:** Subcommand table (`add`, `extract`, `inspect`, `ls`, `pull`, `push`, `rm`).
- **Dependencies/integration:** Navigation hub within docs/man ecosystem.
- **Risks/study notes:** Descriptions are concise; behavior details are delegated entirely to per-command pages.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-attach.1.md.in`
- **Purpose:** Documents attaching terminal/IO to running containers.
- **Important symbols/config:** `--detach-keys`, `--no-stdin`, `--sig-proxy`, `--latest`.
- **Dependencies/integration:** References `containers.conf` for default detach keys; complements `exec` and `run`.
- **Risks/study notes:** Remote-client restriction on `--latest`; signal proxy defaults can affect process control semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-auto-update.1.md.in`
- **Purpose:** Documents image-based auto-update workflow for systemd-managed containers/pods.
- **Important symbols/config:** Label/quadlet policy `io.containers.autoupdate` (`registry|local`), `--dry-run`, `--rollback`, `--format`, auth/TLS.
- **Dependencies/integration:** Strong coupling to systemd units/timers and `podman-systemd.unit(5)`; supports Kubernetes annotations.
- **Risks/study notes:** Fully-qualified image requirement for `registry` policy; readiness signaling (`sdnotify`) affects rollback reliability.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-build.1.md.in`
- **Purpose:** Comprehensive reference for `podman build`.
- **Important symbols/config:** Massive option surface (platforms, contexts, cache, security, networking, output export, SBOM, confidential workload `--cw`, multi-arch manifests).
- **Dependencies/integration:** Built on Buildah internals; hooks into registries.conf, containerignore, runtime (`crun/runc`), signing/scanning tools.
- **Risks/study notes:** High complexity and many option interactions/conflicts; remote-client feature gaps and emulation constraints are frequent failure points.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-build.unit.5.md.in`
- **Purpose:** Quadlet `.build` unit specification for systemd-triggered image builds.
- **Important symbols/config:** `[Build]` key-to-CLI mapping table; required `ImageTag` plus context (`File` or `SetWorkingDirectory`).
- **Dependencies/integration:** Parsed by `podman-system-generator`; output consumed by `.container`/`.volume` units via `.build` image reference.
- **Risks/study notes:** Context resolution (`file|unit|URL`) and `WorkingDirectory` override rules are subtle and easy to misconfigure.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-commit.1.md`
- **Purpose:** Documents creating images from container filesystem state.
- **Important symbols/config:** `--change` instructions, `--config` merge, `--format` (`oci|docker`), `--include-volumes`, `--pause`, `--squash`.
- **Dependencies/integration:** Bridges runtime container state to image lifecycle.
- **Risks/study notes:** OCI format does not support commit message; non-paused commits may capture inconsistent state.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-completion.1.md`
- **Purpose:** Documents generation/install of shell completion scripts.
- **Important symbols/config:** Target shells `bash|zsh|fish|powershell`; `--file`, `--no-desc`.
- **Dependencies/integration:** Integrates with shell-specific completion load paths and profile mechanisms.
- **Risks/study notes:** Mostly operational doc; correctness depends on shell environment setup.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-compose.1.md.in`
- **Purpose:** Documents `podman compose` wrapper behavior.
- **Important symbols/config:** Provider resolution order (`docker-compose` preferred), `compose_providers`, `PODMAN_COMPOSE_PROVIDER`, warning controls.
- **Dependencies/integration:** Delegates functionality to external compose provider while configuring Podman socket environment.
- **Risks/study notes:** Behavior variability across provider implementations; this command is intentionally thin, not a full native compose engine.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-checkpoint.1.md`
- **Purpose:** Documents checkpointing running containers for migration/restore.
- **Important symbols/config:** `--export`, `--create-image`, compression choices, pre-dump (`--pre-checkpoint`/`--with-previous`), TCP/file-lock flags, stats output.
- **Dependencies/integration:** Tight dependency on CRIU, runtime support, kernel soft-dirty support; paired with `container restore`.
- **Risks/study notes:** Environment compatibility (runtime/kernel/systemd-in-container) is a primary failure source.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-cleanup.1.md`
- **Purpose:** Documents cleanup of exited container mounts/network artifacts.
- **Important symbols/config:** `--all`, `--latest`, `--exec`, `--rm`, `--rmi`.
- **Dependencies/integration:** Coordinates with `conmon` lifecycle behavior.
- **Risks/study notes:** `--exec` scope/flag conflicts are non-obvious; image removal (`--rmi`) can have broader side effects.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-clone.1.md.in`
- **Purpose:** Documents cloning container configuration into new/replacement containers.
- **Important symbols/config:** Resource override options (`cpu/mem/io`), `--destroy`/`--force`, `--pod`, `--run`, `--name`.
- **Dependencies/integration:** Reuses create/run configuration model and optional image replacement.
- **Risks/study notes:** Replacement mode can delete source container; cgroups/rootless limitations apply for CPU controls.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-diff.1.md.in`
- **Purpose:** Filesystem diff for container vs parent/second container.
- **Important symbols/config:** Symbol legend `A/D/C`; `--format json`; `--latest`.
- **Dependencies/integration:** Container-scoped counterpart of generic `podman diff`.
- **Risks/study notes:** Output semantics are change markers only (not full patch); automation should prefer JSON mode.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-exists.1.md`
- **Purpose:** Existence probe for containers via exit status.
- **Important symbols/config:** `0` exists, `1` missing, `125` storage/access error; optional `--external`.
- **Dependencies/integration:** Useful as scripting guard in automation pipelines.
- **Risks/study notes:** `--external` may surprise users expecting only Podman-native containers.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-inspect.1.md.in`
- **Purpose:** Detailed introspection of container config/runtime state.
- **Important symbols/config:** Extensive template placeholders; `--size` unlocks size fields; `--latest`.
- **Dependencies/integration:** Core data source for tooling, debugging, and templated extraction.
- **Risks/study notes:** Large schema surface can change over versions; scripts should avoid brittle deep-field assumptions.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-prune.1.md`
- **Purpose:** Bulk removal of stopped containers.
- **Important symbols/config:** `--filter` (`label`, `until`), `--force`; note on `label!` AND semantics vs Docker OR.
- **Dependencies/integration:** Cleanup command commonly used in CI/maintenance.
- **Risks/study notes:** Filter semantic differences from Docker are migration risk.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-restore.1.md`
- **Purpose:** Restores containers from checkpoint archives/images.
- **Important symbols/config:** `--import`, `--import-previous`, `--name`, `--pod`, TCP/file-lock/static-IP-MAC controls, stats.
- **Dependencies/integration:** Paired with checkpoint/export; CRIU and runtime compatibility required.
- **Risks/study notes:** Option matrix has many conditional constraints; runtime mismatch checks can block restore.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container-runlabel.1.md.in`
- **Purpose:** Executes host-side command encoded in image labels.
- **Important symbols/config:** Variable substitution (`IMAGE`, `NAME`, `PWD`), `--display`, `--replace`, auth/TLS pull options.
- **Dependencies/integration:** Bridges image metadata to engine execution policies.
- **Risks/study notes:** Explicitly trust-sensitive; running labels from untrusted images is command-injection risk by design.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container.1.md`
- **Purpose:** Top-level index for `podman container` command family.
- **Important symbols/config:** Comprehensive subcommand table and aliases.
- **Dependencies/integration:** Navigation anchor linking lifecycle, debug, and maintenance commands.
- **Risks/study notes:** Behavior and flags live in subpages; table must stay synchronized with CLI.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-container.unit.5.md.in`
- **Purpose:** Quadlet `.container` unit spec for systemd-managed containers.
- **Important symbols/config:** Large `[Container]` key mapping table; special handling for `Image=.image/.build`, `Notify`, `Pod`, reload behavior, naming, templates/drop-ins.
- **Dependencies/integration:** Parsed by generator into `.service`; deeply integrated with systemd semantics and pod/image/build Quadlet units.
- **Risks/study notes:** Many implied defaults and mutual exclusions; misconfigured dependencies/notify/service type can break boot behavior.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-cp.1.md`
- **Purpose:** Copy files/dirs between host and containers (and container↔container).
- **Important symbols/config:** Path resolution rules, `:` delimiter caveats, `-` tar streaming, `--archive`, `--overwrite`.
- **Dependencies/integration:** Mentions stronger alternative workflows via `podman mount` + host tools.
- **Risks/study notes:** Complex path semantics and symlink/permission edge cases (especially rootless) are common pitfalls.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-create.1.md.in`
- **Purpose:** Canonical container creation reference (without start).
- **Important symbols/config:** Broad option set across namespace, security, storage, network, healthcheck, env precedence, transport formats.
- **Dependencies/integration:** Foundational for container lifecycle; defaults from `containers.conf`; references registries, rootless tooling, conmon.
- **Risks/study notes:** Very high configuration complexity; remote-client transport limitations and flag conflicts are critical for reliability.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-diff.1.md.in`
- **Purpose:** Generic diff for container or image filesystems.
- **Important symbols/config:** `A/D/C` markers, optional second operand baseline, JSON format.
- **Dependencies/integration:** Umbrella counterpart to `container diff` and `image diff`.
- **Risks/study notes:** Context-sensitive operand type can confuse users; scripts should validate entity type.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-events.1.md`
- **Purpose:** Event stream/history interface for Podman operations.
- **Important symbols/config:** Filters (`type`, `event`, object IDs, labels), `--since/--until`, `--format`, stream control, journald identifier mapping.
- **Dependencies/integration:** Depends on `events_logger` backend (`journald|file|none`) in `containers.conf`.
- **Risks/study notes:** Disabling events (`none`) silently removes observability; create-inspect verbose payload setting can affect log volume/privacy.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-exec.1.md.in`
- **Purpose:** Execute commands in running containers.
- **Important symbols/config:** `--detach`, `--cidfile`, TTY/user/env/workdir options, exit-code contract (`125/126/127`).
- **Dependencies/integration:** Operational companion to `run` and `attach`.
- **Risks/study notes:** Exit-code conventions are essential for automation correctness.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-export.1.md`
- **Purpose:** Export container filesystem as tar archive.
- **Important symbols/config:** Writes to stdout by default; `--output`; note about `:` not allowed in filename.
- **Dependencies/integration:** Output can be consumed by `podman import`; distinct from image-layer-preserving `podman save`.
- **Risks/study notes:** Users may confuse export/import with save/load semantics (history/layers lost).

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm-build.1.md.in`
- **Purpose:** Distributed multi-arch build across farm nodes with manifest assembly.
- **Important symbols/config:** `--farm`, `--local`, `--platforms`, `--cleanup`, plus large reused build option surface.
- **Dependencies/integration:** Depends on system connections/farm configuration and registry push path.
- **Risks/study notes:** Requires full registry tag and cross-node environment consistency; failure modes span network/auth/node heterogeneity.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm-create.1.md`
- **Purpose:** Create farm definitions from known system connections.
- **Important symbols/config:** Farm name and optional connection list.
- **Dependencies/integration:** Uses connections created by `podman system connection add`.
- **Risks/study notes:** Empty farm creation is valid but unusable until updated.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm-list.1.md`
- **Purpose:** List farms and their properties.
- **Important symbols/config:** `--format`; fields `.Connections`, `.Default`, `.Name`, `.ReadWrite`.
- **Dependencies/integration:** Inspection endpoint for farm config state.
- **Risks/study notes:** `ReadWrite=false` indicates config-backed farm that cannot be modified via farm commands.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm-remove.1.md`
- **Purpose:** Remove one/all farms.
- **Important symbols/config:** `--all`.
- **Dependencies/integration:** Mutates connection/farm config store.
- **Risks/study notes:** Minimal safeguards documented; destructive scope should be handled carefully in scripts.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm-update.1.md`
- **Purpose:** Modify farm membership/default status.
- **Important symbols/config:** `--add`, `--remove`, `--default`.
- **Dependencies/integration:** Operational maintenance command for distributed build topology.
- **Risks/study notes:** Comma-separated connection inputs imply parsing sensitivity.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-farm.1.md`
- **Purpose:** Top-level command index and model for farm management.
- **Important symbols/config:** Version floor note (`>= v4.9.0`), storage in `podman-connections.json` vs `containers.conf`, `PODMAN_CONNECTIONS_CONF`.
- **Dependencies/integration:** Governs how `farm build` selects/manage nodes.
- **Risks/study notes:** Manual edits to connection JSON discouraged; mixed read-only/read-write farms can confuse operators.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-generate-spec.1.md`
- **Purpose:** Generate SpecGen JSON from existing pods/containers.
- **Important symbols/config:** `--compact`, `--filename`, `--name`.
- **Dependencies/integration:** Bridges CLI-managed entities to API-driven create workflows.
- **Risks/study notes:** Generated JSON is snapshot-based; portability depends on environment-specific fields.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-generate-systemd.1.md`
- **Purpose:** Deprecated systemd-unit generator for containers/pods.
- **Important symbols/config:** Deprecation toward Quadlet; options for dependency wiring, restart policy, `--new`, template/files/json output.
- **Dependencies/integration:** Generates executable systemd units with pod/container lifecycle commands.
- **Risks/study notes:** Still maintained for urgent fixes only; generated units may require manual hardening, especially with `--new`.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-generate.1.md`
- **Purpose:** Top-level index for structured output generators.
- **Important symbols/config:** Subcommands `kube`, `spec`, `systemd`.
- **Dependencies/integration:** Navigation wrapper for export-to-orchestration/config workflows.
- **Risks/study notes:** Includes deprecated branch (`systemd`) in command family.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-healthcheck-run.1.md`
- **Purpose:** On-demand execution of container healthcheck.
- **Important symbols/config:** Exit codes `0/1/125`; `--ignore-result`.
- **Dependencies/integration:** Works with healthchecks defined in image or create/run flags.
- **Risks/study notes:** `--ignore-result` can mask unhealthy states if misused in automation.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-healthcheck.1.md`
- **Purpose:** Conceptual/command overview for healthcheck management.
- **Important symbols/config:** Distinguishes startup healthcheck vs regular healthcheck; enumerates creation/update/debug flags and inspect fields.
- **Dependencies/integration:** Linked to `run/create/update/inspect` and `healthcheck run`.
- **Risks/study notes:** Startup healthcheck constraints (must be manually set, requires regular check) are easy to miss.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-history.1.md`
- **Purpose:** Shows image layer history metadata.
- **Important symbols/config:** `--format`, `--human`, `--no-trunc`, `--quiet`; placeholders for layer metadata.
- **Dependencies/integration:** Inspection utility for provenance/debug.
- **Risks/study notes:** Human-readable output unsuitable for strict parsing; prefer JSON/template for automation.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-diff.1.md`
- **Purpose:** Filesystem diff for images.
- **Important symbols/config:** `A/D/C` markers; optional second image baseline; JSON format.
- **Dependencies/integration:** Image-scoped counterpart to `podman diff`.
- **Risks/study notes:** Change classification is coarse; does not capture semantic content differences.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-exists.1.md`
- **Purpose:** Existence probe for images in local store.
- **Important symbols/config:** Exit status contract `0/1/125`.
- **Dependencies/integration:** Lightweight precondition check for scripts.
- **Risks/study notes:** Must handle `125` as infrastructure error, not “missing.”

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-inspect.1.md`
- **Purpose:** Detailed image metadata inspection.
- **Important symbols/config:** Go-template placeholders for config, digest, rootfs, graph driver, healthcheck, tags/digests.
- **Dependencies/integration:** Core introspection primitive for image pipelines.
- **Risks/study notes:** Template field naming/casing must match output schema exactly.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-mount.1.md`
- **Purpose:** Mount image rootfs on host and list mounts.
- **Important symbols/config:** `--all`, `--format json`; rootless constraints and `podman unshare` note.
- **Dependencies/integration:** Uses storage driver mount mechanics; complements `image unmount`.
- **Risks/study notes:** Rootless behavior differs by storage driver; automation should detect mount support first.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-prune.1.md`
- **Purpose:** Remove dangling/unused images and optional build cache.
- **Important symbols/config:** `--all`, `--build-cache`, `--external`, `--filter` (`label`, `until`), `--force`.
- **Dependencies/integration:** Housekeeping command across image/build subsystems.
- **Risks/study notes:** Filter text contains container-oriented wording, potential doc ambiguity; destructive operation needs cautious filtering.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-scp.1.md`
- **Purpose:** Copy images between local/remote hosts via save-transfer-load workflow.
- **Important symbols/config:** `HOST::IMAGE` addressing, `--format` (`oci-archive|docker-archive`), `--quiet`.
- **Dependencies/integration:** Depends on remote connections/SSH and `save/load`; not direct blob-preserving copy.
- **Risks/study notes:** Digest identity may change due to archive transformation; registry push/pull is often preferable for integrity semantics.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-sign.1.md.in`
- **Purpose:** Create local signatures for pulled images.
- **Important symbols/config:** `--all` for multi-arch manifests, `--directory`, `--sign-by`, auth/cert options; registries.d mapping for sigstore paths.
- **Dependencies/integration:** Coupled to signature policy/config (`registries.d`) and key management.
- **Risks/study notes:** Signature location resolution is configuration-driven and easy to misread without checking registries.d.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-tree.1.md`
- **Purpose:** Visualize layer hierarchy and dependent images.
- **Important symbols/config:** `--whatrequires` to invert/dependency view.
- **Dependencies/integration:** Inspection aid for layered image analysis and ancestry debugging.
- **Risks/study notes:** Tree readability is human-oriented; not ideal as machine contract.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-trust.1.md.in`
- **Purpose:** Manage image trust policy scopes and signature requirements.
- **Important symbols/config:** `set/show`, `--signature-policy`, trust types (`accept`, `reject`, `signedBy`, `sigstoreSigned`), `--pubkeysfile`, `--raw/--json`.
- **Dependencies/integration:** Writes/reads `policy.json`; interacts with pull-time verification behavior.
- **Risks/study notes:** Scope specificity order is critical; mis-scoping can unintentionally widen trust.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image-unmount.1.md`
- **Purpose:** Unmount image rootfs mounts.
- **Important symbols/config:** Mount reference-count model; `--all`, `--force`.
- **Dependencies/integration:** Complements `podman image mount` and shared storage mount state.
- **Risks/study notes:** Forced unmount can break other processes still using mounts.

### `sources/virtualization-containers/podman/docs/source/markdown/podman-image.1.md`
- **Purpose:** Top-level index for image management subcommands.
- **Important symbols/config:** Table of build/diff/inspect/prune/pull/push/save/sign/trust/mount/etc.
- **Dependencies/integration:** Central navigation layer for image lifecycle docs.
- **Risks/study notes:** Accuracy depends on synchronized command table vs CLI evolution.

