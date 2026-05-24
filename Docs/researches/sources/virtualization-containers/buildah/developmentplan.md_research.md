# Research: sources/virtualization-containers/buildah/developmentplan.md

Source group: `group-027237-383babfcf81e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/commit.go`
- **Purpose:** Implements image commit flow from a working `Builder` container into a destination image reference, including tagging, manifest-list updates, metadata, retry, policy checks, optional SBOM output handling, and digest/canonical-reference reporting.
- **Important symbols/config:** `CommitOptions` (large behavior surface: compression, timestamps, history/layer omission, signing, encryption, linked layers, annotations, manifest-list, retries), `CommitResults`, `checkRegistrySourcesAllows()`, `addManifest()`, `storageAllowedPolicyScopes`.
- **Dependencies:** Strongly coupled to `image/v5` copy/signature/transports/manifest APIs, local storage transport (`is.Transport`), `libimage/manifests`, blob cache, `metadata.Build`, and builder internals (`makeContainerImageRef`, `sbomScan`).
- **Integration role:** Top-level “publish image” path used by CLI/API; delegates actual source-image construction to `image.go` and copy plumbing to `common.go`.
- **Risks:** Option interaction complexity (timestamp flags, empty/history omission, compression format forcing), policy/env override ambiguity (`BUILD_REGISTRY_SOURCES`), transport-specific behavior differences for tags, temp-name cleanup edge cases.
- **Study notes:** Trace `CommitResults()` in order: destination bootstrap → policy/block checks → optional SBOM → `makeContainerImageRef` → blob cache wrapping → copy/retry → post-write naming/IID/local outputs → manifest digest/config digest extraction → optional manifest list add.

### `sources/virtualization-containers/buildah/commit_test.go`
- **Purpose:** Validates commit behavior for linked layers ordering/content, compression/media type behavior, and empty-layer/history-omission semantics on scratch and derived images.
- **Important symbols/config:** `TestCommitLinkedLayers`, `TestCommitCompression`, `TestCommitEmpty`; heavy use of `CommitOptions` fields (`Prepended/AppendedLinkedLayers`, `Compression`, `EmptyLayer`, `OmitLayerHistoryEntry`).
- **Dependencies:** Uses storage backend (`vfs` default), OCI layout transport, image storage transport, manifest parsing APIs, tar readers/writers.
- **Integration role:** Regression suite covering critical commit semantics expected by upstream Buildah behavior.
- **Risks:** Non-parallel tests due to global SELinux-related issue; storage-driver/environment differences could alter runtime characteristics.
- **Study notes:** Useful oracle for intended layer/history alignment rules and unsupported compressor behavior expectations.

### `sources/virtualization-containers/buildah/common.go`
- **Purpose:** Shared helpers for copy/system context setup and retry policy around image copying.
- **Important symbols/config:** `getCopyOptions`, `getSystemContext`, `retryCopyImage`, `retryCopyImageWithOptions`.
- **Dependencies:** `image/v5/copy`, signature policy context, retry utilities, storage/docker transport checks.
- **Integration role:** Central plumbing used by commit/push-like operations to standardize copy options and retry behavior.
- **Risks:** Retry predicates are transport-conditional; wrong destination classification could under/over-retry.
- **Study notes:** `storage.ErrLayerUnknown` special-case retry is key for local-store race tolerance.

### `sources/virtualization-containers/buildah/common_test.go`
- **Purpose:** Tests retry behavior, especially the local-storage phantom-layer race path.
- **Important symbols/config:** `testRetryCopyImageWrappedStore` deletes a just-created image to simulate race; exercises retry toggles.
- **Dependencies:** Manual OCI-layout construction, `retryCopyImageWithOptions`, storage wrapper behavior.
- **Integration role:** Ensures resilience logic in `common.go` is not dead code and still required.
- **Risks:** Synthetic race tests can be brittle if lower-level copy/storage behavior changes.
- **Study notes:** Confirms why retry-on-`ErrLayerUnknown` exists and when it should be disabled/enabled.

### `sources/virtualization-containers/buildah/config.go`
- **Purpose:** Builder configuration initialization, normalization, and mutator/accessor surface for image config/history/annotations/platform metadata.
- **Important symbols/config:** `initConfig`, `fixupConfig`, `unmarshalConvertedConfig`, broad `Set*`/`Unset*` APIs, linked/empty layer history helpers.
- **Dependencies:** Docker/OCI image structs, manifest conversion/update APIs, platform normalization utilities.
- **Integration role:** Canonical in-memory config state manager used before commit; keeps OCI and Docker config views aligned where possible.
- **Risks:** Format mismatch caveats (fields dropped in OCI vs Docker), duplicated state between `b.OCIv1` and `b.Docker`, warning-only behavior for unsupported persisted fields.
- **Study notes:** Pay attention to persistence semantics: several setters affect build-time behavior but may be discarded depending on output format.

### `sources/virtualization-containers/buildah/convertcw.go`
- **Purpose:** Converts a normal image into confidential-workload form (encrypted disk image payload) and commits as a new image.
- **Important symbols/config:** `CWConvertImageOptions`, `CWConvertImage`, use of `mkcw.Archive`, aggressive config scrubbing before commit.
- **Dependencies:** Builder lifecycle (`NewBuilder`, mount/unmount/delete), `mkcw` internals, storage size queries, commit path.
- **Integration role:** Specialized pipeline layered atop regular builder/commit machinery for TEE-compatible images.
- **Risks:** Multiple mount/delete defer paths; attestation/passphrase flow failure handling is security-sensitive; config clearing must remain consistent with runtime expectations.
- **Study notes:** Conversion builds a new target rootfs by untarring generated encrypted artifacts, then commits with sanitized metadata and `/entrypoint`.

### `sources/virtualization-containers/buildah/convertcw_test.go`
- **Purpose:** End-to-end tests for confidential workload conversion with varying attestation server responses and ignore-error flags.
- **Important symbols/config:** `dummyAttestationHandler`, `TestCWConvertImage`.
- **Dependencies:** Temporary HTTP server, mkcw helpers (`ReadWorkloadConfigFromImage`, `CheckLUKSPassphrase`), local storage mounting.
- **Integration role:** Verifies functional correctness of generated `disk.img`, `krun-sev.json`, and `entrypoint`.
- **Risks:** Network timing/environment sensitivity; conditional skips hide failures in some environments.
- **Study notes:** Good reference for expected artifacts and failure policy behavior around attestation.

### `sources/virtualization-containers/buildah/delete.go`
- **Purpose:** Deletes builder container and invalidates builder identity fields.
- **Important symbols/config:** `(*Builder).Delete()`.
- **Dependencies:** storage `DeleteContainer`.
- **Integration role:** Finalizer used across flows (`convertcw`, lifecycle cleanup).
- **Risks:** Caller misuse after delete (object fields blanked but object still exists).
- **Study notes:** Minimal but critical for leak prevention.

### `sources/virtualization-containers/buildah/developmentplan.md`
- **Purpose:** High-level project goals (Kubernetes integration, user namespace support, build feature parity, community issue response).
- **Important symbols/config:** N/A (strategic doc).
- **Dependencies:** Links to issue tracker/community process.
- **Integration role:** Directional context, not runtime behavior.
- **Risks:** Potentially stale planning statements.
- **Study notes:** Useful to frame why rootless/userns and compatibility paths are prominent in code.

### `sources/virtualization-containers/buildah/digester.go`
- **Purpose:** Digest utilities for raw/tar content and multi-item composite digests; includes tar filtering to normalize headers.
- **Important symbols/config:** `CompositeDigester`, `newTarFilterer`, `tarDigester`, `modifyTarHeaderForDigesting`.
- **Dependencies:** `archive/tar`, `go-digest`, pipe/goroutine coordination.
- **Integration role:** Supports deterministic digesting of file/dir content units.
- **Risks:** Concurrency/close ordering in `tarFilterer`, replacement-content size mismatch handling, silent `closeOpenDigester()` error discard.
- **Study notes:** Timestamp zeroing is central to stable tar-based digest reproducibility.

### `sources/virtualization-containers/buildah/digester_test.go`
- **Purpose:** Validates composite digest modes and tar filter behaviors (skip/replace/multi-archive stream handling).
- **Important symbols/config:** `TestCompositeDigester`, `TestTarFilterer`.
- **Dependencies:** Tar IO paths and filter callback semantics.
- **Integration role:** Guards deterministic digest logic and filter correctness.
- **Risks:** Test complexity around wrapped closers and archive boundaries.
- **Study notes:** Demonstrates expected “multi” digest type construction scenarios.

### `sources/virtualization-containers/buildah/go.mod`
- **Purpose:** Module definition and direct/indirect dependency set.
- **Important symbols/config:** `module go.podman.io/buildah`, `go 1.25.6`, large dependency graph including `go.podman.io/{image,storage,common}`, `opencontainers/*`, `moby/buildkit`.
- **Dependencies:** Entire build/runtime ecosystem.
- **Integration role:** Version pinning and compatibility boundary for all code in this group.
- **Risks:** Fast-moving container stack; API drift across related podman/image/storage pseudo-versions.
- **Study notes:** Podman/image/storage versions are synchronized snapshots, suggesting cross-repo lockstep expectations.

### `sources/virtualization-containers/buildah/go.sum`
- **Purpose:** Checksums for module dependency integrity.
- **Important symbols/config:** Hash entries for all resolved module versions.
- **Dependencies:** Mirrors `go.mod` resolution closure.
- **Integration role:** Supply-chain verification and reproducible module fetches.
- **Risks:** Large surface for indirect update churn; mismatches indicate tampering or stale module cache state.
- **Study notes:** Research value is provenance/integrity, not behavior.

### `sources/virtualization-containers/buildah/image.go`
- **Purpose:** Core image source construction for commit: layer enumeration, extraction/squash/confidential conversion, filtering, compression, manifest/config building (OCI and Docker), and blob serving.
- **Important symbols/config:** `containerImageRef`, `containerImageSource`, `makeContainerImageRef`, `NewImageSource`, `makeFilteredLayerWriteCloser`, OCI/Docker manifest builders, linked-layer preprocessing.
- **Dependencies:** Storage diff/mount APIs, tar filtering, mkcw, copier/chrootarchive, manifest/config override utilities, digesting.
- **Integration role:** Backbone behind `CommitResults`; translates mutable builder state into immutable image blobs/manifest/config.
- **Risks:** Very high complexity; many conditional paths (squash, confidential, windows, exclusions, history omission, synthetic layers). Subtle history↔diffID consistency invariants.
- **Study notes:** Best studied in phases: ref assembly (`makeContainerImageRef`) → source emission (`NewImageSource`) → per-layer transform/write → manifest/history finalize.

### `sources/virtualization-containers/buildah/import.go`
- **Purpose:** Reconstructs a `Builder` from an existing container or image by importing config/metadata.
- **Important symbols/config:** `importBuilderDataFromImage`, `importBuilder`, `importBuilderFromImage`.
- **Dependencies:** storage lookup, image manifest selection (including list instance choice), `initConfig`, namespace/network defaults.
- **Integration role:** Enables “resume/edit/rebuild” workflows from existing artifacts.
- **Risks:** Depends on correct image instance selection for multi-arch lists; ID map derivation across defaults/layer/container can be subtle.
- **Study notes:** Understand three entry points: by container, by image name, and shared internal import from image ID.

### `sources/virtualization-containers/buildah/info.go`
- **Purpose:** Collects host/store diagnostic info for `buildah info`-style outputs.
- **Important symbols/config:** `InfoData`, `Info`, `hostInfo`, `storeInfo`, `getHostDistributionInfo`.
- **Dependencies:** runtime/cgroups/memory/uptime/system calls, storage status APIs.
- **Integration role:** Operational observability and support diagnostics.
- **Risks:** Best-effort logging on partial failures; mixed key naming/casing in output map can complicate consumers.
- **Study notes:** Distribution parsing is `/etc/os-release`-based and intentionally tolerant.

### `sources/virtualization-containers/buildah/install.md`
- **Purpose:** User/operator installation and build-from-source guidance across distros, plus config file expectations.
- **Important symbols/config:** Package-manager install commands, required config files (`registries.conf`, `mounts.conf`, `seccomp.json`, `policy.json`), vendoring instructions.
- **Dependencies:** External distro packaging ecosystem and containers-common assets.
- **Integration role:** Onboarding and environment prerequisites.
- **Risks:** Likely partially outdated version/kernel requirements and distro instructions over time.
- **Study notes:** Useful context for why runtime config file discovery/fallback logic appears in code.

### `sources/virtualization-containers/buildah/mount.go`
- **Purpose:** Mount state management for build containers.
- **Important symbols/config:** `Mount`, `Mounted`, `setMountPoint`.
- **Dependencies:** storage mount/mounted/container/layer APIs plus `Save()` persistence.
- **Integration role:** Fundamental lifecycle helper used by build/convert/extract operations.
- **Risks:** State drift between real mount count and persisted `MountPoint` is handled but can still fail if store queries fail.
- **Study notes:** `Mounted()` doubles as reconciliation logic, not just a boolean query.

