# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/compression/compression.go

Source group: `group-035711-ffb41dff0ac6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/compression/compression.go`

**Purpose**
Central registry and utility layer for compression handling in Podman’s vendored image library: algorithm definitions, stream compression/decompression entrypoints, format detection, and auto-decompression behavior.

**Important symbols / configuration**
- `type Algorithm = types.Algorithm`: public alias of internal algorithm descriptor.
- Global algorithms:
  - `Gzip`, `Bzip2`, `Xz`, `Zstd`, `ZstdChunked`
  - Built via `internal.NewAlgorithm(name, baseVariant, magicPrefix, decompressor, compressor)`.
- `compressionAlgorithms map[string]Algorithm`: lookup table used by name and detection loop.
- `AlgorithmByName(name)`: validates known algorithms; returns error for unknown names.
- `CompressStream(...)` / `CompressStreamWithMetadata(...)`:
  - Dispatch via `internal.AlgorithmCompressor(algo)`.
  - Metadata map allows algorithms (notably chunked zstd) to emit integrity/random-access data.
- Detection path:
  - `DetectCompressionFormat(input)` reads first 8 bytes, matches magic prefixes, returns `(algo, decompressor, reconstructedReader, err)`.
  - `DetectCompression(...)` convenience wrapper.
- `AutoDecompress(stream)`:
  - Detects compression, wraps decompressor if recognized, else returns `io.NopCloser(stream)`.
  - Returns `(reader, isCompressed, err)`.

**Dependencies**
- Compression libs: `github.com/klauspost/pgzip`, `compress/bzip2`, `github.com/ulikunitz/xz`.
- Zstd chunked compressor hook: `go.podman.io/storage/pkg/chunked/compressor`.
- Internal abstraction helpers: `.../compression/internal`, `.../compression/types`.
- Logging: `github.com/sirupsen/logrus`.

**Integration role**
- Serves as the high-level API boundary for callers needing:
  - algorithm lookup by name,
  - transparent decompression,
  - format sniffing with stream preservation,
  - compression with optional metadata side channel for OCI/chunked use cases.

**Risks / edge cases**
- `bzip2Compressor` is intentionally unsupported (runtime error); only decompression works.
- Detection scans a map; if multiple prefixes could match, order is map-iteration dependent (currently prefixes are distinct, so practical risk is low).
- `DetectCompressionFormat` only checks up to 8 bytes and prefix signatures; nonstandard headers won’t be detected.
- Callers must `Close()` returned readers/writers even when underlying streams might not need closing.

**Study notes**
- `ZstdChunked` uses `types.ZstdAlgorithmName` as base variant and no magic prefix, so detection won’t identify it distinctly; it relies on standard zstd decompression path.
- `io.MultiReader(bytes.NewReader(buffer[:n]), input)` is key: it restores consumed bytes for downstream readers.


### `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/compression/zstd.go`

**Purpose**
Implements zstd-specific compressor/decompressor adapters used by the generic compression registry.

**Important symbols / configuration**
- `wrapperZstdDecoder` wraps `*zstd.Decoder` to satisfy expected interfaces with stable `Close()` semantics.
- `zstdReader(buf)` creates decoder via `zstd.NewReader`.
- `zstdWriter(dest)` creates default encoder.
- `zstdWriterWithLevel(dest, level)`:
  - Converts integer level using `zstd.EncoderLevelFromZstd(level)`,
  - applies via `zstd.WithEncoderLevel(...)`.
- `zstdCompressor(...)` chooses default vs explicit level.
- `ZstdDecompressor(...)` exports decompressor for algorithm registration.

**Dependencies**
- `github.com/klauspost/compress/zstd`.
- `io` interfaces for stream abstraction.

**Integration role**
- Plugged into `compression.go` as the implementation behind `Zstd` and `ZstdChunked` decompression/compression selection.

**Risks / edge cases**
- Level mapping depends on `EncoderLevelFromZstd`; out-of-range/custom numeric levels may map unexpectedly (library-defined behavior).
- `wrapperZstdDecoder.Close()` ignores decoder close errors (always returns `nil`), potentially hiding close-time issues.

**Study notes**
- Wrapper exposes `DecodeAll`, `Read`, `Reset`, `WriteTo` directly, indicating compatibility needs beyond plain `io.ReadCloser` in some call paths.
- Clean separation keeps zstd details out of generic registry logic.

