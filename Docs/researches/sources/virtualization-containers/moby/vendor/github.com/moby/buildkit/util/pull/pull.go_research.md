# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pull/pull.go

Source group: `group-033683-ea0e381c6d88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/pull/pull.go`

**Purpose**
Implements BuildKit’s manifest-oriented pull path: resolve an image reference, fetch only non-layer metadata first, compute layer descriptors with uncompressed diff IDs, and return a deferred `content.Provider` that can fetch blobs later (supports lazy blob workflows).

**Important symbols / configuration**
- `type Puller`: stateful pull session (`ContentStore`, `Resolver`, `Src`, `Platform`) plus resolved descriptors and cached state.
- `resolve(ctx, resolver)`: one-time resolution guarded by `flightcontrol.Group`; tries local digest-based resolve before remote resolve.
- `tryLocalResolve`: fast path when source digest already exists in content store and matches source labeling.
- `PullManifests`: main orchestration:
  - resolves ref/descriptor,
  - sets `platform := platforms.Only(p.Platform)`,
  - rejects Docker schema1 manifests with explicit conflict error,
  - dispatches handlers to fetch metadata and child descriptors,
  - separates non-layer descriptors and config descriptor,
  - calls `getLayers` to produce layer descriptors annotated with `labels.LabelUncompressed`.
- `PulledManifests`: output bundle (`Ref`, main/config descriptors, non-layers, layer descriptors, provider factory).
- `provider.ReaderAt`: lazy content read via resolver fetcher at use time.
- `filterLayerBlobs`: skips layer media types (`images.ErrSkipDesc`) and records only metadata descriptors.
- `getLayers`: validates `RootFS` diffIDs count vs manifest layers; injects uncompressed digest annotation per layer.

**Dependencies**
- `containerd` image/content/remotes stack (`images.Dispatch`, `ChildrenHandler`, `Fetcher`, media types).
- BuildKit utilities: `flightcontrol`, `contentutil`, `imageutil`, `retryhandler`, `limited.FetchHandler`, session-based resolver swapping.
- OCI/Docker descriptor/media-type packages and digest handling.

**Integration role**
This file bridges BuildKit solver/session logic with containerd distribution pull mechanics. It enables:
- platform-scoped manifest resolution,
- metadata-first pulling compatible with lazy snapshot/content strategies,
- per-session remote access through `Provider(func(session.Group) content.Provider)`.

**Risks / edge cases**
- `Puller` is stateful and accumulative (`nonlayers`, `layers`, `configDesc`); reuse across pulls can carry prior state if caller reuses instances.
- `nonlayers` order derives from map iteration (`metadata` map), so ordering is non-deterministic.
- Local resolve requires source-label match; valid local blobs without expected source metadata won’t be used.
- Strict rootfs/layer length check in `getLayers` hard-fails malformed/inconsistent images.
- Schema1 hard rejection can break legacy images (intentional compatibility cutoff).

**Study notes**
- Trace flow: `PullManifests -> images.Dispatch handlers -> getLayers`.
- Understand why layers are skipped during dispatch: metadata is needed now; layers can be fetched lazily later through returned provider.
- Key behavioral knobs are platform filtering/limiting and media-type-based skip logic.

