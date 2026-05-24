# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/blobcache/blobcache.go

Source group: `group-027979-59c38a14362a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `pkg/blobcache/blobcache.go`
- **Purpose**: Defines `BlobCache`, a `types.ImageReference` wrapper that stores/reuses blobs in a local directory while delegating real transport operations to an underlying reference.
- **Important symbols/config**:
  - `BlobCache{reference, directory, compress, compressAlgorithm}` controls cache location and layer transform policy.
  - `NewBlobCache(...)` validates `LayerCompression` (`Compress|Decompress|PreserveOriginal`) and defaults algorithm to `gzip`.
  - `WithCompressAlgorithm(...)` only applies when `compress == types.Compress`.
  - Sidecar conventions: `.compressed` and `.decompressed`; `parseCompressedNote()` supports old single-field format (digest only => implied gzip).
  - `blobPath()` validates digest before path construction; config blobs use `<digest>.config`.
- **Dependencies**: `go-digest`, `types`, `transports`, `image.FromReference`, compression package.
- **Integration role**: Core cache object used by source/destination adapters (`src.go` / `dest.go`) for lookup, pathing, and lifecycle passthrough.
- **Risks**:
  - `ClearCache()` recursively deletes everything under configured directory; misconfiguration is high impact.
  - Directory is explicitly concurrent/shared across processes; correctness depends on atomic file ops in callers.
  - `compressionNoteContent.String()` iterates map in random order (non-deterministic note file ordering).
- **Study notes**:
  - Cache key is digest (+ optional `.config` suffix), not tag/name.
  - Missing `.compressed` note is non-fatal and treated as empty mapping.

## File: `pkg/blobcache/dest.go`
- **Purpose**: Implements `types.ImageDestination` wrapper that writes blobs/manifests to the real destination and mirrors data into cache, including compressed/decompressed relationship metadata.
- **Important symbols/config**:
  - `blobCacheDestination{reference, destination}` with `impl.Compat`.
  - `PutBlobWithOptions(...)`:
    - If `inputInfo.Digest` exists, tees stream to temp file and renames into cache.
    - Detects compression (`compression.DetectCompressionFormat`); if compressed and non-config, asynchronously writes decompressed alternate via `saveStream(...)`.
  - `saveStream(...)` decompresses, computes digest, stores alternate blob, updates:
    - `<decompressed>.compressed` with `compressedDigest -> algorithm`
    - `<compressed>.decompressed` with decompressed digest.
  - `TryReusingBlobWithOptions(...)` falls back to cache-to-destination upload if backend reuse fails.
  - `PutManifest(...)` also caches manifest bytes under digest.
- **Dependencies**: `private.ImageDestination`, `imagedestination/impl`, `archive.DecompressStream`, `ioutils.AtomicWriteFile`, compression and manifest packages.
- **Integration role**: Write path of blobcache; establishes sidecar metadata consumed later by source-side layer substitution.
- **Risks**:
  - Cache writes are best-effort; many failures only logged (`Debugf/Warnf`), so cache can be partial/stale without hard failure.
  - Caching largely requires known `inputInfo.Digest`; unknown-digest uploads won’t be cached.
  - Background decompress path depends on proper pipe close/wait ordering; code waits (`wg.Wait`) but toolchain must support `WaitGroup.Go`.
- **Study notes**:
  - Signature/commit behavior is delegated; cache is non-transactional like underlying destination.
  - `TryReusingBlobWithOptions` respects `OriginalCandidate` constraints before fallback.

## File: `pkg/blobcache/src.go`
- **Purpose**: Implements `types.ImageSource` wrapper that serves cached blobs/manifests when available and can rewrite layer candidates for copy operations (compress/decompress substitution).
- **Important symbols/config**:
  - `blobCacheSource{reference, source, sys, cacheHits/Misses/Errors}` tracks cache stats.
  - `GetManifest`, `GetBlob`, `GetBlobAt`: cache-first reads; fallback to wrapped source.
  - `LayerInfosForCopy(...)`:
    - Disables substitution when signatures exist.
    - Uses `layerInfoForCopy(...)` to swap digest/mediaType/size/compression metadata based on sidecar notes.
  - `layerInfoForCopy(...)` logic:
    - `types.Compress`: reads `.compressed` map entries; matches requested `compressAlgorithm`; enforces media-type compatibility (OCI allows gzip/zstd; Docker schema effectively gzip-only).
    - `types.Decompress`: reads `.decompressed`; updates to uncompressed OCI layer and strips chunked TOC annotations.
  - `streamChunksFromFile(...)` + `signalCloseReader`: sequential chunk streaming for cached seekable files.
- **Dependencies**: internal `image`, `imagesource`, `manifest`, `signature`, compression packages, `chunked/toc`.
- **Integration role**: Read path and copy-planning path; consumes metadata produced in `dest.go` to optimize copy/reuse behavior.
- **Risks**:
  - Counter updates in `GetManifest` are not mutex-protected (other paths are), potential data race under concurrency.
  - `NewImageSource` dereferences `*sys`; nil `sys` would panic.
  - Silent fallbacks on parse/stat errors can hide cache drift and reduce optimization effectiveness.
- **Study notes**:
  - Replacement is digest- and media-type-aware, not just “file exists”.
  - Signature presence is treated as integrity boundary: no blob substitution when signatures are present.

