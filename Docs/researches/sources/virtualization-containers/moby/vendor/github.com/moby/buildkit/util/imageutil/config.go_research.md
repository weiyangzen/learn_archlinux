# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/imageutil/config.go

Source group: `group-033670-4d7e79d0248e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/imageutil/config.go`

### Purpose
Provides BuildKit image-reference resolution and config retrieval logic:
- Resolves an image ref to a manifest/index descriptor (using cache first, resolver fallback).
- Fetches required manifest/index/config blobs into content cache.
- Selects platform-specific manifest entries.
- Returns `(resolved_manifest_digest, config_blob_bytes)`.

It also manages short-lived cache leases used during this fetch flow.

### Important symbols / configuration
- `type ContentCache`: composite interface (`Ingester + Provider + Manager`) required by fetch/lookup paths.
- Global lease registry:
  - `leasesMu`, `leasesF`
  - `AddLease`, `CancelCacheLeases` for deferred cleanup callbacks.
- `ResolveToNonImageError`: custom error type for policy-mutated non-image refs (declared here; not used in this file’s main path).
- `Config(...)`:
  - Platform matcher: `platforms.Only(*p)` or `platforms.Default()`.
  - Optional temporary lease via `leaseutil.WithLease(..., leases.WithExpiration(5*time.Minute), leaseutil.MakeTemporary)`.
  - Cache fast-path when ref already has digest: validate source label + detect media type from cached blob.
  - Resolver fallback when descriptor incomplete.
  - Explicit rejection of Docker schema1 manifests with conflict error.
  - Dispatch handlers:
    - `limited.FetchHandler` wrapped by `retryhandler.New`
    - `docker.AppendDistributionSourceLabel`
    - `childrenConfigHandler` + `images.LimitManifests(..., 1)`
  - Reads config descriptor via `images.Config` then blob via `content.ReadBlob`.
- `childrenConfigHandler(...)`: descriptor traversal by media type (manifest, index, config/intoto payload, unknown).
- `DetectManifestMediaType` / `DetectManifestBlobMediaType`: infer manifest vs manifest-list (and OCI equivalents) with ambiguity/mismatch checks.

### Dependencies
- `containerd` content/images/remotes/leases/reference APIs for registry resolution, descriptor traversal, and content storage.
- BuildKit utilities:
  - `contentutil.HasSource` (source-label validation)
  - `leaseutil.WithLease`
  - resolver wrappers `limited` and `retryhandler`
- OCI/Docker media types (`ocispecs`, `images`, `docker`) and in-toto payload type.

### Integration role
This file is a key bridge between BuildKit source resolution and containerd content store:
- Ensures manifests/configs are present in cache for downstream build steps.
- Normalizes platform-specific config selection from multi-arch indexes.
- Preserves temporary cached artifacts via expiring leases so other components can reuse fetched metadata.

### Risks / edge cases
- Global lease callback slice is process-global; misuse could accumulate callbacks until `CancelCacheLeases` is called.
- `CancelCacheLeases` ignores errors from cleanup callbacks.
- `DetectManifestMediaType` reads full blob into memory (`ra.Size()`), potentially expensive for large blobs.
- Unknown media types in `childrenConfigHandler` hard-fail traversal.
- Schema1 hard rejection may break legacy image flows (intentional deprecation behavior).
- Cache fast-path depends on source label matching; missing/mismatched labels force network resolve/fetch.

### Study notes
- Trace `images.Dispatch` handler order to understand fetch + labeling + child expansion semantics.
- Compare `childrenConfigHandler` behavior to containerd’s default children handlers for subtle media-type differences.
- Inspect where `CancelCacheLeases` is invoked in BuildKit lifecycle to confirm lease cleanup timing.

