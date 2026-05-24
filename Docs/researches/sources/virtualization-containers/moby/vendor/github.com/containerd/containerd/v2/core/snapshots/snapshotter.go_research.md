# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/snapshots/snapshotter.go

Source group: `group-033161-0fbdc2a8caae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/snapshots/snapshotter.go`

### Purpose
Defines the core snapshot abstraction contract used by containerd: snapshot metadata types, lifecycle semantics, labels/options helpers, and the `Snapshotter`/`Cleaner` interfaces that backend implementations must satisfy.

### Important Symbols / Configuration
- `Kind` (`KindView`, `KindActive`, `KindCommitted`)  
  Encodes snapshot state; supports string parsing and JSON marshal/unmarshal.
- `Info`  
  Snapshot metadata (`Kind`, `Name`, `Parent`, `Labels`, `Created`, `Updated`).
- `Usage` + `Add`  
  Resource accounting (`Size`, `Inodes`) excluding parent usage.
- Key label constants:
  - `inheritedLabelsPrefix = "containerd.io/snapshot/"`
  - `labelSnapshotRef = "containerd.io/snapshot.ref"`
  - `LabelSnapshotUIDMapping`, `LabelSnapshotGIDMapping`
- Unpack key constants:
  - `UnpackKeyPrefix = "extract"`
  - `UnpackKeyFormat = "extract-%s %s"`
- `Snapshotter` interface methods:
  - Metadata: `Stat`, `Update`, `Walk`
  - Data/usage: `Usage`, `Mounts`
  - Lifecycle: `Prepare`, `View`, `Commit`, `Remove`, `Close`
- `Cleaner` interface: `Cleanup(ctx)` for deferred/asynchronous cleanup.
- Option pattern:
  - `Opt func(*Info) error`
  - `WithLabels`, `WithParent`
  - `FilterInheritedLabels` enforces inheritance rules.

### Dependencies
- Standard library: `context`, `encoding/json`, `strings`, `time`
- Internal containerd package: `github.com/containerd/containerd/v2/core/mount` (`[]mount.Mount` in mount-returning APIs)

### Integration Role
This file is the canonical contract between:
- Higher-level container/image workflows (unpack layers, create rw rootfs, commit layers, remove temp snapshots), and
- Concrete snapshotter backends (overlayfs, btrfs, zfs, remote, etc.).

The long interface doc blocks define expected lifecycle behavior and naming semantics (`key` for active, `name` for committed, `parent` committed-only), guiding consistent behavior across backends and callers.

### Risks / Edge Cases
- `ParseKind` maps unknown strings to `KindUnknown` silently; bad input may degrade behavior without hard failure.
- `Usage.Add` inode math is explicitly approximate (upper-bound assumption).
- Label inheritance is strict; non-`containerd.io/snapshot/*` labels are dropped unless exactly `containerd.io/snapshot.ref`.
- `Prepare`/`View` key reuse must fail; callers need unique transaction keys.
- `Commit` invalid on `View`-created keys by contract.
- `Remove` requires children removed first; incorrect deletion order causes failures.
- `Usage` on active snapshots may be expensive; callers should expect variable latency and rely on context cancellation.

### Study Notes
- Treat this file as API specification, not implementation.
- Focus on lifecycle invariants: `Prepare/View -> Mounts -> Commit or Remove`.
- Track label behavior carefully during unpack/commit pipelines, especially GC/root labels and inherited snapshot labels.
- When reviewing snapshotter implementations, verify they honor these contracts (kind transitions, parent constraints, cleanup guarantees).

