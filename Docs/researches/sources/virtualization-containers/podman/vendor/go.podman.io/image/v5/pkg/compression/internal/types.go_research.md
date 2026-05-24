# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go

Source group: `group-035712-193182e257ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/compression/internal/types.go`

### Purpose
Defines the internal type system for compression algorithms in Podman’s vendored `go.podman.io/image` stack: function signatures for compressors/decompressors, and an `Algorithm` value object carrying identity, detection prefix, and implementation hooks.

### Important symbols / configuration
- `type CompressorFunc func(io.Writer, map[string]string, *int) (io.WriteCloser, error)`
  - Writes compressed output to a writer.
  - Can emit integrity/random-access metadata into `map[string]string` (e.g., OCI annotation payloads).
  - Accepts optional compression level `*int`.
  - Caller must always `Close()` returned writer.
- `type DecompressorFunc func(io.Reader) (io.ReadCloser, error)`
  - Wraps compressed input into decompressed stream.
  - Caller must always `Close()` returned reader.
- `type Algorithm struct`
  - `name`: algorithm identifier.
  - `baseVariantName`: one-level variant relation (e.g., `zstd:chunked` base `zstd`).
  - `prefix []byte`: magic bytes for stream detection; empty disables detection.
  - `decompressor`, `compressor`: implementation functions.
- `NewAlgorithm(...) Algorithm`
  - Enforces construction through this internal package.
  - Normalizes `baseVariantName` to `name` unless explicitly overridden.
- Accessor methods/functions:
  - Public method-like reads: `Name()`, `BaseVariantName()`.
  - Internal-gated function access to private fields: `AlgorithmCompressor`, `AlgorithmDecompressor`, `AlgorithmPrefix`.

### Dependencies
- Only direct import: Go stdlib `io`.
- No direct external package calls in this file; designed as low-level contract types used by surrounding compression logic.

### Integration role
- Serves as boundary contract between algorithm implementations and higher-level stream compression/decompression orchestration.
- Supports:
  - Algorithm identification and variant compatibility checks.
  - Prefix-based format sniffing.
  - Plumbing of metadata needed by OCI image workflows.
- Internal package location plus private fields intentionally restrict who can instantiate/introspect algorithms.

### Risks / edge cases
- Resource-leak risk if callers fail to `Close()` returned streams (explicitly documented).
- `prefix` collisions or weak prefixes could mis-detect algorithms.
- `baseVariantName` model is single-level only; deeper inheritance/compatibility chains are not represented.
- Returned `[]byte` from `AlgorithmPrefix` is not defensively copied here; downstream mutation could be a concern if caller does not treat it as immutable.

### Study notes
- Key design pattern: “public type, private internals, controlled constructor/accessors” to enforce invariants without exporting mutable fields.
- Metadata map in `CompressorFunc` is important for OCI integrity/seekable-compression scenarios; follow usage in manifest annotation writing paths.
- Next useful files to inspect: algorithm registration table and prefix-detection logic, plus where `baseVariantName` is used for compatibility decisions.

