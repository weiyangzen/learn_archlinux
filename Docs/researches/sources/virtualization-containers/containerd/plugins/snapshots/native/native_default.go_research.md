# Research: sources/virtualization-containers/containerd/plugins/snapshots/native/native_default.go

Source group: `group-028616-ff09fcc4a799`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/snapshots/native/native.go`
- **Purpose**: Implements containerd’s `native` snapshotter (`snapshots.Snapshotter`) using plain filesystem directory copies (no CoW/overlay backend). Metadata is tracked in a BoltDB-backed metastore (`metadata.db`), while snapshot contents live under `root/snapshots/`.
- **Important symbols/configuration**:
  - `type snapshotter { root string; ms *storage.MetaStore }`
  - `NewSnapshotter(root)` creates root dirs and metastore.
  - Snapshot lifecycle methods: `Prepare`, `View`, `Mounts`, `Commit`, `Remove`, `Stat`, `Update`, `Usage`, `Walk`, `Close`.
  - `createSnapshot(...)` is the core path:
    - creates temp dir (`new-*`) for active or parentless snapshot,
    - copies parent directory with `fs.CopyDir` when needed,
    - registers metadata via `storage.CreateSnapshot`,
    - renames temp dir to final snapshot ID path.
  - `mounts(s storage.Snapshot)` chooses source path and mount flags (`ro` for view, `rw` otherwise), using `mountType`/`defaultMountOptions` from OS-specific files.
- **Dependencies**:
  - containerd core: `mount`, `snapshots`, `snapshots/storage`
  - continuity: `fs` (`DiskUsage`, `CopyDir`)
  - stdlib: `os`, `filepath`, `context`, `fmt`
  - logging: `github.com/containerd/log`
- **Integration role**: Plugin-side implementation of the snapshot API used by containerd image unpack/runtime flows where layers are materialized by full directory copies; acts as a simple, portable backend.
- **Risks / edge cases**:
  - Performance/storage overhead: deep copies per snapshot (slow and space-heavy vs CoW snapshotters).
  - `Remove` does metadata transaction + filesystem rename/delete; failures can leave `rm-*` leftovers or temporary on-disk inconsistency (explicitly logged).
  - XAttr copy errors are suppressed via handler (notably `security.*`), which avoids hard-failures but may silently omit attrs.
  - `Usage` recalculates disk usage only for active snapshots; committed usage comes from stored metadata at commit time.
- **Study notes**:
  - Good reference implementation for snapshotter transaction boundaries and failure compensation.
  - Observe two-phase-ish cleanup patterns: rename-first removal and deferred cleanup on create failures.
  - Check `storage` package behavior to fully understand ID/key/parent resolution semantics.

### `sources/virtualization-containers/containerd/plugins/snapshots/native/native_default.go`
- **Purpose**: Non-FreeBSD mount configuration for native snapshotter.
- **Important symbols/configuration**:
  - Build tag: `//go:build !freebsd`
  - `mountType = "bind"`
  - `defaultMountOptions = []string{"rbind"}`
- **Dependencies**: Consumed by `mounts(...)` in `native.go`.
- **Integration role**: Selects Linux/other default mount strategy using bind mounts for snapshot exposure.
- **Risks**:
  - Behavior depends on bind mount semantics and runtime privileges.
- **Study notes**:
  - This file is pure platform wiring; functional behavior comes from shared logic in `native.go`.

### `sources/virtualization-containers/containerd/plugins/snapshots/native/native_freebsd.go`
- **Purpose**: FreeBSD-specific mount configuration for native snapshotter.
- **Important symbols/configuration**:
  - `mountType = "nullfs"`
  - `defaultMountOptions = []string{}`
- **Dependencies**: Used by `mounts(...)` in `native.go`.
- **Integration role**: Adapts the same snapshot logic to FreeBSD mount mechanics.
- **Risks**:
  - Divergent mount semantics vs bind mounts may affect operational behavior/perf expectations across OSes.
- **Study notes**:
  - Keep in mind platform-specific mount type when debugging mount failures in cross-OS deployments.

### `sources/virtualization-containers/containerd/plugins/snapshots/native/native_test.go`
- **Purpose**: Wires native snapshotter into containerd’s generic snapshotter conformance suite.
- **Important symbols/configuration**:
  - `newSnapshotter(...)` adapter returning `(snapshotter, cleanup, error)`.
  - `TestNative`:
    - skips Windows (`not implemented`),
    - requires root (`testutil.RequiresRoot`),
    - runs `testsuite.SnapshotterSuite(t, "Native", newSnapshotter)`.
- **Dependencies**:
  - `core/snapshots/testsuite` for standardized API behavior tests.
  - `pkg/testutil` for environment gating.
- **Integration role**: Ensures this backend satisfies expected snapshotter contracts shared by containerd plugins.
- **Risks**:
  - Root-only and OS-dependent test execution can reduce CI coverage in unprivileged or Windows environments.
- **Study notes**:
  - Main behavior validation is delegated to shared testsuite; backend-specific corner cases (copy/xattr/remove cleanup) may need targeted tests beyond this file.

