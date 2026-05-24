# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go

Source group: `group-028025-873dc397a83c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/bloom_filter_linux.go`
- **Purpose:** Implements a compact Bloom filter used to prefilter digest lookups in chunked layer cache indexes.
- **Important symbols/config:** `bloomFilter` (`bitArray`, `k`), `bloomFilterMaxLength` sanity cap, `hashFn` (CRC32-based split hash), `add`, `maybeContains`, `writeTo`, `readBloomFilter`.
- **Dependencies:** `encoding/binary`, `hash/crc32`, `github.com/docker/go-units`, `io`.
- **Integration role:** Consumed by cache code to quickly reject non-matching digests before binary searching tag arrays.
- **Risks:** Size check compares element count (`[]uint64` length) to byte-sized constant (`100MB`), so effective cap may be looser than intended; CRC32 + simple seed split is non-cryptographic and collision-prone (acceptable for Bloom false positives but not for integrity).
- **Study notes:** On-disk format is little-endian and begins with array length + hash count; empty item hashes to deterministic bit.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/cache_linux.go`
- **Purpose:** Builds, persists, loads, and queries per-layer lookaside cache mapping content digests/chunk digests/fingerprints to file locations.
- **Important symbols/config:** `cacheKey`, `cacheVersion=3`, bloom settings (`bloomFilterScale=10`, `bloomFilterHashes=3`), `cacheFile`, `layer`, `layersCache`, `writeCache`, `readCacheFileFromMemory`, `findDigestInternal`, `calculateHardLinkFingerprint`.
- **Dependencies:** Podman storage APIs, layer bigdata, `jsoniter`, `opencontainers/go-digest`, `x/sys/unix` (mmap), `logrus`, local TOC/minimal types.
- **Integration role:** Shared cache (`getLayersCache`) supports cross-layer dedup/chunk reuse in `storage_linux.go`; can regenerate cache from TOC when missing/broken.
- **Risks:** Global singleton cache keyed by `store` pointer identity; mmap lifecycle relies on refcount + finalizer (cleanup timing subtle); corrupted cache guards exist but malformed lengths still remain sensitive areas.
- **Study notes:** Cache tag layout is fixed-width: `digest || off(u64) || len(u64)`; variable payload (`vdata`) stores varint-encoded `(pathPos, offset, len)`; filenames stored once with length-prefix dedupe.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/compression.go`
- **Purpose:** Exposes file type constants from `minimal` and keeps deprecated zstd compressor shim.
- **Important symbols/config:** `TypeReg/TypeChunk/...` aliases; `ZstdCompressor` forwarding function.
- **Dependencies:** `pkg/chunked/compressor`, `internal/minimal`.
- **Integration role:** Centralizes type constants used across parsing/extraction code; preserves backward API compatibility.
- **Risks:** Deprecated API may hide migration needs if callers don’t switch to `compressor.ZstdCompressor`.
- **Study notes:** No logic beyond aliasing/forwarding.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/compression_linux.go`
- **Purpose:** Reads/validates chunked metadata blobs (zstd:chunked and eStargz), handles TOC/tar-split consistency checks, and provides decompression/verification helpers.
- **Important symbols/config:** `maxTocSize` DoS guard, `readEstargzChunkedManifest`, `readZstdChunkedManifest`, `ensureTOCMatchesTarSplit`, `ensureFileMetadataAttributesMatch`, `decodeAndValidateBlob*`, `validateBlob`.
- **Dependencies:** `pgzip`, `zstd`, tar-split (`asm`, `storage`), `opencontainers/go-digest`, unix tmpfile support, local `minimal`.
- **Integration role:** Feeds `NewDiffer` setup path with trusted TOC and optional tar-split; enforces integrity before partial extraction.
- **Risks:** Memory-heavy by design for TOC blobs (bounded by `maxTocSize`); strict TOC/tar-split matching can reject non-conformant images; timestamp normalization has edge-case complexity.
- **Study notes:** Distinguishes fallback-convertible errors (`errFallbackCanConvert`) vs hard fallback; uncompressed mode exists for local conversion path only.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/filesystem_linux.go`
- **Purpose:** Provides secure, root-confined filesystem operations for materializing layer entries and setting metadata safely.
- **Important symbols/config:** `fileMetadata` wrapper (`chunks`, `skipSetAttrs`), `openFileUnderRoot*` (`openat2` + securejoin fallback), `setFileAttrs`, `safeMkdir/safeLink/safeSymlink`, `whiteoutHandler`, `seekableFile`.
- **Dependencies:** `x/sys/unix`, secure path libs (`filepath-securejoin`), tar/whiteout handling, storage copy helpers.
- **Integration role:** Used by differ apply path to create files/dirs/links, enforce in-root path resolution, apply uid/gid/xattrs/times/mode.
- **Risks:** Fallback path-resolution correctness is security-critical; `skipOpenat2` global state impacts process-wide behavior; hardlink/symlink handling must avoid TOCTOU/path traversal issues.
- **Study notes:** Uses `/proc/self/fd/*` as capability-friendly fd-path bridge; xattr values are base64-decoded from TOC.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/storage.go`
- **Purpose:** Defines generic seekable blob interface and fallback-related error types for chunked layer retrieval logic.
- **Important symbols/config:** `ImageSourceChunk`, `ImageSourceSeekable.GetBlobAt`, `ErrBadRequest`, `ErrFallbackToOrdinaryLayerDownload`.
- **Dependencies:** `io`.
- **Integration role:** Abstraction boundary between registry/blob fetcher and chunked differ; fallback error signaling is used heavily by `NewDiffer` decision flow.
- **Risks:** Interface contract requires consumers to correctly drain dual channels in implementations/callers.
- **Study notes:** Error typing is intentionally used for control flow, not just reporting.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/storage_linux.go`
- **Purpose:** Core Linux implementation of partial layer apply/diff using TOC-guided sparse retrieval, local dedup (layers/OSTree), and integrity verification.
- **Important symbols/config:** `chunkedDiffer`, `NewDiffer`, `getProperDiffer`, `make*Differ`, `ApplyDiff`, `mergeTocEntries`, `retrieveMissingFiles`, `findAndCopyFile`, `validateChunkChecksum`, `maxNumberMissingChunks`, `copyGoRoutines`.
- **Dependencies:** Podman storage + graphdriver differ APIs, estargz/zstd/tar-split, idtools/archive, fsverity, pathrs-lite, jsoniter, local cache/compression/filesystem helpers.
- **Integration role:** Main orchestrator: chooses format path (zstd:chunked/eStargz/convert), stages files into destination, computes output metadata (`TOCDigest`, digests, artifacts), and returns `DriverWithDifferOutput`.
- **Risks:** High complexity and concurrency (worker pool + stream merging + async close); subtle fallback semantics (`convert_images`, unpredictable contents); digest/tar-split consistency logic can fail late if metadata mismatches.
- **Study notes:** Performance strategy is “reuse local first, fetch missing chunks later”; supports composefs-flat mode remapping; optionally records fs-verity digests and validates final uncompressed digest via tar-split replay.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/storage_unsupported.go`
- **Purpose:** Non-Linux stub for `NewDiffer`.
- **Important symbols/config:** Build tag `!linux`; `NewDiffer` always returns fallback error.
- **Dependencies:** minimal (`context`, `storage`, `graphdriver`, digest type).
- **Integration role:** Ensures callers get typed fallback instead of partial implementation on unsupported platforms.
- **Risks:** None beyond expected feature unavailability.
- **Study notes:** Keeps API shape consistent across platforms while disabling functionality.

