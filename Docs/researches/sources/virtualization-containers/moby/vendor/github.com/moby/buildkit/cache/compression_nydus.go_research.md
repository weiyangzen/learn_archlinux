# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/compression_nydus.go

Source group: `group-033533-12a6378495f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/blobs.go`

- **Purpose**: Core blob lifecycle for cache refs: compute layer blobs, persist blob metadata, compute `chainID/blobChainID`, and enforce/convert compression variants.
- **Important symbols/config**:
  - `computeBlobChain` / `(*immutableRef).computeBlobChain`: recursively ensures blobs exist for layer/merge/diff ref graphs.
  - `ErrNoBlobs`: returned when `createIfNeeded=false` and blob is missing.
  - `setBlob`, `computeChainMetadata`: persist digest/mediaType/diffID/chain indexes into metadata.
  - `ensureCompression`: creates or links required compression variant (`comp.Force` path).
  - `commitOverlayBD`: overlaybd-specific commit path with custom labels.
  - `BUILDKIT_DEBUG_FORCE_OVERLAY_DIFF`: debug override for differ choice.
- **Dependencies**:
  - containerd content/diff/leases/mount APIs, BuildKit `compression`, `converter`, `leaseutil`, `flightcontrol`, `winlayers`.
  - overlaybd accelerators (`accelerated-container-image` labels/utils).
- **Integration role**:
  - Called before producing export remotes so descriptors are complete and addressable.
  - Bridges snapshot diffs -> content blobs -> metadata indexes used by lookup/reuse.
- **Risks**:
  - Lease is mandatory; missing lease fails hard.
  - Differ selection is snapshotter/platform-sensitive; fallback behavior can mask performance regressions.
  - OverlayBD path assumes expected snapshot labels and commit file presence.
  - Concurrent blob computation relies on `flightcontrol.Group`; key collisions or wrong keying would cause subtle reuse bugs.
- **Study notes**:
  - Diff refs may reuse upper blob (filter-based inclusion), so chain semantics are not always “all ancestors”.
  - `LabelUncompressed` is critical for `diffID` recovery and later chain construction.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/blobs_linux.go`

- **Purpose**: Linux-only fast path to compute diffs directly from overlay upperdir.
- **Important symbols/config**:
  - `tryComputeOverlayBlob`: detects overlay mounts (`overlay.GetUpperdir`), writes tar diff via `overlay.WriteUpperdir`, optionally compresses in-stream, commits to content store.
  - Sets/fixes `containerd.io/uncompressed` label if missing.
- **Dependencies**:
  - containerd content store, BuildKit overlay/compression utilities, `errdefs` for `AlreadyExists`.
- **Integration role**:
  - Preferred by `blobs.go` when overlay diff is enabled; avoids generic differ overhead.
- **Risks**:
  - Abort/close cleanup is delicate; errors before commit must not leak ingests.
  - Label repair path assumes computed uncompressed digest is available.
- **Study notes**:
  - Returns `(ok=false, err=nil)` for non-overlay mounts to trigger caller fallback.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/blobs_nolinux.go`

- **Purpose**: Non-Linux stub for overlay-based differ.
- **Important symbols/config**:
  - `tryComputeOverlayBlob` always returns unsupported error.
- **Dependencies**:
  - Minimal; keeps API parity across build tags.
- **Integration role**:
  - Ensures platform-specific compile behavior while preserving shared call sites.
- **Risks**:
  - Return shape (`ok=true` with error) is easy to misread; caller logic must treat error path correctly.
- **Study notes**:
  - Overlay optimization is effectively Linux-only by design.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/compression_nydus.go`

- **Purpose**: Nydus build-tag path to merge per-layer nydus bootstraps into one bootstrap layer descriptor.
- **Important symbols/config**:
  - `init`: extends `additionalAnnotations` with nydus annotation keys.
  - `MergeNydus`: gets chain blobs in target compression, extracts/merges bootstraps, writes merged `tar.gz` bootstrap, returns descriptor with bootstrap marker annotation.
- **Dependencies**:
  - `containerd/nydus-snapshotter/pkg/converter`, containerd content APIs, gzip.
- **Integration role**:
  - Produces extra exportable artifact for nydus-formatted layers.
- **Risks**:
  - Pipe/goroutine merge path can fail asynchronously; error propagation depends on `CloseWithError`.
  - Assumes every layer has resolvable compressed blob variant.
- **Study notes**:
  - Bootstrap layer is intentionally small and separate from data blobs.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/filelist.go`

- **Purpose**: Derive and cache sorted list of changed file paths from a ref’s layer tar stream.
- **Important symbols/config**:
  - `FileList`: memoized via `gFileList` and external metadata key `filelist`.
  - Reads descriptor from content store, decompresses stream, iterates tar headers, stores JSON list.
- **Dependencies**:
  - containerd archive decompression, tar reader.
- **Integration role**:
  - Lightweight introspection API for changed paths per cache record.
- **Risks**:
  - Requires local blob availability (`ensureLocalContentBlob`) for lazy refs; can trigger remote pulls.
  - Uses tar header names directly (AUFS whiteout semantics), consumers must interpret correctly.
- **Study notes**:
  - Returns empty list if no blob is associated, not an error.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/manager.go`

- **Purpose**: Main cache manager orchestration: ref creation/get, metadata hydration, merge/diff ref construction, prune and disk usage.
- **Important symbols/config**:
  - `ManagerOpt` / `cacheManager`: wiring of snapshotter/content/leases/differ/applier/store.
  - `GetByBlob`: dedupe/reuse by `blobChainID` then `chainID`, creates blob-only records if needed.
  - `New`, `Get`, `GetMutable`, `Merge`, `Diff`, `createMergeRef`, `createDiffRef`: primary ref graph constructors.
  - `Prune`, `DiskUsage`, `sortDeleteRecords`, `calculateKeepBytes`: GC policy and reporting.
  - `RefOption` family (`WithDescription`, `WithRecordType`, `WithImageRef`, etc.).
- **Dependencies**:
  - containerd snapshots/content/leases/filters/gc, BuildKit metadata/client/session/snapshot/progress utilities.
- **Integration role**:
  - Central control plane coordinating metadata, content, snapshots, and lease ownership.
- **Risks**:
  - Heavy lock choreography (`cm.mu`, per-record `mu`, prune lock) is correctness-critical.
  - Crash-recovery paths rely on metadata flags (`deleted`, `committed`, `equalMutable`) being consistent.
  - Prune heuristics can be surprising under combined `reserved/maxUsed/minFree` constraints.
- **Study notes**:
  - Contains compatibility kludge for historical merge/diff `committed` bug.
  - `GetByBlob` can return `NeedsRemoteProviderError` for lazy content without handlers.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/metadata.go`

- **Purpose**: Typed wrapper over metadata storage keys/indices and commit queueing.
- **Important symbols/config**:
  - Key constants for lifecycle/state (`cache.parent`, `cache.blob`, `cache.chainID`, `snapshot.committed`, etc.).
  - Index prefixes: `blobchainid:` and `chainid:`.
  - `cacheMetadata` getters/queue/setters, `updateLastUsed`, `appendStringSlice`, `ClearValueAndIndex`.
- **Dependencies**:
  - BuildKit `metadata` store, bbolt transaction mechanics.
- **Integration role**:
  - Persistence layer used by manager/refs/blob code for identity, ancestry, size, GC and lookup indexes.
- **Risks**:
  - Partial queue/commit ordering bugs could corrupt indexability or reuse.
  - Time/usage fields are best-effort; unmarshal errors silently degrade to zero values.
- **Study notes**:
  - Snapshot ID fallback to record ID preserves compatibility with older cache records.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/opts.go`

- **Purpose**: Option-carrier types for lazy descriptor resolution and unlazy session propagation.
- **Important symbols/config**:
  - `DescHandler` (provider/progress/snapshot-labels/annotations/ref).
  - `DescHandlers` map keyed by digest.
  - `NeedsRemoteProviderError` for missing lazy blob handlers.
  - `descHandlersOf`, `unlazySessionOf` option extractors.
- **Dependencies**:
  - containerd content provider interfaces, BuildKit session/progress.
- **Integration role**:
  - Connects cache refs to remote blob fetch context and metadata when blobs are lazy.
- **Risks**:
  - Type-assertion-based option plumbing can silently miss data if wrong option type is passed.
- **Study notes**:
  - This file defines the contract that most lazy-content code paths depend on.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/refs.go`

- **Purpose**: Core ref and record model implementation: parent graph traversal, mount/extract/unlazy/finalize/release, blob variant linking, descriptor assembly.
- **Important symbols/config**:
  - Interfaces: `Ref`, `ImmutableRef`, `MutableRef`, `Mountable`.
  - `cacheRecord`, `immutableRef`, `mutableRef`, `parentRefs`, `diffParents`.
  - Graph utilities: `layerChain`, `layerSet`, `layerWalk`, ancestor walkers.
  - Lazy/extract flows: `Extract`, `unlazy`, `unlazyLayer`, `unlazyDiffMerge`, stargz/overlaybd remote snapshot prep.
  - Blob variant mechanics: `linkBlob`, `walkBlob`, `getBlobDesc`, annotation filtering (`additionalAnnotations`).
  - Mount sharing: `sharableMountPool` and `sharableMountable`.
- **Dependencies**:
  - containerd content/images/leases/mount/snapshots; BuildKit compression/overlay/tracing/session utilities; stargz/overlaybd label behavior.
- **Integration role**:
  - Operational engine behind manager APIs and remote export; owns correctness for ref state transitions.
- **Risks**:
  - Complex concurrency and lifecycle coupling across locks, leases, and background deletion goroutines.
  - Lazy/non-lazy transitions depend on correct descriptor handlers and snapshotter capabilities.
  - Mount pooling wrapper intentionally hides raw overlay mount config; callers needing raw mounts must bypass.
- **Study notes**:
  - `layerWalk` behavior for `Diff` determines whether diff is represented as reused upper blob vs new synthetic blob.
  - Media type conversion between distributable/non-distributable layers is handled centrally in `ociDesc`.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remote.go`

- **Purpose**: Build `solver.Remote` chains from refs, including lazy-provider wiring and optional compression-variant expansion.
- **Important symbols/config**:
  - `GetRemotes`: main API; computes blob chain then returns one or many remote chains.
  - `getRemote`: assembles descriptor chain, fixes media types, injects distribution source annotations for lazy refs, enforces compression when `Force`.
  - `getAvailableBlobs`, `appendRemote`: enumerate variant combinations across parent chain.
  - `lazyMultiProvider` / `lazyRefProvider`: on-demand unlazy and content serving.
  - `getBlobWithCompressionWithRetry`: fallback ensure+retry helper.
- **Dependencies**:
  - containerd content/reference APIs, BuildKit solver/config/compression/contentutil/pull progress.
- **Integration role**:
  - Export boundary from internal cache graph to consumable OCI descriptor/provider chains.
- **Risks**:
  - Variant combinatorics can grow quickly with many per-layer compression variants.
  - Lazy pulls require correct `DescHandler`; nil handler on lazy blob is fatal.
  - Annotation mutation for distribution source must avoid duplication/inconsistent repo lists.
- **Study notes**:
  - Non-`Force` compression only affects newly created layers; returned “main remote” may not match requested compression type for every layer.

