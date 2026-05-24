# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/containers.go

Source group: `group-037544-31276abb71d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/.dockerignore`
- **Purpose:** Excludes build/context noise from Docker build context.
- **Important config:** `bundles`, `.gopath`, `vendor/pkg`.
- **Dependencies:** Docker build context behavior.
- **Integration role:** Keeps image build inputs small and deterministic for this vendored module.
- **Risks:** If needed generated artifacts land in ignored paths, container builds may miss required files.
- **Study notes:** Compare with `.gitignore` to spot differences between “not in image context” vs “not in VCS”.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/.gitignore`
- **Purpose:** Ignore generated binaries, docs artifacts, temp editor files, and build/test outputs.
- **Important config:** Patterns for manpages, `vendor/pkg/`, `containers-storage*`, docs intermediates, Vagrant outputs.
- **Dependencies:** Git ignore semantics; project scripts generating these files.
- **Integration role:** Keeps repo clean despite heavy generated artifacts from docs/build/testing.
- **Risks:** Broad ignore patterns can hide unintentionally created files.
- **Study notes:** Useful to infer build pipeline outputs (`man/`, `docs/`, `tests/tools/build`).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/.golangci.yml`
- **Purpose:** Lint/format policy for the module.
- **Important symbols/config:**  
  - `version: "2"`  
  - formatter: `gofumpt`  
  - linters: `nolintlint`, `unconvert` + `staticcheck` with most checks enabled except `ST1003`, `QF1008`  
  - unlimited issue caps (`0`).
- **Dependencies:** `golangci-lint`, `staticcheck`.
- **Integration role:** Enforced by `make lint` / `make fmt`.
- **Risks:** Disabled checks may allow style/selector patterns intentionally; issue caps can produce large CI output.
- **Study notes:** Align local editor format/lint to this file to avoid churn.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/.mailmap`
- **Purpose:** Canonicalizes author names/emails for logs and generated AUTHORS list.
- **Important config:** Extensive alias mappings; comment references `hack/generate-authors.sh`.
- **Dependencies:** Git shortlog/mailmap support.
- **Integration role:** Clean attribution and historical contributor identity normalization.
- **Risks:** Stale or malformed mappings can misattribute contributions.
- **Study notes:** Treat as metadata hygiene, not runtime logic.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/AUTHORS`
- **Purpose:** Generated contributor roster.
- **Important config:** Header says generated via `hack/generate-authors.sh`.
- **Dependencies:** Git history + `.mailmap`.
- **Integration role:** Licensing/compliance and attribution artifact.
- **Risks:** Manual edits likely overwritten; drift if generation process not rerun.
- **Study notes:** Not authoritative for code ownership decisions alone.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/LICENSE`
- **Purpose:** Apache-2.0 license terms plus Docker copyright notice.
- **Important config:** Standard Apache 2.0 grants/limitations and patent clause.
- **Dependencies:** Legal usage/distribution workflows.
- **Integration role:** Governs reuse, redistribution, and modifications of this vendored library.
- **Risks:** Downstream redistribution must preserve required notices/terms.
- **Study notes:** Pair with `NOTICE` for attribution obligations.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/Makefile`
- **Purpose:** Build, cross-build, test, lint, docs, and dependency maintenance entrypoints.
- **Important symbols/config:**  
  - `AUTOTAGS` from `hack/btrfs_tag.sh` and `hack/libsubid_tag.sh`  
  - `BUILDFLAGS` and race-aware `TESTFLAGS`  
  - targets: `containers-storage`, `cross`, `local-test-*`, `lint`, `fmt`, `tidy`.
- **Dependencies:** Go toolchain, podman (for `tidy-in-container`), golangci-lint, docs build scripts.
- **Integration role:** Primary developer/CI orchestration surface.
- **Risks:** Cross target matrix is explicit and can stale; privileged tests required; tag auto-detection affects behavior.
- **Study notes:** `local-cross` compiles all packages and CLI per target, useful for portability checks.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/NOTICE`
- **Purpose:** Attribution and legal export-control notice.
- **Important config:** Docker origin, included `kr/pty` MIT component, BIS/export reminder.
- **Dependencies:** Apache NOTICE distribution requirements.
- **Integration role:** Required legal text when redistributing derivative binaries/packages.
- **Risks:** Missing NOTICE propagation can create compliance gaps.
- **Study notes:** Keep with LICENSE in release artifacts.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/OWNERS`
- **Purpose:** Maintainer/reviewer metadata.
- **Important config:** `approvers` and `reviewers` lists.
- **Dependencies:** Project governance tooling/conventions.
- **Integration role:** Indicates expected code review authority in upstream flow.
- **Risks:** May be stale in vendored copy; not enforced in this downstream repo unless wired.
- **Study notes:** Useful for tracing upstream decision-makers.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/README.md`
- **Purpose:** High-level architecture and usage of storage library + `containers-storage` CLI.
- **Important concepts:** Layer/image/container model, IDs/names, metadata vs big data semantics.
- **Dependencies:** Go, Vagrant for VM-related operations, `libvirt`/`virtualbox`.
- **Integration role:** Conceptual contract for callers of storage APIs.
- **Risks:** Architectural docs can lag implementation details.
- **Study notes:** Read before code-level APIs (`images.go`, `containers.go`, `check.go`).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/VERSION`
- **Purpose:** Module version marker.
- **Important config:** `1.63.0-dev`.
- **Dependencies:** Release/versioning tooling.
- **Integration role:** Signals vendored snapshot maturity.
- **Risks:** `-dev` indicates potentially unreleased behavior; downstream assumptions may break.
- **Study notes:** Correlate with upstream tag/commit when debugging.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/check.go`
- **Purpose:** Store integrity verification (`Check`) and remediation (`Repair`) across layers/images/containers.
- **Important symbols/config:**  
  - error aliases (`ErrLayerUnaccounted`, `ErrImageLayerMissing`, etc.)  
  - `CheckOptions`, `CheckMost()`, `CheckEverything()`  
  - `CheckReport` maps for damaged entities  
  - `RepairOptions`, `RepairEverything()`.
- **Dependencies:** graph/layer/image/container stores, graph driver (`ListLayers`, `Get/Put`, `Diff`, `Remove`), tar/archive parsing, id mapping utilities.
- **Integration role:** Safety/maintenance mechanism to detect corruption, missing metadata, digest mismatches, unreferenced/unaccounted layers, and propagate errors up dependency chains.
- **Risks:**  
  - Expensive operations (full diff extraction, mount scans).  
  - Repair can delete containers/images/layers; destructive if report is misinterpreted.  
  - Option-dependent blind spots (e.g., skipping `LayerContents`).  
  - Concurrent external writers can still create race-like observations.
- **Study notes:**  
  - Whiteout/hardlink handling is central to expected-tree reconstruction.  
  - Ignore knobs derive from graph/pull options (`ignore_chown_errors`, `force_mask`, hard links).  
  - Deletion ordering logic is non-trivial (depth + unaccounted ordering).

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/containers.go`
- **Purpose:** Persistent container metadata store and big-data management.
- **Important symbols/config:**  
  - `Container` model (IDs, names, layer/image links, metadata, big data, UID/GID maps, flags).  
  - dual-location persistence (`containers.json` stable + `volatile-containers.json` optional transient).  
  - lock/reload primitives: `startReading/startWriting`, `reloadIfChanged`, `load`, `save`.  
  - APIs: `create`, `Delete`, `Lookup`, `SetBigData`, `GarbageCollect`.
- **Dependencies:** lockfile synchronization, `jsoniter` alias (`json`), trunc index, atomic file writes, ID validation/generation, digest library.
- **Integration role:** Core CRUD/indexing for containers; bridges in-memory indexes with on-disk JSON + per-container data directories.
- **Risks:**  
  - Consistency relies on cooperative lock discipline across processes.  
  - Duplicate-name self-healing may require write lock escalation.  
  - Volatile store (`NoSync`) trades durability for performance.  
  - BigData metadata cache may be stale until recomputed/write path.
- **Study notes:** Start with `load/save/reloadIfChanged` to understand consistency model, then `create/Delete` for lifecycle behavior.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/errors.go`
- **Purpose:** Re-export canonical error values from `types` plus one internal sentinel.
- **Important symbols/config:** Many public `Err*` vars (`ErrImageUnknown`, `ErrStoreIsReadOnly`, etc.), internal `errInvalidUpdateNameOperation`.
- **Dependencies:** `go.podman.io/storage/types`.
- **Integration role:** Shared error taxonomy across package for stable caller checks (`errors.Is`).
- **Risks:** Behavior depends on upstream `types` package contracts; alias changes propagate broadly.
- **Study notes:** Use these exported vars for matching instead of string comparisons.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/idset.go`
- **Purpose:** Interval-based ID range math for UID/GID mappings.
- **Important symbols/config:**  
  - `idSet` with immutable interval sets  
  - operations: `subtract`, `union`, `size`, `findAvailable`, `zip`  
  - custom `interval` implementing `intervalset.Interval`  
  - `hasOverlappingRanges` validation helper returning `ErrInvalidMappings`.
- **Dependencies:** `github.com/google/go-intervals/intervalset`, `idtools.IDMap`, `types.ErrNoAvailableIDs`.
- **Integration role:** Foundational utility for allocation/validation of user namespace ID mappings.
- **Risks:**  
  - Iterator uses goroutine/channels; misuse of cancel semantics could leak (comment explicitly warns).  
  - Overlap detection error messages aggregate conflicts but don’t auto-correct.
- **Study notes:** `zip` is key for constructing final host↔container mappings from available sets.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/images.go`
- **Purpose:** Image metadata store with digest/name indexes and big-data handling.
- **Important symbols/config:**  
  - `Image` model (`Digest`, `Digests`, `TopLayer`, `MappedTopLayers`, names/history, big data).  
  - manifest key conventions: `ImageDigestManifestBigDataNamePrefix`, `ImageDigestBigDataKey`.  
  - lock/reload/save pattern parallel to container store.  
  - digest index maintenance in `recomputeDigests` and `setBigData`.
- **Dependencies:** lockfile, jsoniter alias, trunc index, digest library, atomic writes, string utilities.
- **Integration role:** Canonical image bookkeeping used by higher store logic; supports lookup by ID/name/digest and maps image-layer relationships.
- **Risks:**  
  - Read-only stores reject mutating operations (`ErrStoreIsReadOnly`).  
  - Digest semantics depend on big-data key naming and manifest digest callback correctness.  
  - Duplicate names in store require cleanup path and may fail in RO mode.
- **Study notes:** Track how `bydigest` is pruned/rebuilt on every big-data update to avoid stale lookup assumptions.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/jsoniter.go`
- **Purpose:** Package-level JSON backend alias.
- **Important symbols/config:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** Centralizes JSON marshal/unmarshal implementation used by stores.
- **Risks:** Behavior is “compatible” but not identical in all edge cases to stdlib; subtle serialization differences are possible.
- **Study notes:** Any JSON behavior investigation should start from this alias choice.

