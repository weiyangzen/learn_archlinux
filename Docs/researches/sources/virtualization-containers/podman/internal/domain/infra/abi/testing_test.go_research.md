# Research: sources/virtualization-containers/podman/internal/domain/infra/abi/testing_test.go

Source group: `group-034636-fa4225993889`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/internal/domain/infra/abi/testing.go`

**Purpose**
- Implements `TestingEngine`, a local ABI test utility layer over Podman storage/libpod primitives.
- Exposes CRUD-style helpers for storage layers, layers/images/containers, and their “big data” blobs, mainly for controlled test setup/mutation.

**Important symbols / configuration**
- `type TestingEngine struct { Libpod *libpod.Runtime; Store storage.Store }`
  - `Store` is the central dependency; `Libpod` is present but unused in this file.
- Build constraint: `//go:build !remote && (linux || freebsd)` limits this to local Linux/FreeBSD builds.
- Key methods:
  - Creation: `CreateStorageLayer`, `CreateLayer`, `CreateImage`, `CreateContainer`
  - Data attach: `CreateLayerData`, `CreateImageData`, `CreateContainerData`
  - Content mutation: `ModifyLayer` (untar into mounted layer), `PopulateLayer` (apply diff)
  - Deletion: `RemoveStorageLayer`, `RemoveLayer`, `RemoveImage`, `RemoveContainer`
  - Raw data-file mutation/removal: `Modify*Data`, `Remove*Data`
- `datapath(itemType,id,key)` computes on-disk big-data path via:
  - `GraphRoot()`, `GraphDriverName()`, and pattern `driverName+"-"+itemType+"s"/id/key`.
  - Comment explicitly notes it is only “more or less accurate” for simple key names.
- Uses `manifest.Digest` when storing image big data in `CreateImageData`.

**Dependencies**
- Podman internal entities/options/reports: `internal/domain/entities`
- Storage backend APIs: `go.podman.io/storage`, graph driver, chroot archive untar
- ID generation: `stringid.GenerateNonCryptoID()`
- Standard libs: `bytes`, `os`, `filepath`, `context`, `fmt`

**Integration role**
- Acts as an ABI-facing adapter that maps test-oriented entity options to low-level storage operations.
- Supports tests that need to intentionally create, mutate, or corrupt state beyond normal high-level APIs (especially via direct file operations in `Modify*Data`/`Remove*Data`).

**Risks / edge cases**
- `ModifyLayer`: if `UntarWithRoot` fails, it still unmounts (good), but if unmount fails, unmount error masks untar error.
- `datapath` is heuristic and driver/layout-sensitive; may break with nonstandard key names or storage layout changes.
- Direct `os.Remove` / `os.WriteFile` bypass store abstractions and validation; can create state inconsistencies by design.
- No context cancellation usage in methods (context args ignored).
- `CreateContainer` stores result in variable named `image` (naming confusion only).

**Study notes**
- Compare with non-testing engines to see what invariants this test engine intentionally bypasses.
- Track how `entities.*Options` are populated by callers to understand which corruption/mutation scenarios are being exercised.
- If debugging storage failures, inspect graphroot layout assumptions used by `datapath`.

---

### FILE: `sources/virtualization-containers/podman/internal/domain/infra/abi/testing_test.go`

**Purpose**
- Compile-time interface conformance test.

**Important symbols / configuration**
- `var _ entities.TestingEngine = &TestingEngine{}`
  - Ensures `TestingEngine` satisfies `entities.TestingEngine` at build time.
- Same build tag as implementation: `!remote && (linux || freebsd)`.

**Dependencies**
- Only imports `go.podman.io/podman/v6/internal/domain/entities`.

**Integration role**
- Guards against interface drift between ABI testing implementation and entity contract.

**Risks**
- Minimal runtime risk (no runtime test logic); only catches signature/implementation mismatch at compile time.

**Study notes**
- Useful anchor when refactoring `entities.TestingEngine`; this file should fail fast if methods diverge.

