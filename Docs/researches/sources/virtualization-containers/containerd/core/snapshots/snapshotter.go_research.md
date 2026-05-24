# Research: sources/virtualization-containers/containerd/core/snapshots/snapshotter.go

Source group: `group-028413-bbf44feb2a26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/snapshots/snapshotter.go`

### Purpose
Defines the core snapshot abstraction for containerd: snapshot lifecycle model, metadata types, API contracts (`Snapshotter`, `Cleaner`), and option/label helpers used by snapshotter implementations and callers.

### Important Symbols / Configuration
- `Kind` enum: `KindView`, `KindActive`, `KindCommitted` (+ `KindUnknown`), with `ParseKind`, `String`, JSON marshal/unmarshal.
- Key/label constants:
  - `UnpackKeyPrefix`, `UnpackKeyFormat` for unpack transaction keys.
  - Inheritance controls: `inheritedLabelsPrefix`, `labelSnapshotRef`.
  - ID mapping labels: `LabelSnapshotUIDMapping`, `LabelSnapshotGIDMapping`.
- `Info`: snapshot metadata (`Kind`, `Name`, `Parent`, `Labels`, `Created`, `Updated`).
- `Usage`: per-snapshot resource usage (`Inodes`, `Size`) and `Add` combiner.
- `Snapshotter` interface: `Stat`, `Update`, `Usage`, `Mounts`, `Prepare`, `View`, `Commit`, `Remove`, `Walk`, `Close`.
- `Cleaner` interface: deferred async cleanup via `Cleanup(ctx)`.
- `Opt` pattern:
  - `WithLabels` merges labels into `Info.Labels` using `maps.Copy`.
  - `WithParent` sets `Info.Parent`.
  - `FilterInheritedLabels` allows only `containerd.io/snapshot/*` and `containerd.io/snapshot.ref`.

### Dependencies
- Stdlib: `context`, `encoding/json`, `maps`, `strings`, `time`.
- Internal containerd dependency: `github.com/containerd/containerd/v2/core/mount` (mount descriptors returned by snapshot methods).

### Integration Role
- This file is the contract boundary between higher-level container/image workflows and concrete snapshotter backends (overlayfs, btrfs, etc.).
- Extensive doc comments encode expected semantics for layer import, parent chaining, container writable layer creation, and cleanup behavior.
- Label-filtering logic defines what metadata propagates across snapshot operations, affecting GC and runtime behavior.

### Risks / Edge Cases
- `ParseKind` silently maps unknown strings to `KindUnknown`; malformed external JSON may degrade behavior without hard failure.
- `Usage.Add` inode math is explicitly approximate (upper-bound assumption), so consumers should avoid treating inode totals as exact.
- Inheritance filtering is strict; labels outside allowed prefix are dropped, which can surprise callers expecting propagation.
- Interface contract requires correct lifecycle handling (e.g., `Commit` only from active `Prepare`, not `View`); backend violations can cause semantic drift.

### Study Notes
- Treat this file as normative API/semantics documentation for snapshotters.
- Key mental model: active transaction (`Prepare`/`View`) -> optional `Commit` (for `Prepare`) -> `Remove`/`Close`; parent must be committed snapshot.
- For debugging metadata propagation, start with `FilterInheritedLabels` and `WithLabels` behavior.

