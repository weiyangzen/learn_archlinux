# Research: sources/virtualization-containers/containerd/core/remotes/handlers_test.go

Source group: `group-028399-88e38043a4ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/core/remotes/handlers.go`

**Purpose**
Implements core remote content transfer handlers for containerd image graph traversal: fetch, push, descriptor filtering, and metadata propagation during dispatch.

**Important symbols / configuration**
- `WithMediaTypeKeyPrefix`, `MakeRefKey`:
  - Builds stable ingest refs from descriptor digest and optional `org.opencontainers.image.ref.name`.
  - Prefix classification by media type (`manifest-`, `index-`, `layer-`, `config-`, `attestation-`, fallback `unknown-`).
  - Context override map allows exact media-type-to-prefix customization.
- `FetchHandler`, `Fetch`:
  - Fetch path into `content.Ingester`.
  - Rejects Docker schema1 manifest.
  - Handles already-existing content idempotently.
  - Fast path for embedded `desc.Data`; validates `desc.Size != 0`.
- `PushHandler`, `push`:
  - Pushes from `content.Provider` via `Pusher`; if pusher is also `Ingester`, uses `OpenWriter` with ref key.
- `PushContent`:
  - Orchestrates multi-step graph push with `images.Dispatch`.
  - Collects manifests/indexes for delayed upload ordering (children first).
  - Optional platform filtering and wrapper handler.
  - Optional distribution-source label propagation when store supports `content.InfoProvider`.
- `SkipNonDistributableBlobs`:
  - Drops foreign/non-distributable layer media types from traversal.
- `FilterManifestByPlatformHandler`:
  - For non-matching manifest platform, keeps only config child.
- `annotateDistributionSourceHandler`, `copyDistributionSourceLabels`:
  - Propagates `containerd.io/distribution.source.*` labels/annotations parent→child without overwriting child-owned keys.

**Dependencies**
- containerd internals: `content`, `images`, `labels`, `errdefs`, `log`, `platforms`.
- OCI descriptors: `ocispec`.
- Concurrency/sync: `sync.Mutex`, `x/sync/semaphore`.
- Standard libs for I/O, errors, strings, maps clone.

**Integration role**
This file is the transfer pipeline glue between resolver/fetcher/pusher implementations and content-store graph traversal (`images.Dispatch`). It centralizes transfer semantics (idempotency, ordering, filtering, metadata carry-forward) used by pull/push flows.

**Risks / edge cases**
- `MakeRefKey` relies on context value type assertion (`map[string]string`); misuse of context key/value type outside package would panic.
- `Fetch` hard-fails `desc.Size == 0`; protects store consistency but rejects registries that omit content-length.
- Index push error mapping checks for `"400 Bad Request"` in wrapped error text (string-match brittle).
- `FilterManifestByPlatformHandler` still allows config for non-target manifests; intentional but may surprise callers expecting full skip.
- Distribution-source propagation trusts existing labels/annotations; stale/misapplied source metadata could spread across descendants.

**Study notes**
- `images.ErrStopHandler` vs `images.ErrSkipDesc` semantics are important for dispatch control.
- Push ordering logic: initial traversal captures manifests/indexes, then explicit second-phase pushes.
- Understand difference between:
  - traversal-time child filtering (`FilterPlatforms`, `SkipNonDistributableBlobs`)
  - transfer-time write path (`content.Copy`, `OpenWriter`, `Commit`).

---

## `sources/virtualization-containers/containerd/core/remotes/handlers_test.go`

**Purpose**
Unit coverage for key behaviors in `handlers.go`: custom ref-key prefixes and non-distributable blob filtering.

**Important symbols / scenarios**
- `TestContextCustomKeyPrefix`:
  - Verifies context media-type override precedence.
  - Confirms built-in prefixes still work for other known types.
  - Confirms unknown type remains `unknown-`.
- `TestSkipNonDistributableBlobs`:
  - Validates wrapper filters out foreign/non-distributable layers from returned children.
  - Tests both synthetic handler output and real `images.ChildrenHandler` over local content store.
- `memoryLabelStore`:
  - Minimal thread-safe `local.LabelStore` test double for `local.NewLabeledStore`.

**Dependencies**
- containerd: `content`, `images`, local content plugin.
- OCI types + digest utilities.
- `encoding/json` for writing manifest/config payloads.

**Integration role**
Acts as behavior lock for transfer filters and key-generation extensibility. Confirms compatibility of filter wrapper with real manifest parsing via `ChildrenHandler`.

**Risks / gaps**
- Tests mostly assert prefix stems (`"layer-"`, `"unknown-"`) using empty digest descriptors; they do not validate full key format with digest/refname.
- No direct coverage for:
  - `PushContent` ordering and 400-error remap path.
  - distribution-source annotation propagation.
  - `FilterManifestByPlatformHandler`.
- `memoryLabelStore.Get` returns map by reference; acceptable here but can allow accidental shared mutation in broader tests.

**Study notes**
- Useful pattern: local labeled content store + marshaled OCI objects for realistic handler tests.
- Staticcheck suppression notes deprecation status of non-distributable layers, but behavior remains intentionally supported.

---

## `sources/virtualization-containers/containerd/core/remotes/resolver.go`

**Purpose**
Defines remote-resolution and transfer interfaces plus functional adapters and option builders for digest/referrer fetch customization.

**Important symbols / configuration**
- Interfaces:
  - `Resolver`: `Resolve`, `Fetcher`, `Pusher`.
  - `ResolverWithOptions`: resolver + `SetOptions(...transfer.ImageResolverOption)`.
  - `Fetcher`, `FetcherByDigest`, `ReferrersFetcher`, `Pusher`.
- Function adapters:
  - `FetcherFunc`, `PusherFunc` to implement interfaces from plain funcs.
- Option models:
  - `FetchByDigestConfig` + `FetchByDigestOpts`, `WithMediaType`.
  - `FetchReferrersConfig` + `FetchReferrersOpt`, `WithReferrerArtifactTypes`, `WithReferrerQueryFilter`.

**Dependencies**
- containerd: `content`, `transfer`.
- OCI digest/descriptor packages.
- `net/url` for query filter composition.

**Integration role**
This is the abstraction boundary for remote backends (registries, mirrors, custom stores). Higher-level handlers in `handlers.go` consume these interfaces without backend-specific knowledge.

**Risks / edge cases**
- Option funcs overwrite/append without validation (e.g., empty media type/artifact type/filter keys are not rejected).
- `FetcherByDigest` contract notes descriptor may be incomplete; callers must not assume full metadata.
- `Pusher` concurrency guarantees are documented but not enforceable at interface level (backend-specific correctness risk).

**Study notes**
- Design is intentionally minimal and composable: interfaces + opts + adapters.
- `ResolverWithOptions` is a narrow extension point for runtime resolver tuning without changing core `Resolver` contract.

