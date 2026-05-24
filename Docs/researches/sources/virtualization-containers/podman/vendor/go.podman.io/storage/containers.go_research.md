# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/containers.go

Source group: `group-035736-16ede77968d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/.dockerignore`
- **Purpose:** Excludes build/cache artifacts from Docker build context for this vendored module.
- **Important config:** Ignores `bundles`, `.gopath`, `vendor/pkg`.
- **Integration role:** Keeps container build contexts smaller and avoids copying local/generated state.
- **Risks:** If required generated content ever lands under ignored paths, image builds may miss needed files.
- **Study notes:** Compare with top-level Podman `.dockerignore` to ensure no conflicting expectations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/.gitignore`
- **Purpose:** Ignores generated binaries, docs output, test/build artifacts, editor/temp files.
- **Important config:** Ignores `docs/_build`, generated `man/*`, `vendor/pkg/`, `containers-storage*`, Vagrant artifacts.
- **Integration role:** Prevents noisy diffs in a repo with many generated docs/binaries.
- **Risks:** Broad patterns (e.g., `*.test`, `vendor/pkg/`) can hide accidentally important local changes.
- **Study notes:** Align with Makefile outputs (`containers-storage*`, docs/man) to validate cleanup paths.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/.golangci.yml`
- **Purpose:** Defines lint/format policy for the storage module.
- **Important config:** `gofumpt` formatter; linters `nolintlint`, `unconvert`; `staticcheck` with `all` minus `ST1003` and `QF1008`; unlimited issue counts.
- **Integration role:** Used by `make lint` / `make fmt`; codifies permissive but opinionated static analysis.
- **Risks:** Disabling specific staticcheck rules may allow naming/selector-style issues to persist.
- **Study notes:** Check CI pipeline to confirm this exact config is enforced in vendored usage.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/.mailmap`
- **Purpose:** Canonicalizes contributor identities (name/email aliases) for logs and generated author lists.
- **Important symbols/config:** Large alias mapping; comments reference `hack/generate-authors.sh` and `git shortlog`.
- **Integration role:** Normalizes history attribution and feeds `AUTHORS` generation.
- **Risks:** Stale/mistyped aliases can fragment attribution or map identities incorrectly.
- **Study notes:** Any contributor-metrics tooling should read `.mailmap` to avoid double-counting.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/AUTHORS`
- **Purpose:** Generated contributor roster for legal/attribution visibility.
- **Important config:** Header points to `hack/generate-authors.sh`; very large historical list.
- **Integration role:** Human-facing provenance file, complementary to `.mailmap`.
- **Risks:** Manual edits likely overwritten; list can drift if generation script/process changes.
- **Study notes:** Treat as generated artifact, not primary identity source.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/LICENSE`
- **Purpose:** Apache-2.0 license text and project copyright notice.
- **Important config:** Standard Apache-2.0 terms, patent grant, redistribution obligations.
- **Integration role:** Governs reuse/distribution of this vendored code in Podman.
- **Risks:** Downstream redistribution must preserve notices/conditions; patent-termination clause applies.
- **Study notes:** Check for additional per-file license headers if mixing with differently licensed vendor code.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/Makefile`
- **Purpose:** Build/test/lint/docs automation for `containers-storage` and library checks.
- **Important config/symbols:**  
  - `AUTOTAGS` from `hack/btrfs_tag.sh` and `hack/libsubid_tag.sh`.  
  - `local-cross` builds many OS/ARCH targets with `CGO_ENABLED=0`.  
  - `local-test-unit`, `local-test-integration`, `lint`, `fmt`, `tidy`.
- **Dependencies:** `go`, `golangci-lint`, optional `podman`, docs toolchain, test scripts.
- **Integration role:** Primary developer entrypoint; also encodes feature-tag behavior.
- **Risks:** Cross-build matrix may lag current Go/arch support; tests note superuser needs; dynamic test `-race` detection can vary by environment.
- **Study notes:** Follow `docs/` and `tests/test_runner.bash` for end-to-end pipeline understanding.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/NOTICE`
- **Purpose:** Attribution and legal notice companion to Apache license.
- **Important content:** Docker attribution, bundled `kr/pty` mention, export-control reminder links.
- **Integration role:** Required notice propagation in compliant redistributions.
- **Risks:** Missing NOTICE in downstream packages can create compliance gaps.
- **Study notes:** Ensure packaging process copies `NOTICE` alongside `LICENSE`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/OWNERS`
- **Purpose:** Declares approvers/reviewers for governance/review workflows.
- **Important config:** YAML lists maintainers in `approvers` and `reviewers`.
- **Integration role:** Used by project processes (often bots/review policies) rather than runtime.
- **Risks:** If stale, review routing and code ownership signals degrade.
- **Study notes:** Cross-check with active maintainers in upstream containers/storage.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/README.md`
- **Purpose:** High-level architecture of storage library and CLI.
- **Important concepts:** Layer/image/container model, IDs+names resolution, metadata vs big data, VM/vagrant notes, `make binary`.
- **Integration role:** Conceptual map for all core store code in this package.
- **Risks:** README can lag behavior in current code (especially evolving storage drivers).
- **Study notes:** Use as terminology baseline before reading `store`, `layers`, `images`, `containers` internals.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/VERSION`
- **Purpose:** Module version marker.
- **Important config:** `1.63.0`.
- **Integration role:** Useful for vendor provenance/debugging compatibility.
- **Risks:** Vendored code may diverge from upstream tag despite same version file.
- **Study notes:** Verify against Podman’s go module/vendor metadata when tracing bugs.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/check.go`
- **Purpose:** Store integrity audit (`Check`) and remediation (`Repair`) across layers/images/containers.
- **Important symbols/config:**  
  - Error aliases (`ErrLayerUnaccounted`, `ErrImageDataMissing`, etc.) from `types`.  
  - `CheckOptions` (`CheckMost`, `CheckEverything`) and `RepairOptions` (`RepairEverything`).  
  - `CheckReport` tracks RW/RO layer/image issues plus parent/order metadata.
- **Dependencies:** Graph driver APIs (`Diff`, `Get`, `Put`, `ListLayers`, `Remove`), tar parsing, archive whiteouts, ID mapping (`idtools`), store iterators (`readAll*Store` helpers).
- **Integration role:** Safety/maintenance path for detecting corruption, drift, dangling metadata, unreferenced objects.
- **Risks:** Expensive operations (diff/mount/tree walk); content comparisons can be noisy with chown/force-mask/hard-link timestamp behavior; repair deletes objects and can cascade.
- **Study notes:** Key logic: reconstruct expected FS tree from layered tar headers, compare to mounted tree (`checkDirectory`), then sort deletion order (including special handling for unaccounted driver-only layers).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/containers.go`
- **Purpose:** Container metadata store implementation with persistence, locking, indexing, and big-data support.
- **Important symbols/config:**  
  - `Container` schema (IDs, names, image/layer links, big-data maps, UID/GID maps, flags, volatile marker).  
  - Dual-location persistence: stable `containers.json` and optional volatile JSON (`volatile-containers.json`).  
  - Locking model: filesystem lockfile + in-process RW mutex + reload-on-change.
- **Dependencies:** `lockfile`, `truncindex`, `stringid`, `ioutils`, `digest`, `idtools`, filesystem operations.
- **Integration role:** Backing store for runtime/container records used by higher-level store APIs.
- **Risks:** Complex lock/reload flow is correctness-critical; load-time duplicate-name healing mutates state; some read-like calls require write lock (`BigDataSize`, `BigDataDigest`) due to backfill behavior.
- **Study notes:** Understand lifecycle helpers (`create`, `Delete`, `GarbageCollect`, `saveFor`) and volatile-store semantics for transient runtime setups.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/errors.go`
- **Purpose:** Re-exports canonical typed errors from `go.podman.io/storage/types`.
- **Important symbols:** Public error vars (`ErrContainerUnknown`, `ErrStoreIsReadOnly`, etc.) plus private `errInvalidUpdateNameOperation`.
- **Integration role:** Keeps package-level API stable while centralizing definitions in `types`.
- **Risks:** Error identity relies on wrapping with `%w`; inconsistent wrapping in callers can break `errors.Is`.
- **Study notes:** Useful index of domain error taxonomy for reading call sites.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/idset.go`
- **Purpose:** Interval-set utilities for UID/GID mapping math and overlap validation.
- **Important symbols/config:**  
  - `idSet` over `intervalset.ImmutableSet`.  
  - `getHostIDs`, `getContainerIDs`, `subtract`, `union`, `findAvailable`, `zip`.  
  - `hasOverlappingRanges` validates conflicting mapping ranges and returns `ErrInvalidMappings`.
- **Dependencies:** `github.com/google/go-intervals/intervalset`, `idtools`, `types.ErrNoAvailableIDs`.
- **Integration role:** Supports user-namespace ID allocation and mapping correctness in layer/container setup.
- **Risks:** Iterator uses goroutine/channel; cancel must be respected to avoid leaks (code does this via `defer cancel`).
- **Study notes:** Interval semantics are half-open `[start,end)`; overlap checks run independently for container and host ranges.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/images.go`
- **Purpose:** Image metadata store with lock-safe persistence, lookup indexes, names/digest handling, and big-data management.
- **Important symbols/config:**  
  - `Image` schema includes `Digest`, derived `Digests`, `TopLayer`, `MappedTopLayers`, `NamesHistory`.  
  - Digest rules via manifest-like keys (`ImageDigestManifestBigDataNamePrefix`), recomputed by `recomputeDigests`.  
  - Store supports RW and RO modes (`newImageStore`, `newROImageStore`), with `ErrStoreIsReadOnly` protections.
- **Dependencies:** `lockfile`, `truncindex`, `go-digest`, `ioutils`, `stringid`, `stringutils`.
- **Integration role:** Core mapping from names/digests to layer-backed image records; critical for pull/tag/remove flows.
- **Risks:** Duplicate-name self-healing during load can rewrite state; digest index maintenance must stay synchronized on set/delete/update; RO/RW transitions are sensitive.
- **Study notes:** Focus on `setBigData` path: updates size/digest metadata, refreshes `bydigest` index, persists atomically.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/jsoniter.go`
- **Purpose:** Central JSON implementation alias for the package.
- **Important symbols/config:** `var json = jsoniter.ConfigCompatibleWithStandardLibrary`.
- **Dependencies:** `github.com/json-iterator/go`.
- **Integration role:** All `json.Marshal/Unmarshal` calls in package route through this alias for compatibility/perf tuning.
- **Risks:** Behavior differences from stdlib are minimized but still possible in edge cases.
- **Study notes:** Good choke point if future debugging needs JSON backend swap/instrumentation.

