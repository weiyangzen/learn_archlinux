# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/containerimage/pull.go

Source group: `group-032434-59eee938bef8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/containerimage/pull.go`

**Purpose**
- Implements the BuildKit container-image source adapter used by Moby daemon internals.
- Resolves image identifiers, chooses local vs remote metadata resolution, computes cache keys, and materializes snapshots from local layer data or registry pulls.
- Bridges containerd content APIs with Docker/Moby image, layer, metadata, and transfer subsystems.

**Important symbols and configuration**
- `SourceOpt`: injection point for core dependencies (`ContentStore`, `CacheAccessor`, `ReferenceStore`, `DownloadManager`, `ImageStore`, `LayerStore`, `LeaseManager`, `RegistryHosts`, optional `GarbageCollect`).
- `Source`: BuildKit source implementation (`Schemes`, `Identifier`, `Resolve`, `ResolveImageConfig`).
- `registryIdentifier`: parses source attrs:
  - `pb.AttrImageResolveMode` -> resolver behavior (`force pull`, `prefer local`, etc.).
  - `pb.AttrImageRecordType` -> usage record tagging.
  - `pb.AttrImageLayerLimit` -> validated positive integer.
- `puller`: per-request state machine (`resolveLocal`, `resolve`, `CacheKey`, `Snapshot`).
- `cacheKeyFromConfig`: prefers OCI layer `ChainID` for stable cache identity, falls back to config digest.
- `applySourcePolicies`: evaluates BuildKit source policies; can rewrite refs and reject non-image rewrites.

**Dependencies**
- Containerd: content store, image dispatch/walk, remotes resolver/fetcher, leases, platform filtering.
- BuildKit: source interfaces, solver/job context, session, progress, cache API, source policy engine.
- Moby internals: image/reference stores, layer store, layer download manager, v2 distribution metadata.
- OCI/distribution libs: descriptors, digest/chain identity, reference normalization.

**Integration role in pull pipeline**
- Resolve path:
  - BuildKit calls `Resolve` -> gets `puller`.
  - `CacheKey` may use local manifest/config immediately, otherwise resolves descriptor/config remotely.
- Snapshot path:
  - Fast path: reuse local image/layer chain via `getRef`.
  - Pull path: create temporary lease, fetch manifests/config/layers, download/extract layers through `DownloadManager`, create cache ref, lease non-layer blobs to ref lifecycle.
- Progress path:
  - Combines containerd content status polling (`showProgress`) and extraction progress (`pkgprogress` channel throttled by rate limiter).

**Risks / edge cases**
- `jobs.resolved` is read in progress reporting but not set in this file, so “resolved” state may never be emitted.
- Several operations use `context.TODO()` (local resolve/content checks), weakening cancellation/timeout behavior.
- `getRef` is recursive over `DiffIDs`; very deep chains could increase stack depth.
- Schema1 manifests are hard-failed (intentional deprecation), which can break legacy image pulls.
- Local image reuse depends on platform match; mismatch silently forces remote path (debug log only).
- Temporary lease cleanup triggers async GC; failures in downstream lease/resource linking could leave blob retention inconsistent.

**Study notes**
- Start by tracing `Snapshot()`; it is the main orchestration point and shows both local and remote paths.
- Compare `CacheKey()` and `Snapshot()` behavior to understand why cache hits may occur even before pull.
- Review how `DownloadManager.Download` and `layerDescriptor.Registered` cooperate to persist DiffID<->blob metadata.
- Examine `applySourcePolicies` carefully when debugging unexpected ref rewrites or policy-driven pull failures.

