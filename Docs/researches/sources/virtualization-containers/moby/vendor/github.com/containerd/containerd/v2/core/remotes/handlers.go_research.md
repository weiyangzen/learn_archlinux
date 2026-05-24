# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/handlers.go

Source group: `group-033154-c9040746bb31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/handlers.go`

### Purpose
Implements reusable `images.Handler` building blocks for remote image transfer workflows: fetching blobs/manifests into content store, pushing content out, filtering traversal by platform/media type, and propagating distribution-source metadata.

### Important symbols and configuration
- `WithMediaTypeKeyPrefix` / `MakeRefKey`
  - Builds stable content-writer refs (e.g. `manifest-...`, `layer-...`) for dedup/resume behavior.
  - Supports context-scoped media-type-specific prefix overrides.
- `FetchHandler` / `Fetch`
  - Pull-side ingest logic using `content.OpenWriter` + `content.Copy`.
  - Rejects Docker schema1 manifests and descriptors with `Size == 0`.
  - Fast path: uses `desc.Data` when embedded payload size matches descriptor size.
- `PushHandler` / `push`
  - Push-side writer acquisition (`pusher.Push` or `content.OpenWriter` when pusher is also an `Ingester`), then uploads bytes from `content.Provider`.
- `PushContent`
  - Full push orchestration via `images.Dispatch`, including:
  - platform filtering,
  - optional distribution-source annotation,
  - deferred manifest/index push ordering (children first, then manifests, then indexes in reverse encounter order),
  - optional concurrency limiter (`*semaphore.Weighted`) and wrapper hook.
- `SkipNonDistributableBlobs`
  - Filters out non-distributable layer media types during traversal.
- `FilterManifestByPlatformHandler`
  - For non-target manifests, keeps only config descriptors.
- `annotateDistributionSourceHandler` / `copyDistributionSourceLabels`
  - Propagates `containerd.io/distribution.source.*` labels into child descriptor annotations.

### Dependencies
- `core/content`, `core/images`, `pkg/labels`
- `errdefs`, `log`, `platforms`
- OCI descriptor types (`ocispec`)
- `golang.org/x/sync/semaphore`
- stdlib: `context`, `io`, `sync`, `strings`, etc.

### Integration role
This is a core orchestration layer between:
- remote APIs (`Fetcher`, `Pusher` from `remotes`),
- local CAS/content store,
- `images.Dispatch` graph walking.
It is effectively the transfer “policy/mechanics” layer used by pull/push pipelines.

### Risks and edge cases
- `desc.Size == 0` hard-fails fetch: protects store integrity but can break with misbehaving registries lacking `Content-Length`.
- Schema1 manifest explicitly unsupported.
- `PushContent` special-cases `"400 Bad Request"` via string matching on `errors.Unwrap(err)`; brittle if error wrapping/message format changes.
- Context value assertions (`v.(map[string]string)`) rely on internal key discipline.
- Filtering non-distributable layers can produce incomplete artifact sets by design if caller expects full closure.

### Study notes
- Understand `images.Dispatch` control errors (`ErrStopHandler`, `ErrSkipDesc`) since flow depends on them.
- Ordering logic in `PushContent` is critical: blobs/config first, manifests next, indexes last.
- Distribution-source propagation is key for cross-repo mount/fetch optimization behavior.


## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/remotes/resolver.go`

### Purpose
Defines the core remotes interfaces and option patterns for resolving references and performing content fetch/push operations against remote registries/namespaces.

### Important symbols and configuration
- `Resolver`
  - `Resolve(ctx, ref)` returns canonical name + root descriptor.
  - `Fetcher(ctx, ref)` and `Pusher(ctx, ref)` create namespace-scoped transfer endpoints.
- `ResolverWithOptions`
  - Extends resolver with `SetOptions(...transfer.ImageResolverOption)`.
- `Fetcher`, `FetcherByDigest`, `ReferrersFetcher`, `Pusher`
  - Contracts for content reads/writes and referrers discovery.
- Function adapters:
  - `FetcherFunc`, `PusherFunc` allow lightweight functional implementations.
- Fetch-by-digest options:
  - `FetchByDigestConfig`, `FetchByDigestOpts`, `WithMediaType`.
- Referrers options:
  - `FetchReferrersConfig` with `ArtifactTypes`, `QueryFilters`.
  - `WithReferrerArtifactTypes`, `WithReferrerQueryFilter`.

### Dependencies
- `core/content` (`content.Writer`)
- `core/transfer` (`ImageResolverOption`)
- `opencontainers/go-digest`, OCI spec types
- stdlib `context`, `io`, `net/url`

### Integration role
This file is the API contract layer consumed by higher-level transfer logic (e.g., handlers in `handlers.go`) and implemented by concrete registry backends. It decouples graph traversal/content mechanics from transport-specific resolver implementations.

### Risks and edge cases
- Option setters are permissive; no validation of media type strings or query filter keys/values.
- `WithReferrerArtifactTypes` overwrites configured list (does not append).
- Behavior around incomplete descriptors from `FetcherByDigest` is implementation-dependent and must be handled by callers.

### Study notes
- The `ref` model is explicitly “scheme-less URI-like” (host/path semantics).
- `Pusher` docs require dedup/concurrency behavior (`ErrUnavailable` expectation for same-blob concurrent pushes), important when implementing custom resolvers.

