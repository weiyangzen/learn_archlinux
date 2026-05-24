# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/import.go

Source group: `group-033537-496bd083675f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/export.go`

### Purpose
Implements BuildKit remote cache **export**: serializes cache chains into OCI/Docker-compatible manifest artifacts, uploads layer/config/manifest blobs to a content ingester, and returns the exported manifest descriptor to clients.

### Important symbols / configuration
- `ResolveCacheExporterFunc`: factory signature for exporter resolution from session attrs.
- `Exporter` interface:
  - embeds `solver.CacheExporterTarget`
  - `Name()`, `Finalize(ctx)`, `Config()`.
- `Config`: currently carries `compression.Config`.
- `CacheType` (`ManifestList`, `ImageManifest`) and `ExportableCache`:
  - abstracts two export formats:
    - index/manifest-list style (`ExportedIndex.Manifests`)
    - OCI image-manifest style (`ExportedManifest.Layers` + `Config`)
- `NewExportableCache(oci, imageManifest)`:
  - enforces `imageManifest => oci == true`.
  - selects media type (`ocispecs` or Docker schema2 list).
- `contentCacheExporter.Finalize`:
  1. `ce.chains.Marshal` to cache config + descriptor map.
  2. short-circuits empty cache (`len(config.Layers)==0`).
  3. resolves ordered layer descriptors from chain config.
  4. parallel uploads layer blobs via `images.Dispatch` + bounded semaphore (`limited.DefaultMaxConcurrency`).
  5. normalizes layer media types (`compression.ConvertAllLayerMediaTypes`).
  6. writes cache config blob (`cacheimporttypes.CacheConfigMediaTypeV0`).
  7. writes final cache manifest/index blob.
  8. returns `ExporterResponseManifestDesc` JSON descriptor.
- `withRemoteCacheErrorDetails`: enriches unexpected remote status errors with detailed diagnostics.

### Dependencies
- Containerd content and image graph helpers: `content`, `images`, remote status error types.
- BuildKit internals: cache chain model (`v1.CacheChains`), solver target, session, progress/logging, compression/media-type conversion, content copy helpers.
- OCI types/digests: `ocispecs`, `digest`.

### Integration role
Sits on the **export path** between solver cache state and remote registry/content store. Produces a durable remote cache artifact consumable by the importer path (`import.go`) using known media/config types.

### Risks / edge cases
- Missing layer descriptor mapping (`missing blob %s`) aborts export.
- `imageManifest` misconfigured without OCI hard-fails.
- Empty cache silently skipped (warn + progress event), which can surprise callers expecting artifact creation.
- Parallel copy failure halts export; partial blobs may already exist remotely.
- Manifest/config schema coupling depends on `CacheConfigMediaTypeV0`; format drift would break import compatibility.

### Study notes
- Trace `v1.CacheChains.Marshal` output shape to understand `config.Layers` ordering guarantees.
- Compare behavior when `oci=false` vs `oci=true` for cross-runtime compatibility.
- Inspect callers consuming `cache.manifest` response key to see downstream contract expectations.


## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/cache/remotecache/import.go`

### Purpose
Implements BuildKit remote cache **import**: reads a descriptor, detects manifest format, reconstructs cache chains from either explicit BuildKit cache config or inline image config metadata, and returns solver cache manager(s).

### Important symbols / configuration
- `ResolveCacheImporterFunc`: resolves importer + root descriptor from session attrs.
- `Importer` interface: `Resolve(ctx, desc, id, worker)`.
- `DistributionSourceLabelSetter`:
  - optional provider extension to set source labels/annotations on layer descriptors.
- `contentCacheImporter.Resolve`:
  1. reads root blob (`readBlob` with size cap).
  2. detects manifest media type (`imageutil.DetectManifestBlobMediaType`).
  3. parses index or manifest:
    - collects layer descriptors/providers
    - finds config descriptor with `CacheConfigMediaTypeV0`.
  4. applies optional distribution source label/annotation mutation.
  5. if no cache-config descriptor, falls back to inline cache import.
  6. otherwise reads config blob, `v1.Parse` into chains, builds storages, returns `solver.NewCacheManager`.
- `readBlob`:
  - enforces max blob size 1 MiB (`1<<20`) for manifest/config-like reads.
  - handles EOF-with-data case by digest validation.
- `importInlineCache`:
  - recursively finds distribution manifests (`allDistributionManifests`).
  - per manifest (concurrently via `errgroup`):
    - parses image config `moby.buildkit.cache.v0`.
    - validates `diff_ids` vs layer count.
    - enriches annotations (`buildkit/createdat`, `buildkit/description`, `labels.LabelUncompressed`).
    - synthesizes `cacheimporttypes.CacheConfig` and parses via `v1.ParseConfig`.
  - creates one cache manager per chain and combines via `solver.NewCombinedCacheManager`.
- `parseCreatedLayerInfo`: maps non-empty history entries to per-layer created date/message metadata.

### Dependencies
- Containerd content + image media constants + label helpers.
- BuildKit cache v1 parser/storage constructors, solver/worker interfaces, progress and logging utilities.
- OCI descriptor/model/digest + JSON/time handling.
- `errgroup` for concurrent inline-manifest processing.

### Integration role
Primary **cache restore** path feeding solver cache lookup. Accepts both:
- dedicated remote cache artifacts exported by `export.go`
- inline cache metadata embedded in regular image configs (legacy/interop path).

### Risks / edge cases
- 1 MiB `readBlob` cap can reject oversized manifests/configs.
- Inline import ignores manifests with missing/invalid config/layer alignment, reducing cache hit coverage silently (warn in mismatch case).
- Distribution label setter errors are intentionally ignored per-layer; provenance metadata may be incomplete.
- Recursive manifest traversal trusts descriptor graph shape; deeply nested indexes may increase IO/latency.
- In `Resolve` default case, wrapped error text references `err` that may be nil before wrapping, making diagnostics weaker.

### Study notes
- Follow `cacheimporttypes.CacheConfigMediaTypeV0` lifecycle across exporter/importer for compatibility guarantees.
- Inspect `v1.NewCacheKeyStorage`/`resultStorage` semantics to understand imported cache hit behavior.
- Validate whether 1 MiB cap is always safe for target registries/artifacts in this repo’s workloads.

