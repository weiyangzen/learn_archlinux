# Research: sources/virtualization-containers/containerd/pkg/rootfs/apply.go

Source group: `group-028543-45a4dcab7065`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/pkg/rootfs/apply.go`

### Purpose
Implements rootfs layer unpack/apply flow onto a snapshotter, producing OCI chain IDs and ensuring layer snapshots exist (creating them when missing).

### Important symbols and behavior
- `type Layer`:
  - `Diff` = uncompressed layer descriptor (diffID expectation).
  - `Blob` = transport blob descriptor (may be compressed).
- `ApplyLayers` / `ApplyLayersWithOpts`:
  - Computes full chain digest list from `layers[i].Diff.Digest`.
  - Uses `identity.ChainID(chain)` as canonical snapshot key.
  - Fast-path: `sn.Stat(topChainID)`; if present, assumes already unpacked.
  - On missing top layer, calls recursive `applyLayers(...)`.
- `ApplyLayer` / `ApplyLayerWithOpts`:
  - Applies one layer on top of an existing digest chain.
  - Returns `(applied bool, err)` to distinguish “already existed” vs “newly applied”.
- `applyLayers(...)` (core):
  - Prepares extraction snapshot with temporary key using `snapshots.UnpackKeyFormat`, `uniquePart()`, and target chainID.
  - If parent missing and multiple layers passed, recursively applies lower layers first.
  - Applies blob via `a.Apply(...)`, validates returned diff digest equals expected `layer.Diff.Digest`.
  - Commits prepared snapshot to final chainID via `sn.Commit(...)`.
  - Deferred cleanup removes temp snapshot on failures.
- `uniquePart()`:
  - Generates key entropy from current nanoseconds + 3 random bytes (base64 URL-encoded).

### Dependencies
- containerd core:
  - `core/snapshots` for prepare/view/stat/commit/remove lifecycle.
  - `core/diff` for layer application.
  - `core/mount` mount wiring.
- OCI:
  - `go-digest`, `image-spec/identity` (`ChainID`), descriptor types.
- infra:
  - `errdefs` for not-found/already-exists handling.
  - `log` for cleanup diagnostics.

### Integration role
Sits in image unpack/rootfs assembly path: bridges OCI layer metadata and snapshotter state, ensuring deterministic layer-chain materialization keyed by ChainID.

### Risks / edge cases
- Concurrency race windows:
  - Multiple unpackers may contend; handled partly via `AlreadyExists` retries and caller retry semantics.
- Recursive behavior:
  - Deep layer stacks recurse; typical image depth is manageable but still stack-based.
- `uniquePart()` entropy:
  - Short random suffix; collisions unlikely but possible under extreme contention.
- Cleanup best-effort:
  - Temp snapshot removal failures only logged; leaked temp keys possible.

### Study notes
- ChainID derivation is from diffIDs, not blob digest.
- Digest verification (`a.Apply` output vs expected `Diff.Digest`) is a key integrity gate.
- The “stat top only” optimization relies on prepare-time parent existence checks for lower layers.

---

## `sources/virtualization-containers/containerd/pkg/rootfs/diff.go`

### Purpose
Creates a filesystem layer diff descriptor for a snapshot relative to its parent snapshot.

### Important symbols and behavior
- `CreateDiff(ctx, snapshotID, sn, d, opts...)`:
  - `sn.Stat(snapshotID)` to get snapshot metadata and parent.
  - Creates lower (parent) read-only view: `sn.View(lowerKey, info.Parent)`.
  - Determines upper mounts:
    - If `KindActive`: use `sn.Mounts(snapshotID)` directly.
    - Else: create read-only view of snapshot via `sn.View(upperKey, snapshotID)`.
  - Runs `d.Compare(ctx, lower, upper, opts...)` and returns OCI descriptor.
- Uses `cleanup.Do(...)` defers to remove temporary view snapshots.

### Dependencies
- containerd:
  - `core/snapshots` for stat/view/mounts/remove.
  - `core/diff` comparer interface.
  - `core/mount` mount list type.
  - `internal/cleanup` for deferred cleanup wrappers.
- OCI descriptor type (`ocispec.Descriptor`).

### Integration role
Provides export-side counterpart to apply logic: computes layer artifact metadata from snapshot filesystem state, suitable for content store / image build pipelines.

### Risks / edge cases
- Requires valid parent (`info.Parent`) for lower view; root/base snapshots without parent may fail depending on snapshotter semantics.
- Cleanup errors from `sn.Remove` are not surfaced (best-effort).
- Active snapshot diffs rely on live mounts; concurrent writes could affect determinism depending on caller coordination.

### Study notes
- Active vs non-active handling avoids unnecessary temporary upper view for active snapshots.
- Temporary view keys use `uniquePart()` from same package, so naming uniqueness strategy is shared with unpack logic.

