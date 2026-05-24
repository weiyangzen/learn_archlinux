# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go

Source group: `group-035754-9f0d774232a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/bloom_filter_linux.go`
- **Purpose**: Implements a compact Bloom filter used to prefilter digest lookups in layer cache data.
- **Important symbols/config**:
  - `bloomFilter{bitArray,k}`: bitset + hash count.
  - `bloomFilterMaxLength` (`100 MB`): sanity bound when reading serialized filter.
  - `hashFn`: CRC32-based split-hash, mapped to bit index.
  - `add`, `maybeContains`: insert/test.
  - `writeTo`, `readBloomFilter`: binary serialization/deserialization.
- **Dependencies**: `encoding/binary`, `hash/crc32`, `io`, `github.com/docker/go-units`.
- **Integration role**: Used by cache code (`cache_linux.go`) to reduce expensive binary-search tag lookups.
- **Risks**:
  - Bloom false positives are expected (never false negatives).
  - `readBloomFilter` compares element count to byte-sized max constant; unit mismatch could permit larger-than-intended allocations.
- **Study notes**: Check where `k` and filter size are tuned (`bloomFilterScale`, `bloomFilterHashes`) to understand false-positive/size tradeoff.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/cache_linux.go`
- **Purpose**: Builds, persists, mmaps, reloads, and queries per-layer “lookaside” cache for file/chunk dedup during partial pulls.
- **Important symbols/config**:
  - Cache metadata: `cacheKey`, `cacheVersion=3`, `maxTagsLen`.
  - Structures: `cacheFile`, `layer`, `layersCache`.
  - Lifecycle: `getLayersCache`, `load`, `release`, layer finalizer + `unix.Munmap`.
  - Cache generation: `writeCache`, `prepareCacheFile`, `writeCacheFileToWriter`.
  - Lookup path: `findDigestInternal` -> bloom precheck -> `findBinaryTag` -> decode location.
  - Hardlink fingerprinting: `calculateHardLinkFingerprint` (digest + UID/GID/mode/xattrs).
- **Dependencies**: Podman storage APIs, graphdriver format enums, jsoniter, digest, `unix` mmap, minimal TOC model.
- **Integration role**: Serves `storage_linux.go` hot path (`findFileInOtherLayers`, `findChunkInOtherLayers`) to reuse existing local content and reduce network reads.
- **Risks**:
  - Memory pressure if large cache blobs are fully loaded (fallback from mmap).
  - Binary format corruption defenses exist, but malformed cache can still force repeated rebuild attempts.
  - Flat-format preparation depends on `makeEntriesFlat` behavior in `storage_linux.go`.
- **Study notes**: Follow cache binary layout fields in write/read order; this is key to debugging dedup misses and corruption reports.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/compression.go`
- **Purpose**: Exposes type aliases/constants for tar entry types and a deprecated zstd compressor shim.
- **Important symbols/config**:
  - Type constants (`TypeReg`, `TypeChunk`, etc.) re-exported from `internal/minimal`.
  - `ZstdCompressor(...)` marked deprecated, forwards to `compressor.ZstdCompressor`.
- **Dependencies**: `pkg/chunked/compressor`, `internal/minimal`.
- **Integration role**: Compatibility layer for callers importing older APIs.
- **Risks**: Minimal; main risk is lingering usage of deprecated entrypoint.
- **Study notes**: Prefer `pkg/chunked/compressor` directly for new code.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/compression_linux.go`
- **Purpose**: Reads/validates TOC/manifests for `zstd:chunked` and `eStargz`, including optional tar-split verification.
- **Important symbols/config**:
  - `maxTocSize` (`150 MiB`) DoS guard.
  - `readEstargzChunkedManifest`: footer parse, TOC range fetch, gzip/tar decode, digest check.
  - `readZstdChunkedManifest`: annotation parsing, chunk fetch, checksum+decompression, TOC parse, tar-split handling.
  - `ensureTOCMatchesTarSplit`, `ensureFileMetadataAttributesMatch`: consistency/security checks.
  - `validateBlob`, `decodeAndValidateBlob*`: checksum-first data authentication.
  - Temporary file path: `openTmpFile` with `O_TMPFILE` fallback.
- **Dependencies**: zstd/pgzip, tar-split asm/storage, minimal TOC, unix syscalls.
- **Integration role**: Feeds parsed manifest/TOC/tar-split into differ setup in `storage_linux.go`.
- **Risks**:
  - Partial pull fallback behavior depends on nuanced error typing (`ErrFallback...` + convertibility wrappers).
  - Large malformed metadata still drives memory allocations up to configured caps.
- **Study notes**: Understand the annotation formats (`ManifestInfoKey`, `TarSplitInfoKey`) and the compressed/uncompressed flag path.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/filesystem_linux.go`
- **Purpose**: Safe filesystem mutation helpers used while materializing layer contents under a target root.
- **Important symbols/config**:
  - Safe open/create primitives: `openFileUnderRoot*`, `openOrCreateDirUnderRoot`.
  - Security behavior: prefer `openat2(...RESOLVE_IN_ROOT)`, fallback via securejoin + post-open root-prefix check.
  - Metadata application: `setFileAttrs` (`chown`, xattrs, times, chmod), `xattrsToIgnore` interaction via package-global.
  - File ops: `safeMkdir`, `safeLink`, `safeSymlink`, `appendHole`, `copyFileContent`.
  - Adapter: `seekableFile` implements `ImageSourceSeekable` over local file.
- **Dependencies**: `unix`, `filepath-securejoin`, tar/archive helpers, drivers copy.
- **Integration role**: Core low-level I/O substrate for `storage_linux.go` during extraction, dedup copy, and whiteout handling.
- **Risks**:
  - Fallback path correctness depends on symlink-resolution and prefix checks.
  - Chown failures under user namespaces can be frequent; custom error message suggests migration/subuid/subgid remediation.
- **Study notes**: Trace `usePath` in `setFileAttrs` (especially symlinks/hardlinks), since incorrect mode can alter link targets unintentionally.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/storage.go`
- **Purpose**: Defines core stream interfaces and fallback error types for chunked fetch.
- **Important symbols/config**:
  - `ImageSourceChunk{Offset,Length}`.
  - `ImageSourceSeekable.GetBlobAt`.
  - `ErrBadRequest`.
  - `ErrFallbackToOrdinaryLayerDownload` + wrapper constructor.
- **Dependencies**: only `io`.
- **Integration role**: Contract layer shared by manifest readers/differ logic and external image source implementations.
- **Risks**: Error-type matching drives control flow; wrapping/unwrapping behavior must remain stable.
- **Study notes**: Callers rely on `errors.As`/`errors.Is` semantics for fallback decisions.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/storage_linux.go`
- **Purpose**: Main Linux chunked differ implementation for partial image pulls, dedup reuse, optional conversion to `zstd:chunked`, and staged layer output.
- **Important symbols/config**:
  - Core type: `chunkedDiffer` (state machine + caches + readers + validation toggles).
  - Entry point: `NewDiffer` (pull option parse, driver capability checks, format selection/fallback).
  - Differ constructors: `makeZstdChunkedDiffer`, `makeEstargzChunkedDiffer`, `makeConvertFromRawDiffer`.
  - Apply path: `ApplyDiff` (merge TOC, remap IDs, dedup copy, fetch missing chunks, set attrs, build output digests/artifacts).
  - Chunk retrieval pipeline: `mergeMissingChunks`, `retrieveMissingFiles`, `storeMissingFiles`.
  - Integrity: per-file digest validation, optional tar-split-based whole-layer uncompressed digest, fs-verity recording.
  - Tuning constants: `maxNumberMissingChunks`, `autoMergePartsThreshold`, `copyGoRoutines=32`.
- **Dependencies**: storage/graphdriver/archive/idtools/system, estargz, zstd/gzip, tar-split, fs-verity, unix, cache/compression/filesystem helpers.
- **Integration role**: Orchestrator that ties TOC parsing, cache lookups, secure file writes, chunk network reads, and driver output metadata into one staged pull path.
- **Risks**:
  - Complex fallback matrix (`partial`, `convert_images`, `insecure_allow_unpredictable_image_contents`) is easy to misconfigure.
  - Concurrency and streaming order assumptions in chunk processing are subtle.
  - Security-sensitive path handling and metadata replay must remain exact to avoid traversal or metadata drift.
- **Study notes**: Best learning sequence is `NewDiffer` -> `getProperDiffer` -> `ApplyDiff` -> helpers (`mergeTocEntries`, `findAndCopyFile`, `retrieveMissingFiles`).

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go`
- **Purpose**: Non-Linux stub that always returns fallback error for chunked format.
- **Important symbols/config**:
  - Build tag `!linux`.
  - `NewDiffer` returns `ErrFallbackToOrdinaryLayerDownload`.
- **Dependencies**: storage/digest/graphdriver types only.
- **Integration role**: Ensures callers can uniformly fall back to ordinary layer download on unsupported platforms.
- **Risks**: None significant; behavior is intentionally simple.
- **Study notes**: Confirms chunked partial-pull implementation is Linux-only in this package.

