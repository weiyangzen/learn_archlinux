# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go

Source group: `group-035755-66b72c2e81d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/compressor/compressor.go`

- **Purpose:** Implements zstd:chunked tar stream writing, including per-file/per-chunk metadata generation, hole (zero-run) detection, rolling-checksum chunking, and manifest/tarsplit embedding.
- **Important symbols/config:**
  - `RollsumBits = 16`: split trigger sensitivity for rolling checksum boundaries.
  - `holesThreshold = 1<<10` (1024): zero-run minimum to treat as a hole-like chunk.
  - `holesFinder`: state machine over `bufio.Reader` to collapse long zero runs into `(holeLen, 0)` events.
  - `rollingChecksumReader.Read`: emits chunk boundaries either on rollsum split or detected hole transitions; tracks `WrittenOut` and `IsLastChunkZeros`.
  - `writeZstdChunkedStream`: core pipeline; parses tar, writes raw tar headers, separately frames payload chunks, computes digests, builds `minimal.FileMetadata`.
  - `makeZstdChunkedWriter`: async pipe/goroutine wrapper so callers can stream tar input while compressor writes output.
  - `ZstdCompressor`: public compressor entry; default zstd level 10 if `level == nil`.
  - `NoCompression`: internal/testing path preserving framing/metadata flow but skipping real compression; explicitly marked non-spec-compliant.
- **Dependencies:**
  - `tar-split` (`asm`, `storage`, `archive/tar`) for tar parsing + metadata packing.
  - `opencontainers/go-digest` for payload/chunk/tarsplit digests.
  - internal `minimal` package for zstd writer abstraction, metadata model, and final manifest write.
  - `ioutils.WriteCounter` for offset accounting.
- **Integration role:** This is the writer-side implementation that produces a seekable/reconstructable chunked artifact: compressed file frames + appended skippable-frame manifest metadata for downstream consumers that need random/chunk-aware access.
- **Risks/edge cases:**
  - Chunk boundary behavior depends heavily on `RollsumBits`; tuning affects dedupe/reuse granularity and metadata volume.
  - Zero-run handling introduces semantic chunk-type switches (`data` vs `zeros`); off-by-one or state bugs could corrupt chunk map.
  - Concurrency path (`io.Pipe` + goroutine + error channel) is careful but sensitive to close ordering; current code drains/discards on failure to avoid writer deadlock.
  - `NoCompression` output is intentionally non-portable outside internal consumers.
- **Study notes:**
  - Follow dataflow in this order: `makeZstdChunkedWriter` -> `writeZstdChunkedStream` -> tar iteration -> chunk metadata assembly -> `minimal.WriteZstdChunkedManifest`.
  - Offsets tracked are output-stream offsets around per-chunk compressor resets; key for random access semantics.
  - Metadata entry pattern: first entry is file main record, additional entries (`TypeChunk`) represent subsequent chunks for same tar path.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/chunked/compressor/rollsum.go`

- **Purpose:** Provides a rolling checksum primitive (bup/librsync-style) used to detect content-defined chunk boundaries.
- **Important symbols/config:**
  - `windowSize = 64`: rolling window, must be power-of-two for mask index wrap.
  - `charOffset = 31`: checksum bias constant from original algorithm style.
  - `blobBits = 13` / `blobSize = 8k`: baseline split granularity helpers.
  - `RollSum` fields: `s1`, `s2`, circular `window`, `wofs`.
  - `Roll(ch)`: updates rolling state with one byte.
  - `OnSplitWithBits(n)`: generic boundary predicate (`low n bits all 1`).
  - `Digest()`: combines `s1` and low 16 bits of `s2`.
- **Dependencies:** Only `math/bits` from stdlib.
- **Integration role:** Used by `rollingChecksumReader` in `compressor.go` to trigger chunk boundaries (`OnSplitWithBits(RollsumBits)`), directly influencing chunk metadata segmentation.
- **Risks/edge cases:**
  - `OnSplitWithBits` uses `(1<<n)-1`; unsafe if `n>=32` (not an issue here since caller uses 16).
  - Chunk-size distribution quality depends on data entropy and chosen split bits.
- **Study notes:**
  - This is vendored algorithmic infrastructure; stable and self-contained.
  - For behavior tuning, compare `RollsumBits` in caller with `blobBits` defaults here to understand intended average chunk size vs actual runtime split rule.

