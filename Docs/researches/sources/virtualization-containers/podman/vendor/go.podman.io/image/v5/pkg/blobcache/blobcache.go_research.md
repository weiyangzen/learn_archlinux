# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobcache/blobcache.go

Source group: `group-035700-7477260d33bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobcache/blobcache.go`

- **Purpose**: Defines `BlobCache` as an `ImageReference` wrapper that mirrors blobs/manifests into a local directory and later serves/reuses them.
- **Important symbols/config**:
  - `BlobCache{reference, directory, compress, compressAlgorithm}`: core state.
  - `types.LayerCompression`: accepted modes are `Compress`, `Decompress`, `PreserveOriginal`.
  - `WithCompressAlgorithm(...)`: optional override of compression algorithm (default `gzip`) when `compress == Compress`.
  - Sidecar suffixes: `".compressed"` and `".decompressed"`.
  - `compressionNoteContent` + `parseCompressedNote()`: parse/store mapping of `digest -> algorithm` lines.
  - `blobPath(...)`: digest-validated filesystem key (`<digest>` or `<digest>.config`).
  - `findBlob(...)`: probes both blob and config naming variants with optional size check.
- **Dependencies**: `go-digest`, `types`, `compression`, `transports`, `image.FromReference`, standard `os/fs/filepath`.
- **Integration role**:
  - Central cache reference used by both destination (`dest.go`) and source (`src.go`) adapters.
  - Exposes pass-through identity/policy/transport methods to preserve original image-reference behavior.
- **Risks**:
  - Directory is documented as multi-process/multi-thread accessed, but note-file read/modify/write coordination is handled elsewhere and can still race.
  - `ClearCache()` is full-directory destructive; correctness depends on `directory` being dedicated.
- **Study notes**:
  - Cache key model is digest-based filenames with minimal metadata sidecars.
  - Backward compatibility exists for old `.compressed` notes without algorithm token (implies gzip).

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobcache/dest.go`

- **Purpose**: Implements write-side cache behavior by wrapping a real `ImageDestination`; stores streamed blobs locally while forwarding writes downstream.
- **Important symbols/config**:
  - `blobCacheDestination{reference, destination}` with `impl.Compat`.
  - `PutBlobWithOptions(...)`: main interception point.
    - Writes compressed/original stream to temp file via `io.TeeReader`, then renames to digest path.
    - Detects compression with `compression.DetectCompressionFormat`.
    - If compressed, concurrently builds decompressed alternate via `saveStream(...)`.
  - `saveStream(...)`:
    - Decompresses (`archive.DecompressStream`), computes alternate digest, writes decompressed blob.
    - Maintains sidecar links:
      - `<decompressed>.compressed` contains multiple `compressedDigest algorithm` entries.
      - `<compressed>.decompressed` contains decompressed digest.
  - `TryReusingBlobWithOptions(...)`: fallback path to upload from local cache if destination can’t directly reuse.
  - `PutManifest(...)`: caches manifest by digest before delegating.
- **Dependencies**: internal destination/private APIs, `manifest.Digest`, `compression`, `archive`, `ioutils.AtomicWriteFile`, `logrus`.
- **Integration role**:
  - Provides cache population during copy/push flows.
  - Enables later read-side substitution (compressed/decompressed variants) in `src.go`.
- **Risks**:
  - Sidecar update is read-modify-write; concurrent writers can lose entries despite atomic file replacement.
  - Background decompression errors are only logged; primary upload succeeds, so cache state may be partial.
  - If `inputInfo.Digest` is empty, blob is not cached.
- **Study notes**:
  - This layer prioritizes destination correctness first; cache writes are best-effort.
  - Decompression work is intentionally asynchronous to avoid blocking main blob upload path.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobcache/src.go`

- **Purpose**: Implements read-side cache behavior by wrapping `ImageSource`; serves blobs/manifests/chunks from local cache when present and can rewrite layer descriptors for compression/decompression reuse.
- **Important symbols/config**:
  - `blobCacheSource{reference, source, sys, cacheHits/Misses/Errors}`.
  - `GetManifest`, `GetBlob`, `GetBlobAt`: cache-first reads, fallback to upstream source.
  - `LayerInfosForCopy(...)` + `layerInfoForCopy(...)`:
    - Only rewrites layer candidates if image has **no signatures**.
    - `Compress` mode: reads `.compressed` mapping, enforces requested algorithm match (`compressAlgorithm`), adjusts media types and `Compression*` fields.
    - `Decompress` mode: reads `.decompressed`, rewrites to uncompressed OCI layer and strips chunked TOC annotations.
    - `PreserveOriginal`: no rewrite.
  - `streamChunksFromFile(...)`/`signalCloseReader`: chunked-reader protocol for `GetBlobAt` from local file.
- **Dependencies**: internal source/image/private APIs, OCI and Docker media type constants, compression algorithm registry, chunked TOC annotations, `maps.Clone`, `logrus`.
- **Integration role**:
  - Consumes artifacts written by `dest.go` (`blob files`, `.compressed`, `.decompressed`) to optimize copy paths.
  - Preserves signature integrity by skipping layer substitution when signatures exist.
- **Risks**:
  - `GetManifest` updates counters without mutex, while other methods lock; potential data race under concurrent access.
  - `NewImageSource` dereferences `*sys` directly; nil `sys` would panic if caller passes nil.
  - Map iteration over multiple compressed candidates is nondeterministic; selected alternate may vary between runs.
- **Study notes**:
  - This file encodes cache policy: fast-path reads + conditional metadata rewriting.
  - Signature-aware replacement guard is a key integrity design choice.

