# Research: sources/virtualization-containers/containerd/internal/cri/store/container/container_test.go

Source group: `group-028475-2408bb7fddb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `container.go`
**Purpose**
Implements the in-memory CRI container object and the thread-safe container `Store` used by containerd CRI to add/get/list/update/delete container records.

**Important symbols / configuration**
- `type Container`: aggregates immutable `Metadata`, mutable `Status` (`StatusStorage`), optional runtime handles (`containerd.Container`, `*cio.ContainerIO`), stop signaling (`*store.StopCh`, `*uint32`), and mutable `*stats.ContainerStats`.
- `Opts` + `WithContainer` / `WithContainerIO` / `WithStatus`: constructor options pattern.
- `NewContainer`: initializes `StopCh` and timeout-signal guard.
- `type Store`: guarded by `sync.RWMutex`; maintains:
  - `containers map[string]Container`
  - `idIndex *truncindex.TruncIndex` for prefix lookup
  - `labels *label.Store` for SELinux/process label reservation
  - optional `statsCollector`
- CRUD/update methods: `Add`, `Get`, `List`, `UpdateContainerStats`, `Delete`.

**Dependencies**
- containerd client types, CRI IO wrapper, local label/store/stats packages, truncindex, `errdefs`, CRI runtime API enums.

**Integration role**
Acts as the central container registry inside CRI: lifecycle operations call into this store, label reservations are tracked here, and stats collector registration/removal is synchronized with add/delete.

**Risks**
- `Container` values are copied in/out of maps; pointer fields (`Status`, `IO`, `Stats`, `StopCh`) are shared references, so callers can still mutate referenced state outside store lock expectations.
- `UpdateContainerStats` replaces pointer wholesale; no deep copy.
- `Delete` silently returns on index lookup failure.
- `WithStatus` persists status to disk and calls `Stop()` if already exited; behavior depends on caller-provided root path correctness.

**Study notes**
- `Get` supports truncated IDs via `TruncIndex`, and maps truncindex not-found to `errdefs.ErrNotFound`.
- `Delete` closes IO and releases process label before map/index removal, then updates stats collector.

---

## `container_test.go`
**Purpose**
Validates `Store` behavior and container option wiring (`WithContainerIO`).

**Important symbols / configuration**
- `TestContainerStore` covers add/get/list/update-stats/delete paths, duplicate add rejection, truncated-ID lookup, label reserve/release hooks, and not-found semantics.
- `TestWithContainerIO` checks optional IO attachment through constructor options.
- Uses `WithFakeStatus` for deterministic status behavior in unit tests.

**Dependencies**
- `testing`, `time`, `strings`, testify assert, SELinux enable check, CRI runtime types, local label/stats/io packages.

**Integration role**
Guards core store contract used by CRI runtime: identity resolution, label lifecycle, and mutable stats updates.

**Risks**
- Relies on map iteration order when deleting entries; assertions are count-based so mostly safe.
- SELinux label checks only run when SELinux is enabled, so behavior can be partially untested in non-SELinux environments.

**Study notes**
- Truncated ID generation in test (`half-length`) intentionally exercises `TruncIndex` matching and ambiguity handling assumptions.

---

## `fake_status.go`
**Purpose**
Provides an in-memory `StatusStorage` test double to avoid filesystem checkpointing in unit tests.

**Important symbols / configuration**
- `WithFakeStatus(status Status) Opts`: injects `fakeStatusStorage`; calls `c.Stop()` when `FinishedAt != 0` to emulate task-exit signaling.
- `fakeStatusStorage`: mutex-protected `status` with `Get`, `UpdateSync`, `Update`, `Delete` (no-op).

**Dependencies**
- `sync`, container-local `Status`/`UpdateFunc`.

**Integration role**
Used by constructor tests and store tests to isolate status mutation semantics from disk persistence behavior in `statusStorage`.

**Risks**
- `Delete` no-op means it does not emulate real checkpoint removal.
- `UpdateSync` aliases `Update`, so it does not validate sync-to-disk semantics.

**Study notes**
- Useful for unit scope; integration tests must still cover real `StoreStatus`/`LoadStatus` paths.

---

## `metadata.go`
**Purpose**
Defines immutable container metadata model and versioned JSON wire/checkpoint encoding.

**Important symbols / configuration**
- `Metadata` fields: identity (`ID`, `Name`, `SandboxID`), CRI config, image/log/stop signal, SELinux `ProcessLabel`.
- Versioning: `metadataVersion = "v1"`, `versionedMetadata`.
- Custom `MarshalJSON` / `UnmarshalJSON` with explicit version handling.

**Dependencies**
- `encoding/json`, `fmt`, CRI runtime API (`ContainerConfig`).

**Integration role**
Metadata is checkpointed as containerd labels and shared across CRI lifecycle code as immutable container identity/config context.

**Risks**
- Strict version gate: unknown versions hard-fail unmarshal.
- `Config` pointer is shared object data; immutability is by convention, not enforced structurally.

**Study notes**
- `metadataInternal` alias avoids recursive marshal behavior.

---

## `metadata_test.go`
**Purpose**
Tests metadata serialization compatibility and version enforcement.

**Important symbols / configuration**
- Confirms equivalence of `json.Marshal(meta)` and explicit `versionedMetadata`.
- Round-trip tests across both custom and standard marshal/unmarshal paths.
- Verifies unsupported version produces unmarshal error.

**Dependencies**
- `encoding/json`, `testing`, testify assert, CRI runtime types.

**Integration role**
Ensures checkpoint/label metadata format remains stable and versioned decode logic behaves as expected during upgrades.

**Risks**
- Focuses on happy-path + version mismatch; does not cover partial/malformed payload cases beyond JSON errors.

**Study notes**
- Good indicator that custom marshal hooks are intentionally compatible with default marshal calls.

---

## `status.go`
**Purpose**
Implements container status model, state derivation, versioned persistence format, and transactional status storage API with in-memory + on-disk update paths.

**Important symbols / configuration**
- `Status`: lifecycle timestamps, exit info, transient flags (`Starting`, `Removing`, `Unknown` not JSON-persisted), runtime resources, `Restore`.
- `State()`: derives CRI state precedence (`Unknown` > `FinishedAt` > `StartedAt` > `CreatedAt`).
- Versioning: `statusVersion = "v1"`, `versionedStatus`, `encode`/`decode`.
- `StatusStorage` interface: `Get`, `UpdateSync`, `Update`, `Delete`.
- `StoreStatus` / `LoadStatus`: persist/load at `<root>/status` with atomic writes.
- `statusStorage`: mutex-protected implementation.
- `deepCopyOf`: explicit deep copy, especially nested `Resources` for Linux/Windows (including hugepage limits and Windows affinity entries).

**Dependencies**
- `os`, `filepath`, `sync`, `encoding/json`, `errors`, `fmt`, `continuity.AtomicWriteFile`, CRI runtime API.

**Integration role**
Backbone of CRI container lifecycle persistence: enables safe concurrent reads/updates while supporting crash-resilient checkpointing when required (`UpdateSync`).

**Risks**
- Deep-copy maintenance burden: new `ContainerResources` fields require manual updates.
- Windows/Linux copy branches overwrite `copy.Resources`; assumption is one platform sub-struct is active.
- `decode` returns generic `"unsupported version"` without version detail.
- `Delete` uses rename+remove; cross-filesystem rename assumptions depend on same directory (currently true).

**Study notes**
- `Update` is memory-only by design; `UpdateSync` is persistence boundary.
- `Get` returns deep copy to prevent caller mutation of stored pointers.

---

## `status_test.go`
**Purpose**
Validates state derivation, encode/decode semantics, deep copy behavior, and persistence/update transaction behavior for status storage.

**Important symbols / configuration**
- `TestDeepCopyOfWindowsAffinityCpus`: nil filtering + independence of copied structures.
- `TestContainerState`: state-machine timestamp/flag mapping checks.
- `TestStatusEncodeDecode`: confirms non-persisted flags (`Removing`, `Starting`, `Unknown`) are excluded.
- `TestStatus`: end-to-end `StoreStatus`/`LoadStatus`, failed/successful `Update` vs `UpdateSync`, snapshot immutability, and idempotent delete.

**Dependencies**
- `testing`, `time`, `os`, `filepath`, `encoding/json`, `errors`, testify assert/require, CRI runtime types.

**Integration role**
Protects correctness of CRI status checkpointing semantics and mutation guarantees expected by higher-level container lifecycle logic.

**Risks**
- No concurrent stress tests despite mutex-based implementation.
- Limited corruption/failure injection around file I/O (permissions, partial writes, fs errors).

**Study notes**
- Clear behavioral contract: `Update` must not checkpoint; `UpdateSync` must checkpoint atomically.

