# Research: sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/localinlinecache/inlinecache.go

Source group: `group-032435-d90c9e1830fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/internal/builder-next/adapters/localinlinecache/inlinecache.go`

### Purpose
Implements a **local-first inline cache importer** for BuildKit in Moby. It attempts to load cache metadata from a locally known image reference (`refstore` + `imagestore`) before falling back to the standard registry-based inline cache importer.

### Important symbols / configuration
- `ResolveCacheImporterFunc(...)`
  - Wraps `registryremotecache.ResolveCacheImporterFunc`.
  - Behavior: `tryImportLocal(..., attrs["ref"])` first; if successful, returns local importer; otherwise delegates upstream.
- `tryImportLocal(rs, is, refStr)`
  - Parses normalized image ref, resolves digest via `refstore`, then reads image JSON from `imagestore`.
- `localImporter.Resolve(...)`
  - Builds cache chains (`v1.NewCacheChains`), imports inline cache, then creates BuildKit cache key/result storage and returns `solver.CacheManager`.
- `importInlineCache(...)`
  - Unmarshals image JSON into local `image` struct.
  - Reads inline cache from JSON key `moby.buildkit.cache.v0` into `config.Records`.
  - Reconstructs layer descriptors from `rootfs.diff_ids`, annotating:
    - `buildkit/createdat`
    - `buildkit/description`
    - `containerd.io/uncompressed`
  - Calls `v1.ParseConfig(config, layers, cc)`.
- `parseCreatedLayerInfo(img)`
  - Extracts non-empty history entries and serializes `Created` timestamps.
- `emptyProvider.ReaderAt(...)`
  - Always returns error (`not implemented`), used as placeholder provider for descriptor map.

### Dependencies
- BuildKit cache import internals: `remotecache`, `registryremotecache`, `v1`, `cacheimporttypes`, `solver`, `worker`, `session`.
- Container/image plumbing: `containerd content/images`, Docker registry hosts resolver, OCI descriptor types.
- Moby internals: `imagestore`, `refstore`.
- Reference/digest parsing: `distribution/reference`, `opencontainers/go-digest`.

### Integration role
Acts as an adapter in daemon builder-next path to make inline cache resolution cheaper/offline when image metadata is already local. It preserves compatibility by delegating to registry importer when local lookup fails.

### Risks / edge cases
- `createdDates[i]` and `createdMsg[i]` are indexed per `DiffIDs` without bounds checks; malformed/misaligned history vs diff IDs can panic.
- Once local importer is selected, parse failures in `importInlineCache` do **not** fall back to upstream importer.
- `emptyProvider` cannot serve blobs; this assumes cache reconstruction only needs descriptor metadata in this path.
- `img.Cache []byte` decoding depends on JSON representation compatibility; malformed embedded cache payload fails import.
- Descriptors use `Size: -1`; consumers must tolerate unknown size.

### Study notes
- Verify where this adapter is wired into builder-next cache import resolution to understand selection precedence.
- Check callers’ expectations around `attrs["ref"]` and whether missing/invalid refs are common.
- Look for tests covering history/diffID length mismatches and local-import parse failure behavior (fallback vs hard error).

