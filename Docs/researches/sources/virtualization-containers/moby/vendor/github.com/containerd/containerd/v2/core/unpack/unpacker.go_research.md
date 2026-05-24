# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/unpack/unpacker.go

Source group: `group-033168-6b2a4f528be1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/unpack/unpacker.go`

**Purpose**
- Implements containerd image unpack orchestration around an `images.Handler`.
- Separates manifest traversal from layer/config handling, then asynchronously unpacks layers into snapshots when config is reached.
- Supports deduplication locks, fetch/apply concurrency limits, and optional parallel unpack mode (when snapshotter can rebase).

**Important symbols and configuration**
- `type Platform`: per-platform unpack config (`Platform` matcher, `Snapshotter`, `Applier`, media-type overrides, capabilities).
- `NewUnpacker(...)`: validates config and initializes errgroup-backed async workflow.
- `Unpack(h images.Handler) images.Handler`: wrapper handler that:
  - splits manifest children into layers vs non-layers,
  - stores layer list keyed by config digest,
  - starts `u.unpack(...)` when config descriptor is encountered.
- `unpack(...)`: core logic:
  - reads image config blob (`content.ReadBlob` + JSON parse),
  - validates `len(layers) == len(diffIDs)`,
  - selects first matching `Platform`,
  - prepares/commits snapshots per chainID,
  - applies diffs and verifies `diff.Digest == diffID`,
  - writes labels:
    - layer blob `containerd.io/uncompressed`,
    - config blob `containerd.io/gc.ref.snapshot.<snapshotter>`.
- `fetch(...)`: prefetches layer descriptors via handler with concurrency limiter; optional per-layer completion channels.
- `WithUnpackPlatform`, `WithLimiter`, `WithUnpackLimiter`, `WithDuplicationSuppressor`: main behavior knobs.
- Parallel mode gate: `supportParallel(...)` requires `unpackLimiter != nil` and snapshotter capability `"rebase"`.

**Dependencies**
- containerd core: `content`, `images`, `snapshots`, `diff`, `mount`.
- OCI/image libs: `ocispec`, `identity` (chain IDs), `digest`, `platforms`.
- infra/util: `errgroup`, `kmutex` (default noop lock), `cleanup`, `tracing`, `labels`, `errdefs`, logging.

**Integration role**
- Sits in image pull/handler pipeline as a decorator: existing handlers continue walking descriptors while unpack work runs in background goroutines.
- Coordinates dedupe at two levels:
  - blob-level (`blob://<digest>`) for descriptor handling,
  - snapshot chain-level (`sn://<snapshotter>/<chainID>`) for extraction/commit.
- Bridges fetch and apply phases to minimize stall: starts fetch stream from first unpacked layer, then waits per-layer readiness.

**Risks / edge cases**
- Platform selection is first-match only (`TODO` notes multi-unpack not supported).
- Config/layer association depends on manifest children ordering and in-memory map keyed by config digest.
- Parallel path is conditional and includes overlayfs workaround (`bindToOverlay`) marked temporary; behavior may shift when upstream fix lands.
- Retry loop on `sn.Prepare` handles races, but repeated `AlreadyExists`/missing `Stat` can still fail after 3 attempts.
- Any failure in parallel mode aggregates with `errors.Join`; partial prepared snapshots rely on abort cleanup.
- `uniquePart()` ignores `rand.Read` failures (reduced uniqueness, low but nonzero collision risk).

**Study notes**
- Read alongside snapshotter capability docs (`rebase`) and overlayfs issue references (`#13030`, `#13053`) to understand parallel constraints.
- Trace flow in three phases:
  1. `Unpack` handler classification/scheduling,
  2. `fetch` preloading through handler recursion,
  3. `unpack` top-half (prepare/apply) + bottom-half (commit/label).
- Key correctness invariants:
  - `diffIDs` count matches layer count,
  - computed apply digest matches expected `diffID`,
  - chainID labels are written for GC reachability.

