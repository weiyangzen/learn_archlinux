# Research: sources/virtualization-containers/podman/vendor/go.podman.io/buildah/developmentplan.md

Source group: `group-035558-1e07e590a170`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/commit.go`
- **Purpose:** Finalizes a `Builder` into an image (`Commit`/`CommitResults`), including policy checks, optional SBOM injection, blob-cache use, retries, tagging, manifest-list insertion, and commit metadata generation.
- **Important symbols/config:**
  - `CommitOptions`: central behavior surface (timestamps, squashing, history omission, encryption, annotations, extra content, retries, tags, signing, compat flags).
  - `checkRegistrySourcesAllows()`: enforces OpenShift-style `BUILD_REGISTRY_SOURCES` allow/block/insecure policy.
  - `BuilderIdentityAnnotation`, `LinkedLayer`, `CommitResults`.
- **Dependencies:** `containers/image` (`copy`, `signature`, `manifest`, transports), `libimage`, `blobcache`, local `metadata`, SBOM scanner hook (`b.sbomScan`), storage transport.
- **Integration role:** Orchestrates `makeContainerImageRef()` (from `image.go`) + `retryCopyImage()` (from `common.go`) to perform the actual image copy/commit pipeline.
- **Risks/study notes:** Large option matrix with interacting flags (`OmitTimestamp` vs `HistoryTimestamp`; squash/confidential with linked layers). Policy/env-based registry gating can fail builds unexpectedly. Local-tag add only supported for storage transport.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/common.go`
- **Purpose:** Shared helpers for copy/system context and retry behavior.
- **Important symbols/config:**
  - `getCopyOptions()`: constructs `copy.Options` (signing, encrypt/decrypt, timestamps, contexts).
  - `getSystemContext()`: merges defaults, signature-policy override, rootless `registries.conf` override.
  - `retryCopyImageWithOptions()`: retries `cp.Image()` with storage/docker-specific retryability rules.
- **Dependencies:** `containers/image/copy`, `containers/common/pkg/retry`, storage/docker transports, unshare/fileutils.
- **Integration role:** Used by commit/pull/push paths for consistent context and retry semantics.
- **Risks/study notes:** Retry policy differs by transport; storage path special-cases `ErrLayerUnknown` race.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/config.go`
- **Purpose:** Initializes and mutates builder image config (OCI + Docker views) and provides many metadata mutators.
- **Important symbols/config:**
  - `initConfig()`, `fixupConfig()`, `unmarshalConvertedConfig()`.
  - Annotation/env/labels/history/linked-layer mutation methods.
  - Format-sensitive warnings (`ONBUILD`, `SHELL`, `HEALTHCHECK`, etc. not persisted in OCI format).
- **Dependencies:** `image-spec`, Buildah `docker` structs, `manifest` conversion APIs, platform normalization utilities.
- **Integration role:** Feeds commit-time serialization in `image.go` by keeping OCI and Docker config states aligned.
- **Risks/study notes:** Dual-format state must stay synchronized; format-dependent fields can silently drop on OCI output (warnings only).

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/convertcw.go`
- **Purpose:** Converts a normal image into confidential-workload form by generating encrypted disk-image content and committing it.
- **Important symbols/config:** `CWConvertImageOptions`, `CWConvertImage()`.
- **Dependencies:** `internal/mkcw` archive generator, builder lifecycle (`NewBuilder`, `Mount`, `Commit`), storage size/mount APIs.
- **Integration role:** High-level workflow wrapper over standard builder/commit path plus `mkcw` payload generation.
- **Risks/study notes:** Multiple mounts/deletes rely on deferred cleanup; clears most runtime config intentionally before commit to enforce static `/entrypoint`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/delete.go`
- **Purpose:** Deletes working container and clears builder identity fields.
- **Important symbols/config:** `(*Builder).Delete()`.
- **Dependencies:** storage `DeleteContainer`.
- **Integration role:** Builder lifecycle teardown; used heavily in deferred cleanups.
- **Risks/study notes:** Builder object should be treated invalid after call.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/developmentplan.md`
- **Purpose:** High-level project goals (Kubernetes integration without privileged SYS_ADMIN, userns integration, build feature parity, community issues).
- **Dependencies:** None (doc).
- **Integration role:** Directional context, not runtime behavior.
- **Risks/study notes:** Strategic doc may lag implementation reality.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/digester.go`
- **Purpose:** Digest utilities for single/tar-normalized/multi-part content hashing.
- **Important symbols/config:**
  - `simpleDigester`, `tarDigester`, `CompositeDigester`.
  - `newTarFilterer()` normalizes tar stream handling; `modifyTarHeaderForDigesting()` zeroes times for determinism.
- **Dependencies:** `archive/tar`, `opencontainers/go-digest`.
- **Integration role:** Reproducible digest calculation support for layered content composition.
- **Risks/study notes:** Concurrency and pipe lifecycle in `tarFilterer` can be subtle; incorrect close ordering would surface as read/write pipe errors.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/image.go`
- **Purpose:** Core commit-source implementation: constructs manifests/configs, computes layer blobs/digests, handles squash/confidential modes, exclusions, timestamps, extra content, and source blob serving.
- **Important symbols/config:**
  - `containerImageRef`, `containerImageSource`, `manifestBuilder` (+ OCI/Docker builders).
  - `makeContainerImageRef()`, `NewImageSource()`, `extractRootfs()`, `extractConfidentialWorkloadFS()`.
  - `makeFilteredLayerWriteCloser()` (timestamp clamping, exclusions, Windows tar adjustments).
- **Dependencies:** storage diff/mount APIs, tar/chrootarchive/copier, OCI/Docker manifest structs, internal override/config code, mkcw, tempdir.
- **Integration role:** This is the engine behind `CommitResults`: it presents the working container as a copyable `types.ImageReference`.
- **Risks/study notes:** Most complex file in this set; many conditional paths (squash, empty-layer, linked layers, Windows, reproducible timestamps). History↔diffID consistency checks prevent malformed images.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/import.go`
- **Purpose:** Reconstructs a `Builder` from an existing container/image.
- **Important symbols/config:** `importBuilderDataFromImage()`, `importBuilder()`, `importBuilderFromImage()`.
- **Dependencies:** storage transport/image parsing, manifest list instance selection, util image lookup.
- **Integration role:** Enables “resume/edit” workflows by loading base config/state into a new `Builder`.
- **Risks/study notes:** Correctly choosing a platform instance from manifest lists is critical; parent/image identity fields are reconstructed heuristically.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/info.go`
- **Purpose:** Reports host and storage information (`Info()`).
- **Important symbols/config:** `InfoData`, `hostInfo()`, `storeInfo()`, `getHostDistributionInfo()`.
- **Dependencies:** runtime/system/cgroup/storage helpers, `/etc/os-release`.
- **Integration role:** Diagnostic/status output surface for CLI/API.
- **Risks/study notes:** Many probe failures are logged but non-fatal; output can be partial.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/install.md`
- **Purpose:** Installation/build documentation and required config files.
- **Important symbols/config:** distro package instructions, source-build deps, config file paths (`registries.conf`, `mounts.conf`, `seccomp.json`, `policy.json`), vendoring workflow.
- **Dependencies:** None (doc).
- **Integration role:** Operator/developer setup guidance.
- **Risks/study notes:** Contains version-specific distro guidance; likely to age quickly.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/mount.go`
- **Purpose:** Mount state management for builder containers.
- **Important symbols/config:** `Mount()`, `Mounted()`, `setMountPoint()`.
- **Dependencies:** storage mount APIs and builder `Save()`.
- **Integration role:** Keeps persisted builder state aligned with actual mount state.
- **Risks/study notes:** `Mounted()` self-heals stale `MountPoint` by querying container/layer metadata.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/new.go`
- **Purpose:** Creates new builders, optionally pulling base images and initializing container/config state.
- **Important symbols/config:**
  - `newBuilder()` main flow; helpers for naming/idmap (`imageNamePrefix`, `newContainerIDMappingOptions`, `findUnusedContainer`).
  - Pull policy parsing and `libimage.Pull` integration.
- **Dependencies:** `libimage`, short-name handling, manifest-instance selection, storage container creation, namespace/network setup.
- **Integration role:** Entry point for most build sessions; seeds all subsequent run/config/commit operations.
- **Risks/study notes:** Complex creation path with retries for duplicate names and staged cleanup on failure; annotation behavior depends on short-name resolution and `PreserveBaseImageAnns`.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/pull.go`
- **Purpose:** Pull wrapper into local store with policy/retry/decrypt/cache controls.
- **Important symbols/config:** `PullOptions`, `Pull()`.
- **Dependencies:** `libimage.Pull`, pull-policy parser, blob-cache lookup helper.
- **Integration role:** Public API for image ingestion, reused by builder creation workflows.
- **Risks/study notes:** Uses `context.Background()` for `runtime.Pull` instead of passed context in shown code; cancellation semantics may differ from caller expectation.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/push.go`
- **Purpose:** Push wrapper with signing, encryption, retry, compression-format and blob-cache controls.
- **Important symbols/config:** `PushOptions`, `Push()`, `cacheLookupReferenceFunc()`.
- **Dependencies:** `libimage.Push`, manifest digesting, docker canonical reference generation.
- **Integration role:** Export/publication path counterpart to `pull`/`commit`.
- **Risks/study notes:** Legacy `Compression` coexists with newer `CompressionFormat`/`ForceCompressionFormat`; mixed use can be confusing.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/release.sh`
- **Purpose:** Automates release bump flow: set version, prepend changelog, tag, bump next `-dev`, update epoch.
- **Important symbols/config:** `write_go_version`, `write_changelog`, `release_commit`, `dev_version_commit`, `epoch_commit`.
- **Dependencies:** `git`, `sed`, repo files (`define/types.go`, `Makefile`, changelogs).
- **Integration role:** Maintainer-side release process script.
- **Risks/study notes:** Assumes branch/tag layout and GNU `sed -i` behavior; directly rewrites changelog and commits without safety prompts.

## `sources/virtualization-containers/podman/vendor/go.podman.io/buildah/run.go`
- **Purpose:** Defines run-time option/types/constants for executing commands in builder containers.
- **Important symbols/config:**
  - `RunOptions` (isolation/runtime/namespace/network/mount/env/tty/capabilities/secrets/cgroup/CDI/compat volume behavior/valid exit codes).
  - `TerminalPolicy`, isolation aliases/constants, `compatLayerExclusions`.
  - Supporting structs: `runMountArtifacts`, `runMountInfo`, `IDMaps`, `netResult`.
- **Dependencies:** OCI runtime-spec mounts/tty sizing, buildah internal run-mount/sshagent/network/storage lock tooling.
- **Integration role:** Contract surface consumed by run execution logic elsewhere.
- **Risks/study notes:** Many deprecated knobs remain for compatibility; option interactions (network namespaces, terminal policy, builtin volumes) are high-complexity areas.

