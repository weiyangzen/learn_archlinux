# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go

Source group: `group-027986-549b23127ad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go`

### Purpose
Defines the internal type system for compression algorithms in Podman/image code: function signatures for compressor/decompressor behavior and an `Algorithm` value object carrying algorithm identity, detection prefix, and handlers.

### Important symbols / configuration
- `type CompressorFunc func(io.Writer, map[string]string, *int) (io.WriteCloser, error)`
  - Writes compressed output to a writer.
  - Can emit integrity/seek metadata into `map[string]string`.
  - Accepts compression level via `*int`.
  - Requires caller to `Close()` returned stream.
- `type DecompressorFunc func(io.Reader) (io.ReadCloser, error)`
  - Wraps compressed input with decompressor reader.
  - Caller must `Close()`.
- `type Algorithm struct`
  - `name`: algorithm identifier.
  - `baseVariantName`: supports one-level variant relationship (e.g., variant is valid base format).
  - `prefix []byte`: magic-byte style detection prefix; empty disables detection.
  - `decompressor`, `compressor`: bound handlers.
- `NewAlgorithm(...) Algorithm`
  - Normalizes `baseVariantName`: defaults to `name` unless non-empty override provided.
  - Centralized constructor to restrict creation to internal-importing code.
- Accessors:
  - Public-ish read methods: `Name()`, `BaseVariantName()`.
  - Internal-gated function accessors: `AlgorithmCompressor`, `AlgorithmDecompressor`, `AlgorithmPrefix`.

### Dependencies
- Only direct import: Go stdlib `io`.
- No external package dependencies in this file.

### Integration role
- Acts as a low-level contract between compression algorithm implementations and higher-level stream/manifest logic.
- Encodes OCI-relevant metadata flow via `map[string]string` in compressor function.
- Supports algorithm autodetection path through `prefix`.
- Uses package-internal encapsulation pattern: export `Algorithm` type but keep critical internals accessible only to code that can import this `internal` package.

### Risks / edge cases
- Resource leak risk if callers forget to `Close()` returned `WriteCloser`/`ReadCloser`.
- `map[string]string` mutation is implicit; callers must provide non-nil map when metadata is expected.
- `*int` compression-level pointer may be nil; implementations must handle that safely.
- Prefix-based detection can be ambiguous or disabled (`[]byte{}`), so detection logic elsewhere must handle conflicts/fallbacks.
- Base-variant model is intentionally single-level; deeper inheritance semantics are unsupported.

### Study notes
- This file is intentionally “policy-light”: it defines contracts, not algorithm behavior.
- The key design choice is controlled construction + restricted accessor functions to keep algorithm internals package-scoped while still passing `Algorithm` values around.
- When reading adjacent code, focus on where:
  - `NewAlgorithm` instances are registered,
  - `AlgorithmPrefix` is used for sniffing,
  - metadata map keys are interpreted for OCI annotations.

