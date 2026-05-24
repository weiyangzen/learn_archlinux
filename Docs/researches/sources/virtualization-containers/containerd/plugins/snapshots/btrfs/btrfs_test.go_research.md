# Research: sources/virtualization-containers/containerd/plugins/snapshots/btrfs/btrfs_test.go

Source group: `group-028607-065af8e037ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/plugins/snapshots/btrfs/btrfs.go`

**Purpose**
- Implements containerd’s Btrfs-backed `snapshots.Snapshotter`.
- Manages snapshot metadata (`metadata.db`) plus Btrfs subvolumes under `root/{active,view,snapshots}`.

**Important symbols / configuration**
- Build constraints: `linux && !no_btrfs && cgo`.
- `type snapshotter`: fields `device`, `root`, `ms *storage.MetaStore`.
- `NewSnapshotter(root)`: validates/creates root, enforces `0700`, verifies mount FSType is `btrfs`, initializes dirs + metastore.
- Snapshot lifecycle methods:
  - Query/update: `Stat`, `Update`, `Walk`, `Usage`.
  - Create: `Prepare` (active), `View` (readonly), both via `makeSnapshot`.
  - Mount recovery: `Mounts`.
  - Finalize: `Commit`.
  - Delete/cleanup: `Remove`.
  - Shutdown: `Close`.

**Dependencies**
- Btrfs ops: `github.com/containerd/btrfs/v2` (`SubvolCreate`, `SubvolSnapshot`, `SubvolDelete`, `SubvolID`).
- Metadata transactions: `core/snapshots/storage` with `MetaStore`.
- Mount model: `core/mount`.
- Disk accounting: `github.com/containerd/continuity/fs` (`DiskUsage`, `DiffUsage`).
- Plugin skip signaling: `github.com/containerd/plugin` (`ErrSkipPlugin`).
- Logging: `github.com/containerd/log`.

**Integration role**
- Adapter between containerd snapshot API and Btrfs subvolume primitives.
- Uses metastore transactions to coordinate snapshot state with filesystem actions.
- Returns Btrfs mounts by `subvolid=` against the detected backing `device`.

**Risks / edge cases**
- Metadata + filesystem operations are not fully atomic; rollback paths attempt cleanup but can leave residual subvolumes.
- `Remove` uses snapshot-copy-delete-restore logic; restore may fail and require manual intervention (explicitly logged).
- `Usage` for active snapshots depends on on-disk scan/diff and can fail unexpectedly on FS state issues.
- Requires root directory to actually be a Btrfs mount; otherwise plugin is skipped.

**Study notes**
- Path convention is semantic: `active` (rw work), `view` (ro views), `snapshots` (committed lineage).
- Mount options intentionally use `subvolid` (UUID note in code says UUIDs can be unreliable if missing).
- `Commit` snapshots active subvolume into committed readonly subvolume, then best-effort deletes source active subvolume.

---

### `sources/virtualization-containers/containerd/plugins/snapshots/btrfs/btrfs_test.go`

**Purpose**
- Validates Btrfs snapshotter behavior via containerd snapshotter conformance suite and targeted mount/content tests.

**Important symbols / configuration**
- Build constraints: `linux && !no_btrfs && cgo`.
- `boltSnapshotter(t)`: test factory creating a loopback-backed Btrfs filesystem, mounting it, then constructing `NewSnapshotter`.
- Environment guards:
  - `mkfs.btrfs` must exist.
  - `/proc/modules` should include `btrfs`.
  - `testutil.RequiresRoot(t)` for privileged ops.
- Retry logic: up to 5 attempts to create snapshotter if `plugin.ErrSkipPlugin` occurs.

**Dependencies**
- System tools: `mkfs.btrfs`, `mount`.
- Kernel/syscalls: `golang.org/x/sys/unix` (`Sync`, `Unmount`).
- Loopback helper: `continuity/testutil/loopback`.
- Snapshot API tests: `core/snapshots/testsuite`.
- Mount helpers: `core/mount`, `pkg/testutil`.

**Integration role**
- `TestBtrfs`: runs full snapshotter suite against this backend.
- `TestBtrfsMounts`: checks mount type/options (`btrfs`, `subvolid=`), write/commit/prepare lineage, and parent-child content visibility.

**Risks / edge cases**
- Test fragility depends on host kernel/tooling and root privileges.
- Loopback sizing workaround for page sizes >4KB indicates mkfs/mount sensitivity.
- Retries hide transient initialization races but may still fail nondeterministically on constrained CI hosts.

**Study notes**
- The tests exercise real filesystem semantics (not mocks), so they validate integration boundaries better than unit-only checks.
- Cleanup sequence (`snapshotter.Close`, unmount, loopback close) is critical to avoid leaked mounts/devices.

