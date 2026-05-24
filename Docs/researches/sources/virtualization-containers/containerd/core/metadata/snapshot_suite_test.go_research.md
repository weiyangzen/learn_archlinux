# Research: sources/virtualization-containers/containerd/core/metadata/snapshot_suite_test.go

Source group: `group-028387-810dc953208c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/metadata/sandbox_test.go`

- **Purpose:** Unit tests for metadata `SandboxStore` CRUD and filtering behavior (`Create`, duplicate create, partial `Update`, invalid `Get`, `List` with/without filter, `Delete`).
- **Important symbols/configuration:** `api.Sandbox` test fixtures include `ID`, `Labels`, protobuf `Spec`, `Extensions` (`typeurl.Any`), `Runtime`, `Sandboxer`; update field paths like `labels.lbl1`, `extensions.ext1`, `spec`; helper `assertEqualInstances` uses `cmp.Diff` with custom comparers (`compareNil`, `compareAny`, `ignoreTime`).
- **Dependencies:** `testDB`, `NewSandboxStore`, `errdefs` error classifiers, `google/go-cmp`, protobuf `types.Any`, `typeurl`.
- **Integration role:** Verifies metadata-layer contract and error mapping expected by callers (especially `AlreadyExists`/`NotFound`) and validates fieldpath update semantics for API compatibility.
- **Risks:** List test compares order (`out[i]` vs `in[i]`), so behavior may depend on store ordering guarantees; tests cover happy paths and selected failures but not broader malformed field paths/invalid extension payload cases.
- **Study notes:** Good entry point for expected sandbox API behavior before reading implementation; fieldpath-based updates are key for patch-like semantics.

---

## `sources/virtualization-containers/containerd/core/metadata/snapshot.go`

- **Purpose:** Core metadata snapshotter wrapper that namespaces snapshot keys, stores metadata in BoltDB, coordinates with backend snapshotter, enforces leases/label rules, publishes events, and performs garbage collection.
- **Important symbols/configuration:**  
  `snapshotter` struct (`Snapshotter`, `name`, `db`, RW lock); constants `inheritedLabelsPrefix`, `labelSnapshotRef`; key mapping helpers `createKey`, `getKey`, `resolveKey`; major operations `Stat`, `Update`, `Prepare`, `View`, `Commit`, `Remove`, `Walk`, `garbageCollect`; `overlayInfo` merges backend + metadata; `validateSnapshot` enforces label validity.
- **Dependencies:** `bbolt` buckets/transactions, `boltutil` (timestamps/labels), `snapshots` interfaces/options/filters, `namespaces.NamespaceRequired`, `labels.Validate`, `errdefs`, event types (`SnapshotPrepare`, `SnapshotCommit`, `SnapshotRemove`), `log`.
- **Integration role:** Acts as consistency bridge between containerd metadata DB and concrete snapshot backends. It translates user keys to backend keys, preserves namespace isolation, manages parent/child topology, and syncs inherited labels to backend while keeping full labels in metadata.
- **Risks:**  
  Transaction does backend calls in critical sections (explicitly noted), so slow/unreliable backends can increase lock contention and partial-failure windows; commit/create paths contain complex rollback/error-propagation (`rerr`, cleanup remove) where backend/DB divergence is possible; `Walk` is batched but still may observe backend-not-found entries and skip silently.
- **Study notes:**  
  Focus on `createSnapshot` and `Commit` first; they encode most consistency semantics (target ref dedup, parent matching, lease handling, rollback strategy). Then review `garbageCollect` tree walk/prune to understand lifecycle cleanup boundaries.

---

## `sources/virtualization-containers/containerd/core/metadata/snapshot_suite_test.go`

- **Purpose:** Runs containerd snapshotter conformance suite against metadata snapshotter wrapper over native backend.
- **Important symbols/configuration:** `newTestSnapshotter` creates native snapshotter root + Bolt metadata DB, then `metadata.NewDB(...).Snapshotter("native")`; `TestMetadata` skips Windows and requires root.
- **Dependencies:** `testsuite.SnapshotterSuite`, `plugins/snapshots/native`, `testutil.RequiresRoot`, `bbolt`.
- **Integration role:** Broad regression safety net ensuring metadata snapshotter still satisfies standard snapshotter contract under real backend behavior.
- **Risks:** Requires root + mount capability, so CI/environment constraints can reduce coverage if not run; uses native snapshotter only (other backends may differ).
- **Study notes:** Use this as compatibility baseline; failures here usually indicate API/behavior regressions, not just metadata-internal edge cases.

---

## `sources/virtualization-containers/containerd/core/metadata/snapshot_test.go`

- **Purpose:** Targeted tests for metadata snapshot reference/lease semantics and helper behavior, using an in-memory fake snapshotter (`tmpSnapshotter`).
- **Important symbols/configuration:**  
  `snapshotLease` helper builds lease context and checks resource linkage; `TestSnapshotterWithRef` exercises `containerd.io/snapshot.ref` cross-namespace dedup + parent matching + lease side effects; `TestFilterInheritedLabels` validates inherited-label filtering expectations; `tmpSnapshotter` simulates backend behaviors (`Prepare/View/Commit/Remove/Walk`).
- **Dependencies:** metadata `DB`, lease manager APIs, namespaces, snapshot filters, errdefs.
- **Integration role:** Validates subtle metadata orchestration logic that conformance suite may not isolate, especially interactions among namespace mapping, target refs, and lease bookkeeping.
- **Risks:** Fake backend is simplified (no real mounts/storage), so it may not expose backend timing or ordering issues; some assertions rely on specific duplicate-handling design choices noted in code comments.
- **Study notes:** This file documents intended behavior around `labelSnapshotRef` better than implementation comments alone; useful for understanding why certain duplicate cases intentionally do not return `ErrAlreadyExists` at commit time.

