# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go

Source group: `group-037563-aa555fd1d051`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go`

- **Purpose**: Implements writing of `zstd:chunked` output from a tar stream, including per-file/per-chunk metadata and appended manifest/tarsplit frames. Also provides a no-compression internal variant with the same chunked framing flow.
- **Important symbols/configuration**:
  - `RollsumBits = 16`: rolling-checksum split condition granularity (`OnSplitWithBits(16)`).
  - `holesThreshold = 1<<10`: zero-run threshold (1024 bytes) to classify holes.
  - `holesFinder`: state machine that detects long zero runs and emits them as hole lengths.
  - `rollingChecksumReader`: reads payload bytes, rolls checksum, emits split boundaries, tracks `WrittenOut` and whether last chunk was zeros.
  - `writeZstdChunkedStream(...)`: core pipeline; reads tar, writes per-entry compressed segments, restarts zstd frames at boundaries, builds `minimal.FileMetadata`.
  - `tarSplitData`/`newTarSplitData`: creates compressed tar-split side data + digest + uncompressed size accounting.
  - `makeZstdChunkedWriter(...)`: pipe-backed async writer wrapper.
  - `ZstdCompressor(...)`: exported compressor entry point; default level `10` when `level == nil`.
  - `NoCompression(...)`: internal-only path that bypasses compression but still uses chunked manifest machinery.
- **Dependencies**:
  - Tar parsing/accounting: `github.com/vbatts/tar-split/archive/tar`, `asm`, `storage`.
  - Digests: `github.com/opencontainers/go-digest`.
  - Internal format/types and zstd abstraction: `go.podman.io/storage/pkg/chunked/internal/minimal`.
  - Counting helper: `go.podman.io/storage/pkg/ioutils`.
  - Standard I/O/buffering primitives.
- **Integration role**:
  - Serves as the chunked-compression backend for callers (including non-`containers/storage` users per file note).
  - Produces stream layout: file frames first, then skippable manifest frames with offsets/length metadata (written via `minimal.WriteZstdChunkedManifest`).
  - Bridges tar stream ingestion and chunk-addressable metadata used for partial/lazy retrieval workflows.
- **Risks/edge cases**:
  - Complex state transitions (`holesFinder`) are correctness-sensitive around EOF/unread behavior.
  - Chunk boundary semantics depend on both rolling checksum and hole detection; subtle off-by-one/offset bugs would corrupt manifest addressability.
  - Goroutine/pipe error handling in `makeZstdChunkedWriter` is careful but concurrency-sensitive; misuse of writer close order could deadlock in future edits.
  - `NoCompression` intentionally emits non-spec general output; accidental external use could break consumers.
- **Study notes**:
  - Read in this order: `makeZstdChunkedWriter` -> `writeZstdChunkedStream` -> `rollingChecksumReader`/`holesFinder`.
  - Track three offset domains while reading: tar logical bytes (`RawBytes`), output compressed offset (`dest.Count`), and per-file uncompressed chunk offsets (`WrittenOut`).
  - Verify how `entries` are built when `len(chunks) <= 1`; chunk metadata population is conditional and important for manifest interpretation.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/chunked/compressor/rollsum.go`

- **Purpose**: Rolling checksum implementation (bup/librsync style) used to decide chunk split points during payload processing.
- **Important symbols/configuration**:
  - `windowSize = 64`, `charOffset = 31`: checksum window parameters.
  - `blobBits = 13` (`blobSize = 8 KiB`): baseline split tuning used by `OnSplit`/`Bits`.
  - `RollSum` fields: `s1`, `s2`, `window`, `wofs`.
  - `Roll(ch)`: updates rolling window/checksum.
  - `OnSplitWithBits(n)`: generic split predicate; compressor uses `n=16`.
  - `Digest()`: packs `s1` and low 16 bits of `s2`.
- **Dependencies**:
  - Only standard library `math/bits`; otherwise self-contained.
- **Integration role**:
  - Used by `rollingChecksumReader` in `compressor.go` to trigger chunk boundaries for chunked zstd metadata.
- **Risks/edge cases**:
  - `OnSplitWithBits(n)` uses `1<<n` mask; very large `n` would be unsafe, but current usage (`16`) is safe.
  - Behavior assumes `windowSize` is power-of-two (explicit comment); changing constant without preserving that invariant breaks indexing logic.
- **Study notes**:
  - Compare `OnSplit()` vs `OnSplitWithBits(n)` to see how chunk size distribution is tuned.
  - `Bits()` can help introspect split characteristics during debugging/perf tuning.

