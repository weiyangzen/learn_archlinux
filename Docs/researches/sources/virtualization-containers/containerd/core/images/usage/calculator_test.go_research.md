# Research: sources/virtualization-containers/containerd/core/images/usage/calculator_test.go

Source group: `group-028381-cb693d567a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/images/usage/calculator.go`

**Purpose**
- Implements image disk-usage calculation by walking an image descriptor graph and summing sizes.
- Supports multiple accounting modes: manifest-declared sizes, content-store actual sizes, and optional snapshot usage augmentation.

**Important symbols / configuration**
- `usageOptions`:
- `platform`, `manifestLimit`: constrain manifest traversal via platform matching and count limits.
- `manifestOnly`: if true, trust manifest-reported sizes instead of requiring content existence.
- `snapshots`: optional resolver `func(name string) snapshots.Snapshotter` to include snapshot usage from content labels.
- `Opt` and option constructors:
- `WithManifestLimit(...)`: enables manifest limiting and sets `mustExist` behavior.
- `WithSnapshotters(...)`: enables snapshot size lookups.
- `WithManifestUsage()`: enables manifest-only accounting.
- `CalculateImageUsage(...)`:
- Builds child handler (`images.ChildrenHandler`), optionally wraps with `images.LimitManifests`.
- Traverses with `images.Dispatch` and semaphore concurrency `3`.
- Uses `atomic.Int64` to safely aggregate usage across concurrent handler execution.

**Dependencies**
- containerd internals: `content`, `images`, `snapshots`, `errdefs`.
- Platform filtering: `github.com/containerd/platforms`.
- OCI descriptors: `ocispec`.
- Concurrency helper: `golang.org/x/sync/semaphore`.

**Integration role**
- Core utility used where containerd needs image space accounting semantics under different policy choices (strict manifest scope, actual content presence, snapshot inclusion).
- Bridges content metadata (`provider.Info`) and snapshot metadata (`containerd.io/gc.ref.snapshot.*` labels).

**Risks / edge behavior**
- Double-counting risk is mitigated by traversal semantics in `images.Dispatch`; correctness depends on dispatch visiting behavior for shared descriptors.
- Missing content handling is mode-dependent:
- default mode may zero missing object size;
- with manifest limit/platform (`mustExist=true`) missing manifests become hard errors.
- Snapshot accounting silently ignores `NotFound`/`InvalidArgument` from snapshotters, potentially under-reporting usage.
- Unknown descriptor sizes (`<0`) are skipped by design.

**Study notes**
- Key policy pivot: `manifestOnly` controls whether existence checks affect size accounting.
- `info.Size > desc.Size` override ensures real stored size can replace unset/invalid manifest size.
- Snapshot inclusion is driven entirely by content labels, not descriptor graph structure.


### `sources/virtualization-containers/containerd/core/images/usage/calculator_test.go`

**Purpose**
- Table-driven validation of usage calculation behavior across common manifest/index scenarios and options.

**Important symbols / configuration**
- Test harness uses `imagetest.ContentCreator` + `ContentSizeCalculator` to generate synthetic image graphs and expected totals.
- Cases cover:
- `"simple"` with `WithManifestUsage()`.
- `"simpleIndex"` default content-based calculation.
- Stripped-layer variants with/without manifest-only mode.
- Platform/manifest limiting case using `WithManifestLimit(platforms.Only(...), 1)` plus `WithManifestUsage()`.
- Explicit TODO for snapshot-inclusive testing.

**Dependencies**
- `images`, `imagetest`, `logtest`, `platforms`, `ocispec`.
- Relies on `imagetest` helpers for deterministic graph generation and expected-size computation.

**Integration role**
- Protects contract of `CalculateImageUsage` option semantics and missing-layer behavior.
- Confirms interaction between platform filtering/manifest limit and resulting usage total.

**Risks / gaps**
- No coverage for `WithSnapshotters` path (noted TODO), so label-driven snapshot accounting and its error handling are unverified here.
- Concurrency aspects (`semaphore`/`atomic`) are indirectly exercised but not stress-tested.
- No explicit assertions for error paths (`NotFound`, strict `mustExist` failure).

**Study notes**
- Good reference for expected policy differences:
- manifest-only totals track descriptor/manifests,
- default totals track content store presence.
- `imagetest.StripLayers(...)` cases show intended behavior when blobs are missing.

