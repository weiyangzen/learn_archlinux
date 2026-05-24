# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go

Source group: `group-028026-68b1e6310e94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go`

**Purpose**
- Implements streaming creation of a `zstd:chunked` tar format: each file payload is independently compressed/chunk-addressable, with manifest metadata appended as zstd skippable frames.
- Adds optional sparse-awareness by detecting long zero runs (“holes”) and marking chunk type as zero-data.

**Important symbols / configuration**
- `RollsumBits = 16`: chunk split trigger granularity via rolling checksum.
- `holesThreshold = 1 << 10` (1024 bytes): minimum consecutive zeros to treat as a hole.
- `holesFinder`: state machine (`Read/Accumulate/Found/EOF`) that converts long zero runs into `(holeLen, 0)` events.
- `rollingChecksumReader`: wraps `holesFinder`, maintains `RollSum`, tracks:
  - `WrittenOut` (uncompressed bytes consumed),
  - `IsLastChunkZeros`,
  - `pendingHole` for replaying zero chunks into output buffer.
- `writeZstdChunkedStream(...)`: core pipeline:
  - parses tar stream (`tar-split` input stream),
  - writes raw tar headers,
  - splits payload into rolling-checksum chunks,
  - restarts zstd frames at boundaries,
  - records per-file + per-chunk metadata.
- `makeZstdChunkedWriter(...)`: async pipe writer API; background goroutine transforms tar input into final chunked output.
- `ZstdCompressor(...)`: public constructor with default zstd level `10`.
- `NoCompression(...)`: internal-only fake “zstd writer” for uncompressed testing/internal flows; explicitly non-spec-compliant.

**Dependencies**
- OCI digest: `github.com/opencontainers/go-digest` for payload/chunk/tarsplit digests.
- Tar-split/tar asm: `github.com/vbatts/tar-split/...` for raw tar accounting + metadata packing.
- Internal minimal chunked APIs: `go.podman.io/storage/pkg/chunked/internal/minimal` (zstd writer abstraction, metadata structs, manifest writer).
- `ioutils.WriteCounter` for stable byte offsets.

**Integration role**
- This is the writer-side implementation of chunk-addressable container layer output used by `containers/storage` and consumers (comment notes `containers/image` callers too).
- Produces manifest-rich artifacts enabling random access/reuse/dedup-oriented downstream behavior.

**Risks / edge cases**
- Error propagation bug risk: inside payload loop, non-EOF read error path returns `err` (outer variable) instead of `errRead`; this can lose the real error.
- Uses integer `range` (`for range holeLen`), requiring modern Go semantics; older toolchains would fail.
- Chunk split behavior depends on fixed constants (`RollsumBits`, hole threshold), which impacts dedup/compression tradeoffs and compatibility expectations.
- `NoCompression` output intentionally violates `zstd:chunked` spec; misuse outside internal paths can break consumers.

**Study notes**
- Verify `minimal.WriteZstdChunkedManifest` contract (offset semantics and skippable-frame layout).
- Trace reader-side implementation to confirm how `ChunkTypeZeros` is consumed.
- Confirm intended Go version baseline for vendored code (integer `range` usage).

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/chunked/compressor/rollsum.go`

**Purpose**
- Provides rolling checksum chunk-boundary detection (bup/librsync style) for content-defined chunking.

**Important symbols / configuration**
- `windowSize = 64`, `charOffset = 31`: rolling checksum parameters.
- `blobBits = 13` (`blobSize = 8192`): historical/default split scale helpers.
- `RollSum` state:
  - `s1`, `s2` checksum accumulators,
  - fixed `window` ring buffer,
  - `wofs` write offset.
- Key methods:
  - `Roll(ch byte)`: slide window, update checksum.
  - `OnSplit()`: split on trailing 13-bit mask.
  - `OnSplitWithBits(n)`: configurable trailing-bit split predicate (used by `compressor.go` with `n=16`).
  - `Digest()`, `Bits()` for introspection.

**Dependencies**
- Only `math/bits` from stdlib.

**Integration role**
- Stateless API consumer (`rollingChecksumReader`) calls `Roll` per byte and `OnSplitWithBits(16)` to decide chunk boundaries during tar payload processing.

**Risks / edge cases**
- Boundary quality is highly parameter-sensitive; changing `n` or window constants affects chunk size distribution and dedup behavior.
- No explicit concurrency safety; intended single-stream use.

**Study notes**
- Compare actual chunk-size histogram under real layers to validate `RollsumBits=16` choice versus compression ratio and lookup overhead.
- `Bits()` appears diagnostic; check whether any caller relies on it or if it is legacy carryover.

