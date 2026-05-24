# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/compression/compression.go

Source group: `group-037520-493bc0842241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [compression.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/compression/compression.go)

**Purpose**
Central registry and utility layer for compression/decompression in `go.podman.io/image/v5`: algorithm definitions, stream compressor constructors, format detection, and auto-decompression.

**Important symbols / configuration**
- `Algorithm` type alias and algorithm singletons: `Gzip`, `Bzip2`, `Xz`, `Zstd`, `ZstdChunked`.
- `compressionAlgorithms map[string]Algorithm`: name-based lookup source for `AlgorithmByName`.
- Prefix signatures used for detection (magic bytes) via `internal.NewAlgorithm(...)`.
- `CompressStream` and `CompressStreamWithMetadata`: route to `internal.AlgorithmCompressor(algo)`.
- `DetectCompressionFormat`: reads first 8 bytes, matches prefixes, returns rebuilt reader with `io.MultiReader`.
- `AutoDecompress`: detect + wrap with matching decompressor, else passthrough `io.NopCloser`.

**Dependencies**
- Compression libs: `pgzip`, stdlib `bzip2`, `ulikunitz/xz`, zstd path via sibling `zstd.go`.
- Internal coupling: `pkg/compression/internal`, `pkg/compression/types`.
- Chunked integration: `go.podman.io/storage/pkg/chunked/compressor` for `ZstdChunked`.
- Logging: `logrus` debug traces for detection path.

**Integration role**
Acts as the public façade for callers that need algorithm selection, stream wrapping, and transparent decompression of unknown inputs; also bridges to chunk-aware compression metadata flows used by container-image tooling.

**Risks / edge cases**
- `bzip2Compressor` explicitly unsupported (runtime error) despite decompression support.
- Detection reads 8 bytes; if source is shorter, it still proceeds using available bytes, but “real” read errors fail fast.
- Iteration over `compressionAlgorithms` map is unordered; currently safe because prefixes are distinct, but future overlapping signatures could create nondeterministic matches.
- `ZstdChunked` has `nil` prefix, so it is not auto-detected via magic bytes.
- Metadata map is only meaningful for compressors that emit metadata (not all algorithms use it).

**Study notes**
- The package separates “algorithm metadata” from “implementation functions” through `internal.*` accessors.
- `AutoDecompress` contract requires caller `Close()` always, including passthrough case.


### [zstd.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/compression/zstd.go)

**Purpose**
Zstd-specific adapter layer providing stream reader/writer constructors and exposing package-level compressor/decompressor functions used by `compression.go`.

**Important symbols / configuration**
- `wrapperZstdDecoder`: wraps `*zstd.Decoder` to satisfy expected interfaces and provide `Close() error`.
- `zstdWriterWithLevel`: maps numeric level through `zstd.EncoderLevelFromZstd(level)`.
- `zstdCompressor`: respects optional level pointer; defaults when `nil`.
- `ZstdDecompressor`: exported decompressor function used in algorithm registration.

**Dependencies**
- `github.com/klauspost/compress/zstd` only (plus `io`).

**Integration role**
Provides the concrete zstd implementation plugged into the generic algorithm framework in `compression.go` (`Zstd` and `ZstdChunked` entries).

**Risks / edge cases**
- `wrapperZstdDecoder.Close()` always returns `nil`; any future close-time error semantics from dependency would be hidden.
- Level conversion relies on library mapping; out-of-range or unusual levels depend on upstream handling behavior.

**Study notes**
- Wrapper keeps decoder methods (`Read`, `WriteTo`, `DecodeAll`, `Reset`) available while matching the project’s `io.ReadCloser` expectations.
- Zstd level control is intentionally lightweight: pointer presence toggles explicit vs default encoder config.

