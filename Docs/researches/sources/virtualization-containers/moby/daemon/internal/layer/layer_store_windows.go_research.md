# Research: sources/virtualization-containers/moby/daemon/internal/layer/layer_store_windows.go

Source group: `group-032461-f9ac2955a8cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/layer/empty.go`
- **Purpose:** Defines a singleton `EmptyLayer` representing the canonical empty tar layer (1024 null-byte tar archive).
- **Important symbols/config:** `DigestSHA256EmptyTar`; `emptyLayer` methods implement `Layer` semantics with zero sizes and no parent; `IsEmpty(diffID)` helper.
- **Dependencies:** stdlib `archive/tar`, `bytes`, `io`, `errors`.
- **Integration role:** Used as a stable base/sentinel for “no-op” layer identity; `ChainID` and `DiffID` are identical for this layer.
- **Risks:** Correctness depends on tar writer behavior producing canonical empty tar bytes; if tar format behavior changed, digest constant/tests would catch mismatch.
- **Study notes:** `TarStreamFrom` only permits empty parent (`""`), explicitly errors otherwise.

### `sources/virtualization-containers/moby/daemon/internal/layer/empty_test.go`
- **Purpose:** Verifies `EmptyLayer` invariants and digest stability.
- **Important symbols/config:** `TestEmptyLayer` checks IDs, parent=nil, sizes=0, empty metadata, and hash of `TarStream()`.
- **Dependencies:** `opencontainers/go-digest`, stdlib `io`, `testing`.
- **Integration role:** Guards registry/content-address assumptions about empty layer identity.
- **Risks:** Test does not assert close behavior on returned stream; mainly focused on digest correctness.
- **Study notes:** Digest comparison is end-to-end (`io.Copy` into canonical digester), not just constant equality.

### `sources/virtualization-containers/moby/daemon/internal/layer/filestore.go`
- **Purpose:** File-backed metadata persistence layer (`layerdb`) for read-only layers and RW mounts.
- **Important symbols/config:**  
  - `supportedAlgorithms` currently only `sha256`.  
  - `fileMetadataStore` path layout by algorithm/encoded digest and `mounts/`.  
  - `fileMetadataTransaction` + `atomicwriter.WriteSet` for transactional commits.  
  - Metadata keys: `size`, `parent`, `diff`, `cache-id`, `descriptor.json`, `tar-split.json.gz`.
- **Dependencies:** `atomicwriter`, `ioutils` wrappers, `distribution.Descriptor`, `go-digest`, gzip/json/os/path libs, containerd logging.
- **Integration role:** Persistence boundary used by `layerStore` load/recovery/register/remove flows; also tracks mount metadata and orphan cleanup candidates.
- **Risks:**  
  - Partial filesystem corruption can produce invalid cache/mount IDs or parse failures.  
  - `List()`/`getOrphan()` rely on directory naming conventions (`*-removing`).  
  - No fsync semantics shown here; durability relies on underlying writer/fs behavior.
- **Study notes:** `GetParent`/`GetMountParent` treat missing file as “no parent”; ID validation for mounts/init IDs is strict lowercase hex + optional `-init`.

### `sources/virtualization-containers/moby/daemon/internal/layer/filestore_test.go`
- **Purpose:** Validates transaction failure paths, orphan detection, and ID validation.
- **Important symbols/config:** `TestCommitFailure`, `TestStartTransactionFailure`, `TestGetOrphan`, `TestIsValidID`.
- **Dependencies:** stdlib fs/syscall/testing, `stringid`, `go-digest`.
- **Integration role:** Ensures metadata store behavior is robust against malformed filesystem state.
- **Risks:** Tests use platform-specific errno expectations (`ENOTDIR`), potentially brittle on non-Unix.
- **Study notes:** `TestGetOrphan` simulates rename to `<digest>-<random>-removing`, matching production cleanup logic.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer.go`
- **Purpose:** Core package contracts and error model for RO/RW layer management.
- **Important symbols/config:** `Layer`, `RWLayer`, `Store`, `DescribableStore`, `Metadata`, `CreateRWLayerOpts`, and package-level errors.
- **Dependencies:** `go-digest` type aliases (`ChainID`, `DiffID`), `go-archive.Change`, `distribution.Descriptor`.
- **Integration role:** API surface used by daemon/image subsystems and platform-specific extensions.
- **Risks:** Interface guarantees are broad; concrete implementations must enforce lifecycle/reference correctness.
- **Study notes:** `ReleaseAndLog` is a convenience helper; release metadata is logged per cleaned layer.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_store.go`
- **Purpose:** Main in-memory + driver-backed implementation of `Store` for RO layers and RW mounts.
- **Important symbols/config:**  
  - `maxLayerDepth=125`.  
  - `layerStore` maps (`layerMap`, `mounts`), locks (`layerL`, `mountL`, `locker`).  
  - `Register`, `CreateRWLayer`, `Release`, `ReleaseRWLayer`, `Cleanup`.  
  - Tar-split assembly/application (`applyTar`, `getTarStream`, `assembleTarTo`).
- **Dependencies:** graphdriver, metadata store, tar-split (`asm`, `storage`), image-spec `identity.ChainID`, logging, locker, filesystem ops.
- **Integration role:** Central lifecycle coordinator: create/apply diff -> persist metadata -> reference accounting -> deletion/cleanup.
- **Risks:**  
  - Concurrency complexity (multiple locks + reference maps) can cause subtle races/panics if invariants break.  
  - Cleanup path intentionally renames metadata first; driver remove failure can leave “orphan” markers.  
  - `releaseLayer` uses panics for invariant violations (non-retained/child/reference cases).
- **Study notes:** `Register` deduplicates existing chain IDs after diff application and metadata prep, returning existing reference while cleaning newly created cache layer.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_store_windows.go`
- **Purpose:** Windows-only `RegisterWithDescriptor` exposure.
- **Important symbols/config:** `RegisterWithDescriptor` forwards to internal `registerWithDescriptor`.
- **Dependencies:** `distribution.Descriptor`.
- **Integration role:** Implements `DescribableStore` capability on Windows build.
- **Risks:** Minimal wrapper; behavior/risk is inherited from shared register path.
- **Study notes:** No extra validation; platform split is API exposure-level.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_test.go`
- **Purpose:** Broad integration tests for registering, restoring, releasing, deduping, and tar verification.
- **Important symbols/config:** helper scaffolding (`newTestStore`, `createLayer`, `tarFromFiles`, assertions), major tests: `TestLayerRelease`, `TestStoreRestore`, `TestTarStreamStability`, `TestTarStreamVerification`, `TestRegisterExistingLayer`.
- **Dependencies:** vfs graphdriver, archive/tar/compression, continuity driver, digest, filesystem.
- **Integration role:** Validates end-to-end invariants: content-addressing, reference tracking, restore-from-disk, and verification failure on tampered tar-split metadata.
- **Risks:** Several tests skip on Windows, indicating cross-platform behavior gaps.
- **Study notes:** `TestTarStreamVerification` explicitly corrupts tar-split metadata and expects verifier error string containing “could not verify layer data”.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_unix.go`
- **Purpose:** Unix mount ID generation policy.
- **Important symbols/config:** `mountID(name string)` returns random ID (`stringid.GenerateRandomID`).
- **Dependencies:** internal `stringid`.
- **Integration role:** Decouples user-provided mount name from graphdriver mount ID on Unix-like platforms.
- **Risks:** Random ID collisions are practically unlikely but theoretically possible.
- **Study notes:** Contrast with Windows implementation where mount ID equals name.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_unix_test.go`
- **Purpose:** Verifies RO layer `Size`/`DiffSize` semantics against graphdriver diff sizes (non-Windows).
- **Important symbols/config:** `graphDiffSize` helper; `TestLayerSize`.
- **Dependencies:** store test helpers, testing.
- **Integration role:** Ensures aggregate size (`parent + diff`) and per-layer diff accounting are coherent.
- **Risks:** Depends on driver behavior for `DiffSize`; test excludes Windows due to capability mismatch.
- **Study notes:** Uses small deterministic file contents for exact byte-size assertions.

### `sources/virtualization-containers/moby/daemon/internal/layer/layer_windows.go`
- **Purpose:** Windows-specific layer path retrieval and mount ID policy.
- **Important symbols/config:** `Getter` interface, `GetLayerPath`, `mountID(name)=name`.
- **Dependencies:** shared `Store`/`layerStore`, stdlib errors.
- **Integration role:** Supports host path access for layers where driver can expose direct layer path; fallback via `Get`/`Put`.
- **Risks:** Fallback path requires balanced `Get`/`Put`; errors there propagate.
- **Study notes:** Includes type assertion to concrete `*layerStore`; other `Store` impls are unsupported.

### `sources/virtualization-containers/moby/daemon/internal/layer/migration.go`
- **Purpose:** Supports migration/registration of existing graphdriver layers without replaying original tar input.
- **Important symbols/config:**  
  - `ChecksumForGraphID`: computes `diffID` and metadata stream (`tar-split`) from `driver.Diff`.  
  - `RegisterByGraphID`: registers layer metadata by known graph ID/diff/size/tarDataFile.  
  - `packSizeCounter`/`unpackSizeCounter` for size accounting.
- **Dependencies:** graphdriver diff stream, tar-split packers, gzip, digest, `identity.ChainID`.
- **Integration role:** Bridge path for importing pre-existing graph layers into layerdb while preserving dedupe semantics.
- **Risks:**  
  - If `tarDataFile` mismatches claimed `diffID`, verification issues surface later.  
  - Parent chain handling relies on passed `parent` correctness.
- **Study notes:** Duplicate-chain registration returns existing reference (with cleanup marker error internally), mirroring normal register dedupe behavior.

### `sources/virtualization-containers/moby/daemon/internal/layer/migration_test.go`
- **Purpose:** End-to-end test of migration APIs against standard registration equivalence.
- **Important symbols/config:** `TestLayerMigrationNoTarsplit`; helper `tarFromFilesInGraph`.
- **Dependencies:** graphdriver vfs setup, store helpers, bytes/io/path/runtime.
- **Integration role:** Proves migrated layers dedupe with normally registered layers and preserve reference semantics.
- **Risks:** Windows skipped; migration behavior there remains less covered.
- **Study notes:** Validates both base and child layers and release metadata behavior after dual references.

### `sources/virtualization-containers/moby/daemon/internal/layer/mount_test.go`
- **Purpose:** Tests RW mount initialization, size/changes reporting, and diff application.
- **Important symbols/config:** `TestMountInit`, `TestMountSize`, `TestMountChanges`, `TestMountApply`; `changeSorter`.
- **Dependencies:** archive change model, continuity driver for chmod, filesystem IO.
- **Integration role:** Verifies `RWLayer` contract behavior on top of graphdriver operations.
- **Risks:** Windows skipped; RW semantics may differ there.
- **Study notes:** `InitFunc` modifications are intentionally excluded from `RWLayer.Size()` expectations.

### `sources/virtualization-containers/moby/daemon/internal/layer/mounted_layer.go`
- **Purpose:** Implements mutable layer object (`mountedLayer`) and reference wrapper (`referencedRWLayer`).
- **Important symbols/config:**  
  - `cacheParent()` precedence: `initID` > parent cacheID > empty.  
  - RW ops: `TarStream`, `Size`, `Changes`, `Metadata`, `Mount/Unmount`, `ApplyDiff`.  
  - Internal reference map with retain/release checks.
- **Dependencies:** graphdriver via `layerStore`, `archive.Change`.
- **Integration role:** Runtime adapter between external `RWLayer` interface and low-level graphdriver methods.
- **Risks:** Reference bookkeeping errors surface as `ErrLayerNotRetained`; thread safety depends on proper locking around `references`.
- **Study notes:** `Metadata()` normalizes missing `"ID"` key to mount name.

### `sources/virtualization-containers/moby/daemon/internal/layer/ro_layer.go`
- **Purpose:** Implements immutable layer object, verification wrapper, and metadata persistence helper.
- **Important symbols/config:**  
  - `roLayer` fields: IDs, parent, cache ID, size, descriptor, refs.  
  - `TarStream` returns verified stream (`newVerifiedReadCloser`).  
  - `TarStreamFrom` returns unverified diff against specified ancestor.  
  - `storeLayer` writes tx metadata (including optional descriptor).  
  - `depth()` supports max-depth enforcement upstream.
- **Dependencies:** `distribution.Descriptor`, `go-digest`, io/fmt.
- **Integration role:** Core RO abstraction for content-addressed layers and read-time integrity enforcement.
- **Risks:** Verification happens at read EOF; consumers must fully read stream to trigger digest mismatch detection.
- **Study notes:** Error message on verify failure explicitly hints at internal layer-store tampering and recovery by re-pull/rebuild.

### `sources/virtualization-containers/moby/daemon/internal/layer/ro_layer_windows.go`
- **Purpose:** Windows-only describable layer support.
- **Important symbols/config:** compile-time assertion `var _ distribution.Describable = &roLayer{}` and `Descriptor()` getter.
- **Dependencies:** `distribution`.
- **Integration role:** Exposes stored descriptor metadata via distribution interface on Windows builds.
- **Risks:** Descriptor content validity depends on persisted metadata from registration path.
- **Study notes:** Small platform extension; no additional logic beyond accessor.

