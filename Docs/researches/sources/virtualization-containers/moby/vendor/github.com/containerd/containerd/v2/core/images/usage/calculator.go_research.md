# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/usage/calculator.go

Source group: `group-033145-5b674de51d00`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/images/usage/calculator.go`

### Purpose
Implements image disk-usage calculation for containerd image metadata/content graphs.  
`CalculateImageUsage` walks an image’s OCI descriptor tree and sums usage from:
- content blob sizes (manifest/config/layers),
- optionally snapshot usage referenced via content labels.

### Important symbols and configuration
- `type usageOptions`
  - `platform platforms.MatchComparer`: platform matcher used when limiting manifests.
  - `manifestLimit int`: max manifests to walk when platform filtering is enabled.
  - `manifestOnly bool`: use descriptor/manifest-reported size semantics rather than requiring content-store presence.
  - `snapshots func(name string) snapshots.Snapshotter`: snapshotter lookup callback.
- `type Opt func(*usageOptions) error`: functional options pattern.
- `WithManifestLimit(platform, i)`:
  - Enables `images.LimitManifests(...)`.
  - Sets `mustExist = true` in main flow (missing manifests become hard errors).
- `WithSnapshotters(f)`:
  - Enables snapshot-size augmentation from labels matching `containerd.io/gc.ref.snapshot.<snapshotter>`.
- `WithManifestUsage()`:
  - Keeps counting based on manifest descriptors; missing blobs are not automatically zeroed unless logic requires.
- `CalculateImageUsage(...)` core behavior:
  - Builds child handler via `images.ChildrenHandler(provider)`.
  - Wraps with `images.LimitManifests` if platform filter is set.
  - Uses `images.Dispatch` with concurrency semaphore weight `3`.
  - Accumulates total in `atomic.Int64`.

### Dependencies
- Internal containerd APIs:
  - `content.InfoReaderProvider` for blob metadata lookup (`Info`).
  - `images` package for graph traversal/dispatch and manifest limiting.
  - `snapshots.Snapshotter` for `Usage`.
  - `errdefs` for typed error handling (`NotFound`, `InvalidArgument`).
- External:
  - `platforms` matcher (platform selection behavior).
  - OCI descriptor type `ocispec.Descriptor`.
  - `semaphore` for bounded concurrent traversal.
  - `strings` for snapshot-label prefix checks.

### Integration role
This is a utility in containerd’s image accounting path, likely used by higher-level commands/APIs that report image usage. In Moby’s vendored tree, it contributes to storage-reporting correctness while respecting platform selection and optional snapshot accounting.

### Risks / edge cases
- Potential double counting if shared blobs are traversed multiple times and dispatch path doesn’t dedupe globally (depends on `images.Dispatch` behavior outside this file).
- Snapshot usage can be undercounted if:
  - snapshotter callback returns `nil`,
  - labels are absent/malformed,
  - snapshot usage returns `NotFound`/`InvalidArgument` (intentionally ignored).
- `manifestOnly` semantics can diverge from actual on-disk state, especially with missing content.
- Descriptor size fallback logic (`info.Size > desc.Size`) means stale/unknown descriptor sizes are corrected upward only.
- When platform filter is set, missing required manifests cause hard failure (`mustExist=true`), changing tolerance behavior.

### Study notes
- Track interplay between:
  - `WithManifestLimit` + `mustExist`,
  - `WithManifestUsage` and missing-content handling.
- Follow `images.Dispatch`, `ChildrenHandler`, and `LimitManifests` implementations to confirm dedupe and traversal order guarantees.
- Snapshot label contract is string-prefix based; review producer side of `containerd.io/gc.ref.snapshot.*` labels for accuracy and coverage.

