# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go

Source group: `group-037562-289c76ef9da3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/bloom_filter_linux.go`

- **Purpose:** Implements a compact Bloom filter used by chunked layer cache lookup to quickly reject non-matching digests before binary search in tag tables.
- **Important symbols/configuration:**  
`bloomFilter{bitArray,k}`, `newBloomFilter`, `hashFn` (CRC32-based split hash), `add`, `maybeContains`, `writeTo`, `readBloomFilter`; `bloomFilterMaxLength = 100MB` sanity cap.
- **Dependencies:** `encoding/binary`, `hash/crc32`, `io`, `github.com/docker/go-units`.
- **Integration role:** Serialized into cache files (`cache_linux.go`) and used in `findDigestInternal` prefilter path.
- **Risks:**  
CRC32 + small `k` allows expected false positives (by design); no false negatives if data intact. Length cap compares array length to byte-sized constant, so unit semantics are slightly ambiguous. Corrupt/short serialized data still handled by `binary.Read` errors.
- **Study notes:** Understand on-disk layout: `[u64 len][u32 k][u64 bitArray...]`. `hashFn` uses `seed % len(item)` and split checksums for lightweight multi-hash behavior.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/cache_linux.go`

- **Purpose:** Builds, stores, mmaps, reloads, and queries per-layer “lookaside” cache mapping digests/chunk digests to file locations for cross-layer dedup and chunk reuse.
- **Important symbols/configuration:**  
`cacheKey`, `cacheVersion=3`, `bloomFilterScale=10`, `bloomFilterHashes=3`, `maxTagsLen=100MB`; structs `cacheFile`, `layer`, `layersCache`; globals `cacheMutex`, singleton `cache`; functions `writeCache`, `readCacheFileFromMemory`, `prepareCacheFile`, `findBinaryTag`, `findDigestInternal`.
- **Dependencies:** Podman storage APIs (`LayerBigData`, `SetLayerBigData`, `Layers`, `DifferTarget`), `jsoniter`, `opencontainers/go-digest`, `unix.Mmap/Munmap`, `minimal` TOC model.
- **Integration role:** Core side cache for `storage_linux.go` fast path (`findFileInOtherLayers`, `findChunkInOtherLayers`), enabling partial pull to reuse already-present bytes/files.
- **Risks:**  
Global singleton cache keyed only by `store` pointer identity; lifecycle correctness depends on refcount usage. Corruption guards exist (version mismatch, length checks, bounds checks) but malformed cache can still trigger repeated regeneration overhead. mmap fallback logic tolerates non-file readers.
- **Study notes:** Cache tag format is fixed-length `[binaryDigest][u64 vdataOffset][u64 vdataLen]`; `vdata` stores varint-encoded `(fnamePos, offset, len)`, `fnames` is length-prefixed string table.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/compression.go`

- **Purpose:** Exposes chunked file-type constants and a deprecated zstd compressor adapter for API compatibility.
- **Important symbols/configuration:** Re-exported type constants (`TypeReg`, `TypeChunk`, etc. from `minimal`); `ZstdCompressor` wrapper marked deprecated.
- **Dependencies:** `compressor` package and `minimal` internal model.
- **Integration role:** Shared type vocabulary across chunked package; compatibility shim for older callers.
- **Risks:** Deprecated API may hide migration needs; behavior delegated entirely to `compressor.ZstdCompressor`.
- **Study notes:** No platform-specific logic here; Linux behavior is elsewhere.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/compression_linux.go`

- **Purpose:** Reads/verifies chunked manifests for eStargz and zstd:chunked layers, optionally validates TOC vs tar-split, and decodes metadata payloads.
- **Important symbols/configuration:**  
`maxTocSize=150MiB`; `readEstargzChunkedManifest`, `readZstdChunkedManifest`, `ensureTOCMatchesTarSplit`, `tarSizeFromTarSplit`, `decodeAndValidateBlob`, `validateBlob`, `openTmpFile` with `O_TMPFILE` fallback.
- **Dependencies:** `pgzip`, `klauspost/zstd`, `tar-split` (`asm`, `storage`), `minimal`, `opencontainers/go-digest`, Linux `unix` syscalls.
- **Integration role:** Supplies parsed TOC/manifest/tar-split + offsets to differ setup in `storage_linux.go`; enforces authenticity and consistency before partial extraction.
- **Risks:**  
Metadata processed in memory (bounded by `maxTocSize` but still non-trivial). Correctness depends on annotations and digest integrity. Mismatch between TOC and tar-split is hard failure (good for integrity, can reduce compatibility with malformed images).
- **Study notes:** `compressed` flag supports both standard compressed distribution data and local uncompressed conversion path (`convert_images` optimization).

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/filesystem_linux.go`

- **Purpose:** Secure filesystem primitives for creating/extracting files under a rootfd during staged layer apply, including safe open/link/symlink/mkdir/chown/xattr/timestamps.
- **Important symbols/configuration:**  
`fileMetadata` wrapper (`chunks`, `skipSetAttrs`), `openFileUnderRoot*` (openat2 + securejoin fallback), `setFileAttrs`, `copyFileContent`, `doHardLink`, `safeMkdir/safeLink/safeSymlink`, `whiteoutHandler`, `seekableFile`.
- **Dependencies:** Linux syscall APIs (`openat2`, `fchownat`, `utimensat`, `mknodat`, xattrs), `filepath-securejoin`, tar-split/tar, storage archive helpers.
- **Integration role:** Operational backbone for `ApplyDiff` file materialization in `storage_linux.go`; also provides local `ImageSourceSeekable` wrapper for converted temporary files.
- **Risks:**  
Kernel capability differences (openat2 ENOSYS, namespace/chown constraints) handled but complex. Hard-link dedup can force `skipSetAttrs` to avoid mutating shared inode metadata. Path safety relies on openat2 or securejoin + post-check logic.
- **Study notes:** Important security pattern: all path operations are fd-relative and constrained to root; symlink handling explicitly nofollow where needed.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/storage.go`

- **Purpose:** Defines shared chunked storage interfaces/types and fallback error contracts.
- **Important symbols/configuration:**  
`ImageSourceChunk`, `ImageSourceSeekable`, `ErrBadRequest`, `ErrFallbackToOrdinaryLayerDownload`, `newErrFallbackToOrdinaryLayerDownload`.
- **Dependencies:** only `io`.
- **Integration role:** Interface boundary between differ logic and blob transport (registry/file/etc), plus typed signal for controlled fallback behavior.
- **Risks:** `ErrBadRequest` is very generic; callers must interpret carefully.
- **Study notes:** Fallback typing is central to convert-vs-nonpartial decision flow in `NewDiffer`.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/storage_linux.go`

- **Purpose:** Main Linux chunked differ implementation for partial layer pulls, local dedup reuse, optional conversion to zstd:chunked, integrity validation, and staged filesystem population.
- **Important symbols/configuration:**  
Constants: `maxNumberMissingChunks`, `autoMergePartsThreshold`, `copyGoRoutines=32`, bigdata keys.  
Core type: `chunkedDiffer` with manifest/TOC state, readers, cache refs, fs-verity state.  
Entry points: `NewDiffer`, `ApplyDiff`, `Close`.  
Critical helpers: `getProperDiffer`, `makeZstdChunkedDiffer`, `makeEstargzChunkedDiffer`, `mergeTocEntries`, `retrieveMissingFiles`, `storeMissingFiles`, `findAndCopyFile`, `validateChunkChecksum`.
- **Dependencies:** Graphdriver/storage APIs, estargz lib, zstd/pgzip, tar-split, fs-verity, idtools, pathrs-lite, cache/filesystem/compression modules.
- **Integration role:** End-to-end orchestration layer bridging registry range reads (`GetBlobAt`), TOC metadata, local layer cache, OSTree dedup, and final graphdriver differ outputs (digests, artifacts, bigdata, tar-split).
- **Risks:**  
High complexity and concurrency (worker pool, channel fan-in, stream/error conversion) increases deadlock/order sensitivity. Security/integrity behavior depends on pull options (`insecure_allow_unpredictable_image_contents`, `convert_images`, `use_hard_links`). Full uncompressed digest computation can be expensive; skipping it weakens reproducibility guarantees.
- **Study notes:** Key design: prefer existing local bytes (whole file, OSTree, chunk-level) then fetch minimal remote ranges; merge ranges adaptively when server rejects many-part requests.

---

## File: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go`

- **Purpose:** Non-Linux stub that disables chunked differ support.
- **Important symbols/configuration:** Build tag `!linux`; `NewDiffer` always returns `ErrFallbackToOrdinaryLayerDownload`.
- **Dependencies:** minimal (`context`, `digest`, storage/graphdriver types).
- **Integration role:** Ensures cross-platform build succeeds while routing callers to ordinary layer download path.
- **Risks:** None beyond expected feature unavailability.
- **Study notes:** Confirms chunked partial-pull implementation is Linux-specific due to syscall-heavy design.

