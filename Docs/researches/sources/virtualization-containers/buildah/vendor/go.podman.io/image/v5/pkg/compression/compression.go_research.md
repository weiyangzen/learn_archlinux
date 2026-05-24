# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/compression/compression.go

Source group: `group-027985-41b6b7127cc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/compression/compression.go`

### Purpose
Central registry and orchestration layer for compression in `go.podman.io/image/v5`: defines supported algorithms, detects formats by magic bytes, and provides stream-based compress/decompress helpers (including auto-detect + auto-decompress).

### Important symbols / configuration
- `type Algorithm = types.Algorithm`: public alias used across package.
- Global algorithm instances:
  - `Gzip`, `Bzip2`, `Xz`, `Zstd`, `ZstdChunked`.
  - Each created via `internal.NewAlgorithm(name, baseName, prefix, decompressor, compressor)`.
- `compressionAlgorithms map[string]Algorithm`: name lookup source for `AlgorithmByName`.
- Magic-byte prefixes for detection:
  - gzip `1F 8B 08`
  - bzip2 `42 5A 68`
  - xz `FD 37 7A 58 5A 00`
  - zstd `28 B5 2F FD`
  - `ZstdChunked` has `nil` prefix, so it is not directly detectable by header scan.
- Stream APIs:
  - `CompressStream`, `CompressStreamWithMetadata`
  - `DetectCompressionFormat`, `DetectCompression`
  - `AutoDecompress`
- Compressor support:
  - gzip/xz/zstd implemented
  - bzip2 compression explicitly unsupported (`error`), but bzip2 decompression supported.

### Dependencies
- Stdlib: `bytes`, `compress/bzip2`, `fmt`, `io`
- External:
  - `github.com/klauspost/pgzip` (gzip reader/writer)
  - `github.com/ulikunitz/xz` (xz reader/writer)
  - `github.com/sirupsen/logrus` (debug logs)
  - `go.podman.io/storage/pkg/chunked/compressor` (`ZstdChunked` compressor)
  - internal package hooks via `pkg/compression/internal` and `pkg/compression/types`.

### Integration role
Acts as the package’s public façade: callers can pick algorithm by name, stream-compress with optional metadata channel, or safely detect/decompress unknown input while preserving consumed prefix bytes (`io.MultiReader`).

### Risks / edge cases
- Detection loops over a Go map; iteration order is unspecified. With distinct prefixes this is usually fine, but behavior depends on non-overlapping signatures.
- `DetectCompressionFormat` reads up to 8 bytes; short streams are tolerated, but unknown formats fall through silently to “no compression”.
- `ZstdChunked` cannot be auto-detected by prefix here; higher-level metadata/manifest context is required.
- Callers must always `Close()` returned readers/writers; misuse can leak resources.

### Study notes
- Metadata path is important for OCI/chunked workflows: integrity/random-access metadata is produced during compression but consumed elsewhere.
- The package separates “algorithm identity/registry” (`internal.NewAlgorithm`) from concrete codec functions, making extensions straightforward.

---

## `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/compression/zstd.go`

### Purpose
Implements zstd-specific encoder/decoder adapters used by `compression.go` (`zstdCompressor`, `ZstdDecompressor`).

### Important symbols / configuration
- `wrapperZstdDecoder`: wraps `*zstd.Decoder` to satisfy expected interfaces (`io.ReadCloser`, plus passthrough methods `DecodeAll`, `Reset`, `WriteTo`).
- `zstdReader` / `zstdWriter`: default decoder/encoder constructors.
- `zstdWriterWithLevel`: maps integer level via `zstd.EncoderLevelFromZstd(level)` then applies `zstd.WithEncoderLevel`.
- `zstdCompressor`: selects default writer vs level-configured writer based on `level == nil`.
- `ZstdDecompressor`: exported decompressor hook used by algorithm registry.

### Dependencies
- `github.com/klauspost/compress/zstd`
- `io`

### Integration role
Provides the concrete zstd codec implementation plugged into the generic algorithm framework in `compression.go` (`Zstd` and `ZstdChunked` both use `ZstdDecompressor` on read side).

### Risks / edge cases
- Level mapping relies on `EncoderLevelFromZstd`; unusual level values depend on library behavior.
- `wrapperZstdDecoder.Close()` always returns `nil` (it calls decoder close but does not propagate an error value); acceptable if upstream close is non-erroring, but worth noting for consistency expectations.

### Study notes
- This file is intentionally thin: most policy decisions (selection, metadata, detection) are in `compression.go`; this module is codec plumbing only.

